# Hardware profile

Evidence: two user-supplied Windows System Information screenshots, recorded 2026-10-31. These describe the available desktop workstation, separate from Fahmid's regular personal laptop/PC. No local hardware probe was performed; available-memory values are screenshot-time snapshots.

| Resource | Supplied evidence / status |
|---|---|
| CPU | AMD Ryzen 7 7700 8-Core Processor, 3801 MHz, 8 cores, 16 logical processors |
| GPU | NVIDIA GeForce RTX 5060 Ti |
| Dedicated GPU VRAM | **16 GB (user-confirmed 2026-11-18).** Screenshot reports Adapter RAM `(1,048,576) bytes` (a Windows `msinfo32` display cap/artifact); verify usable runtime VRAM and CUDA fit via `nvidia-smi` during Gate 0. |
| Integrated GPU | AMD Radeon(TM) Graphics; Adapter RAM 512.00 MB (536,870,912 bytes) as displayed; not dedicated NVIDIA VRAM |
| Installed system RAM | 16.0 GB |
| Total / available physical memory | 15.1 GB / 6.66 GB at screenshot capture |
| Total / available virtual memory | 63.1 GB / 46.6 GB at screenshot capture |
| Page file | 48.0 GB, C:\pagefile.sys; not physical RAM or GPU memory |
| OS | Microsoft Windows 11 Pro, 10.0.26200 Build 26200, x64-based PC |
| Board / manufacturer | Gigabyte Technology Co., Ltd.; B650M GAMING WIFI |
| BIOS | American Megatrends International, LLC. F31, 14/08/2024; UEFI |
| NVIDIA driver | 32.0.16.1088 as displayed |
| AMD graphics driver | 32.0.11024.2 as displayed |
| CUDA toolkit, runtime and framework compatibility | Not provided; needs verification on the desktop workstation |
| Storage type, capacity and free space | Not provided |
| Access schedule / extended runs | Unconfirmed; do not assume continuous or exclusive access |
| Display | 1920 x 1080, 75 Hz; not a model input-size requirement |

## Separate compute resources

1. **Regular personal development computer:** specifications and usable memory/storage not provided in this request. Do not substitute the desktop workstation's specifications or assume an entry-level laptop.
2. **Available desktop workstation (above specifications):** candidate for scheduled GPU work after software, storage, and access checks (`16 GB` VRAM user-confirmed). The CPU supports preprocessing and descriptor baselines; `16 GB` RAM requires attention to dataset loading, embedding caches, and background applications. No throughput or training fit has been measured.
3. **Cloud:** free Colab is a fallback where accessible; GPU assignment, type, memory and session limits vary and are not guaranteed. Record the actual device per session rather than assuming a T4.
4. **Optional remote compute:** not provided. Remote access, credentials and availability must not be assumed.

## Before committing GPU experiments

Run `python tools/gate0_probe.py --out thesis/experiments/gate0/ --label <machine>` on each machine (read-only; records GPU/VRAM, driver CUDA, PyTorch CUDA, RAM, free disk, ffmpeg and decoding libraries) and commit the JSON. A probe of Fahmid's laptop on 2026-12-22 found no NVIDIA GPU, no ffmpeg and no PyTorch, with ~11.5 GB free on the repo drive. It is not suitable for video feature extraction as configured. On the intended machine, also inspect dedicated VRAM using NVIDIA tooling/Task Manager, driver and CUDA/framework support, free disk, RAM headroom, checkpoint dependencies and expected access window. A read-only `nvidia-smi` report can help; its reported CUDA support is not proof a matching toolkit is installed. Run a small compatibility/memory pilot before scaling; record resolution, precision, batch size, inference/training memory and elapsed time. No particular CUDA/PyTorch build is endorsed here. Do not install software or connect services without permission.

Larger hardware does not resolve licensing, annotation, leakage or novelty problems. Keep paid APIs and paid hosted models nonessential unless explicitly authorized.
