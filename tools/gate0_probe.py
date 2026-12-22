#!/usr/bin/env python3
"""
tools/gate0_probe.py

Gate-0 feasibility probe: records the facts a video-retrieval experiment depends on
(GPU/VRAM, CUDA via PyTorch, RAM, free disk, ffmpeg and video-decoding libraries)
so the team plans from measured values instead of assumptions. Read-only: it
installs nothing and changes nothing. Standard library only.

Usage:
    python tools/gate0_probe.py                         # print report
    python tools/gate0_probe.py --out thesis/experiments/gate0/ --label lab-desktop
    python tools/gate0_probe.py --disk D:/ --disk F:/   # check specific drives
"""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import importlib
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

MODULES = ["torch", "torchvision", "open_clip", "transformers", "decord", "av", "cv2", "numpy"]


def run(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return out.stdout.strip() if out.returncode == 0 else None


def ram_gb() -> dict:
    if sys.platform == "win32":
        class MEMSTATUS(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
        st = MEMSTATUS()
        st.dwLength = ctypes.sizeof(MEMSTATUS)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):
            return {"total_gb": round(st.ullTotalPhys / 2**30, 2), "available_gb": round(st.ullAvailPhys / 2**30, 2)}
        return {}
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        vals = {}
        for line in meminfo.read_text().splitlines():
            k, v = line.split(":", 1)
            vals[k] = int(v.split()[0]) * 1024
        return {"total_gb": round(vals.get("MemTotal", 0) / 2**30, 2),
                "available_gb": round(vals.get("MemAvailable", 0) / 2**30, 2)}
    total = run(["sysctl", "-n", "hw.memsize"])
    return {"total_gb": round(int(total) / 2**30, 2)} if total else {}


def gpu_info() -> dict:
    smi = shutil.which("nvidia-smi")
    if not smi:
        return {"nvidia_smi": "not found"}
    q = run([smi, "--query-gpu=name,memory.total,memory.used,driver_version", "--format=csv,noheader,nounits"])
    gpus = []
    for line in (q or "").splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) == 4:
            gpus.append({"name": parts[0], "memory_total_mib": parts[1], "memory_used_mib": parts[2], "driver": parts[3]})
    header = run([smi]) or ""
    cuda_line = next((l for l in header.splitlines() if "CUDA Version" in l), "")
    driver_cuda = cuda_line.split("CUDA Version:")[-1].strip(" |") if cuda_line else None
    return {"nvidia_smi": smi, "gpus": gpus, "driver_max_cuda": driver_cuda,
            "note": "driver_max_cuda is what the driver supports, not proof a toolkit/PyTorch build matches"}


def module_info() -> dict:
    info = {}
    for name in MODULES:
        try:
            mod = importlib.import_module(name)
            info[name] = getattr(mod, "__version__", "installed")
        except Exception as e:  # ImportError or broken install
            info[name] = f"not available ({type(e).__name__})"
    try:
        import torch  # type: ignore
        t = {"cuda_available": torch.cuda.is_available(), "torch_cuda_build": torch.version.cuda}
        if torch.cuda.is_available():
            p = torch.cuda.get_device_properties(0)
            t.update({"device": p.name, "vram_total_gib": round(p.total_memory / 2**30, 2),
                      "compute_capability": f"{p.major}.{p.minor}"})
            try:
                x = torch.ones((1024, 1024), device="cuda")
                t["cuda_smoke_test"] = "ok" if float((x @ x).sum()) == 1024.0**3 else "wrong result"
            except Exception as e:
                t["cuda_smoke_test"] = f"failed: {type(e).__name__}: {e}"
        info["torch_cuda"] = t
    except Exception:
        pass
    return info


def disk_info(paths: list[str]) -> dict:
    out = {}
    for p in paths:
        try:
            u = shutil.disk_usage(p)
            out[p] = {"total_gb": round(u.total / 2**30, 1), "free_gb": round(u.free / 2**30, 1)}
        except OSError as e:
            out[p] = {"error": str(e)}
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Record Gate-0 hardware/software facts (read-only).")
    ap.add_argument("--out", type=Path, help="folder to write <label>_<date>.json into")
    ap.add_argument("--label", default="machine", help="short machine name for the file, e.g. lab-desktop")
    ap.add_argument("--disk", action="append", default=[], help="path/drive to report free space for (repeatable)")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    report = {
        "probe": "gate0_probe.py v1",
        "timestamp": dt.datetime.now().isoformat(timespec="seconds"),
        "label": args.label,
        "os": f"{platform.system()} {platform.release()} ({platform.version()})",
        "python": sys.version.split()[0],
        "cpu": platform.processor() or platform.machine(),
        "logical_cpus": os.cpu_count(),
        "ram": ram_gb(),
        "disk": disk_info([str(repo_root)] + args.disk),
        "gpu": gpu_info(),
        "ffmpeg": (run(["ffmpeg", "-version"]) or "not found").splitlines()[0],
        "python_modules": module_info(),
    }
    text = json.dumps(report, indent=2)
    print(text)
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        dest = args.out / f"{args.label}_{dt.date.today().isoformat()}.json"
        dest.write_text(text + "\n", encoding="utf-8")
        print(f"\nSaved: {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
