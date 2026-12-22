#!/usr/bin/env python3
"""
tools/sync_agent_skills.py

Standard-library-only synchronization utility for cross-platform agent skills.
Treats `.agents/skills/` as the canonical source of truth and mirrors skills into
`.claude/skills/` for Claude Code compatibility.

Usage:
    python tools/sync_agent_skills.py --check
    python tools/sync_agent_skills.py --sync
    python tools/sync_agent_skills.py --sync --force
    python tools/sync_agent_skills.py --sync --force --prune   # also delete mirror files of removed skills
"""

import os
import sys
import argparse
import hashlib
import shutil
from pathlib import Path

def compute_sha256(filepath: Path) -> str:
    """Compute SHA256 hex digest of a file."""
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def is_safe_relative_path(base: Path, target: Path) -> bool:
    """Ensure target path resolves within base directory (prevents path traversal)."""
    try:
        resolved_base = base.resolve()
        resolved_target = target.resolve()
        return resolved_base in resolved_target.parents or resolved_base == resolved_target
    except Exception:
        return False

def get_relative_file_map(root_dir: Path) -> dict[str, Path]:
    """Recursively collect all files under root_dir, mapped by normalized relative path."""
    file_map = {}
    if not root_dir.exists():
        return file_map
    for path in root_dir.rglob("*"):
        if path.is_file():
            # Use forward slashes for cross-platform normalized keys
            rel_str = path.relative_to(root_dir).as_posix()
            file_map[rel_str] = path
    return file_map

def check_skills(canonical_dir: Path, mirror_dir: Path) -> int:
    """Compare canonical and mirror skill directories and report drift."""
    print("=" * 70)
    print("AGENT SKILLS DRIFT CHECK")
    print(f"Canonical Source : {canonical_dir}")
    print(f"Mirror Target    : {mirror_dir}")
    print("=" * 70)

    if not canonical_dir.exists():
        print(f"ERROR: Canonical directory does not exist: {canonical_dir}", file=sys.stderr)
        return 1

    canonical_files = get_relative_file_map(canonical_dir)
    mirror_files = get_relative_file_map(mirror_dir)

    missing_in_mirror = []
    different_content = []
    extra_in_mirror = []
    synchronized_files = []

    for rel_path, c_path in sorted(canonical_files.items()):
        if rel_path not in mirror_files:
            missing_in_mirror.append(rel_path)
        else:
            m_path = mirror_files[rel_path]
            if compute_sha256(c_path) != compute_sha256(m_path):
                different_content.append(rel_path)
            else:
                synchronized_files.append(rel_path)

    for rel_path in sorted(mirror_files.keys()):
        if rel_path not in canonical_files:
            extra_in_mirror.append(rel_path)

    # Report results
    print(f"\nTotal Canonical Files : {len(canonical_files)}")
    print(f"Total Mirror Files    : {len(mirror_files)}")
    print(f"Synchronized Files    : {len(synchronized_files)}")
    print(f"Missing in Mirror     : {len(missing_in_mirror)}")
    print(f"Divergent / Different : {len(different_content)}")
    print(f"Extra in Mirror       : {len(extra_in_mirror)}")

    has_drift = False

    if missing_in_mirror:
        has_drift = True
        print("\n[!] Files Missing in Mirror (.claude/skills/):")
        for f in missing_in_mirror:
            print(f"    - {f}")

    if different_content:
        has_drift = True
        print("\n[!] Divergent Files (Content differs from canonical):")
        for f in different_content:
            print(f"    - {f}")

    if extra_in_mirror:
        has_drift = True
        print("\n[!] Extra Files in Mirror (Not in canonical source):")
        for f in extra_in_mirror:
            print(f"    - {f}")

    print("\n" + "=" * 70)
    if has_drift:
        print("RESULT: DRIFT DETECTED. Run 'python tools/sync_agent_skills.py --sync' to synchronize.")
        return 1
    else:
        print("RESULT: PERFECT MATCH. All canonical and mirror skills are in sync.")
        return 0

def sync_skills(canonical_dir: Path, mirror_dir: Path, force: bool = False, prune: bool = False) -> int:
    """Synchronize canonical skills to the mirror directory."""
    print("=" * 70)
    print("AGENT SKILLS SYNCHRONIZATION")
    print(f"Canonical Source : {canonical_dir}")
    print(f"Mirror Target    : {mirror_dir}")
    print(f"Force Overwrite  : {force}")
    print("=" * 70)

    if not canonical_dir.exists():
        print(f"ERROR: Canonical directory does not exist: {canonical_dir}", file=sys.stderr)
        return 1

    mirror_dir.mkdir(parents=True, exist_ok=True)

    canonical_files = get_relative_file_map(canonical_dir)
    mirror_files = get_relative_file_map(mirror_dir)

    copied_files = []
    unchanged_files = []
    conflict_files = []
    forced_files = []

    for rel_path, c_path in sorted(canonical_files.items()):
        dest_path = mirror_dir / Path(rel_path)

        # Security check: prevent escaping mirror_dir
        if not is_safe_relative_path(mirror_dir, dest_path):
            print(f"ERROR: Unsafe path detected escaping target directory: {rel_path}", file=sys.stderr)
            return 1

        if rel_path not in mirror_files:
            # Missing in mirror: safe to copy
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(c_path, dest_path)
            copied_files.append(rel_path)
        else:
            m_path = mirror_files[rel_path]
            c_hash = compute_sha256(c_path)
            m_hash = compute_sha256(m_path)

            if c_hash == m_hash:
                unchanged_files.append(rel_path)
            else:
                if force:
                    dest_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(c_path, dest_path)
                    forced_files.append(rel_path)
                else:
                    conflict_files.append(rel_path)

    pruned_files = []
    if prune:
        for rel_path, m_path in sorted(mirror_files.items()):
            if rel_path not in canonical_files and is_safe_relative_path(mirror_dir, m_path):
                m_path.unlink()
                pruned_files.append(rel_path)
        # remove now-empty directories (deepest first)
        for d in sorted((p for p in mirror_dir.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()

    # Print summary
    print(f"\nSynchronized / Unchanged : {len(unchanged_files)}")
    if pruned_files:
        print(f"Pruned From Mirror       : {len(pruned_files)}")
        for f in pruned_files:
            print(f"    - {f}")
    print(f"Newly Copied Files       : {len(copied_files)}")
    if forced_files:
        print(f"Overwritten (Forced)     : {len(forced_files)}")
    if conflict_files:
        print(f"Conflicts (Not Replaced) : {len(conflict_files)}")

    if copied_files:
        print("\n[+] Newly Copied to Mirror:")
        for f in copied_files:
            print(f"    + {f}")

    if forced_files:
        print("\n[!] Overwritten Divergent Copies (--force used):")
        for f in forced_files:
            print(f"    ! {f}")

    if conflict_files:
        print("\n[X] CONFLICT WARNING: Mirror files differ from canonical:")
        for f in conflict_files:
            print(f"    * {f}")
        print("\nTo overwrite divergent mirror files with canonical copies, re-run with '--force':")
        print("    python tools/sync_agent_skills.py --sync --force")
        print("=" * 70)
        return 1

    print("\n" + "=" * 70)
    print("SUCCESS: Skills synchronization complete.")
    return 0

def main():
    parser = argparse.ArgumentParser(
        description="Synchronize canonical skills (.agents/skills) to Claude mirror (.claude/skills)."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--check",
        action="store_true",
        help="Check for differences between canonical and mirror skills (non-zero exit on drift)."
    )
    group.add_argument(
        "--sync",
        action="store_true",
        help="Synchronize canonical skills to mirror without overwriting divergent files unless --force is set."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Explicitly allow overwriting divergent files in the mirror directory."
    )
    parser.add_argument(
        "--prune",
        action="store_true",
        help="Delete mirror files that no longer exist in the canonical directory (e.g. removed skills)."
    )
    parser.add_argument(
        "--canonical-dir",
        type=Path,
        default=Path(".agents/skills"),
        help="Path to canonical skills directory (default: .agents/skills)"
    )
    parser.add_argument(
        "--mirror-dir",
        type=Path,
        default=Path(".claude/skills"),
        help="Path to mirror skills directory (default: .claude/skills)"
    )

    args = parser.parse_args()

    # Find project root if running from inside tools/
    script_dir = Path(__file__).resolve().parent
    workspace_root = script_dir.parent if script_dir.name == "tools" else script_dir

    canonical_dir = (workspace_root / args.canonical_dir).resolve()
    mirror_dir = (workspace_root / args.mirror_dir).resolve()

    if args.check:
        sys.exit(check_skills(canonical_dir, mirror_dir))
    elif args.sync:
        sys.exit(sync_skills(canonical_dir, mirror_dir, force=args.force, prune=args.prune))

if __name__ == "__main__":
    main()

