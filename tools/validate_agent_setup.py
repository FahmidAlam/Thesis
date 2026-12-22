#!/usr/bin/env python3
"""
tools/validate_agent_setup.py

Standard-library-only validation utility for the cross-platform thesis research system.
Verifies skill manifests, frontmatter syntax, canonical vs mirror synchronization,
required research documents, and cross-platform instruction links.

Usage:
    python tools/validate_agent_setup.py
"""

import os
import sys
import re
import hashlib
from pathlib import Path

REQUIRED_CANONICAL_DOCUMENTS = [
    "AGENTS.md",
    "CLAUDE.md",
    "AGENT_COMPATIBILITY.md",
    "AGENT_TOOLING_MATRIX.md",
    "active_thesis/ACTIVE_THESIS_SCOPE.md",
    "active_thesis/shared/HARDWARE_PROFILE.md",
    "active_thesis/shared/RESEARCH_STANDARDS.md",
    "active_thesis/shared/TIMELINE_AND_FEASIBILITY.md",
    "active_thesis/topics/fahmid_medical_vqa_grounding/TOPIC_BRIEF.md",
    "active_thesis/topics/nusaiba_rare_event_video_retrieval/TOPIC_BRIEF.md",
    "active_thesis/topics/anika_image_manipulation_localization/TOPIC_BRIEF.md",
    "active_thesis/advisor_submission/COMBINED_ADVISOR_SUBMISSION.md",
    "active_thesis/advisor_submission/FAHMID_MEDICAL_VQA_GROUNDING_DETAILS.md",
    "active_thesis/advisor_submission/NUSAIBA_RARE_EVENT_VIDEO_RETRIEVAL_DETAILS.md",
    "active_thesis/advisor_submission/ANIKA_IMAGE_MANIPULATION_LOCALIZATION_DETAILS.md",
]

def compute_sha256(filepath: Path) -> str:
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def parse_simple_yaml_frontmatter(content: str) -> dict[str, str]:
    """Extract key-value pairs from YAML frontmatter without third-party dependencies."""
    if not content.startswith("---"):
        return {}
    
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}
    
    yaml_block = parts[1]
    metadata = {}
    current_key = None
    
    for line in yaml_block.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().strip("'\"")
            metadata[key] = val
            current_key = key
        elif current_key and line:
            # Continuation line
            metadata[current_key] += " " + line.strip().strip("'\"")
            
    return metadata

def validate_skills(canonical_skills_dir: Path) -> list[str]:
    """Validate canonical skills in .agents/skills/."""
    errors = []
    if not canonical_skills_dir.exists():
        return [f"Canonical skills directory does not exist: {canonical_skills_dir}"]

    skill_folders = [p for p in canonical_skills_dir.iterdir() if p.is_dir()]
    if not skill_folders:
        return [f"No skill folders found in {canonical_skills_dir}"]

    for folder in skill_folders:
        folder_name = folder.name
        skill_manifest = folder / "SKILL.md"

        # Check for SKILL.md
        if not skill_manifest.exists():
            errors.append(f"Missing SKILL.md in skill folder: {folder_name}")
            continue

        # Check that there is only one manifest
        all_manifests = [f for f in folder.glob("*") if f.name.lower() == "skill.md"]
        if len(all_manifests) > 1:
            errors.append(f"Multiple case-variant SKILL.md manifests in {folder_name}")

        # Read and validate content
        try:
            content = skill_manifest.read_text(encoding="utf-8")
        except Exception as e:
            errors.append(f"Failed to read {skill_manifest}: {e}")
            continue

        frontmatter = parse_simple_yaml_frontmatter(content)
        name_val = frontmatter.get("name", "").strip()
        desc_val = frontmatter.get("description", "").strip()

        if not name_val:
            errors.append(f"Missing or empty 'name' in frontmatter of {folder_name}/SKILL.md")
        elif name_val != folder_name:
            errors.append(
                f"Mismatch in {folder_name}: folder name is '{folder_name}' but frontmatter name is '{name_val}'"
            )

        if not desc_val:
            errors.append(f"Missing or empty 'description' in frontmatter of {folder_name}/SKILL.md")

    return errors

def validate_mirror_sync(canonical_dir: Path, mirror_dir: Path) -> list[str]:
    """Check that mirror directory matches canonical skills exactly."""
    errors = []
    if not mirror_dir.exists():
        return [f"Mirror skills directory does not exist: {mirror_dir}"]

    canonical_files = {}
    for p in canonical_dir.rglob("*"):
        if p.is_file():
            canonical_files[p.relative_to(canonical_dir).as_posix()] = p

    mirror_files = {}
    for p in mirror_dir.rglob("*"):
        if p.is_file():
            mirror_files[p.relative_to(mirror_dir).as_posix()] = p

    for rel_path, c_path in canonical_files.items():
        if rel_path not in mirror_files:
            errors.append(f"Skill file missing from mirror: .claude/skills/{rel_path}")
        else:
            m_path = mirror_files[rel_path]
            if compute_sha256(c_path) != compute_sha256(m_path):
                errors.append(f"Skill file content drift: .claude/skills/{rel_path} differs from canonical")

    for rel_path in mirror_files.keys():
        if rel_path not in canonical_files:
            errors.append(f"Untracked extra file in mirror: .claude/skills/{rel_path}")

    return errors

def validate_canonical_documents(workspace_root: Path) -> list[str]:
    """Check that all required canonical thesis documents exist and are non-empty."""
    errors = []
    for doc in REQUIRED_CANONICAL_DOCUMENTS:
        doc_path = workspace_root / doc
        if not doc_path.exists():
            errors.append(f"Required canonical document missing: {doc}")
        elif doc_path.stat().st_size == 0:
            errors.append(f"Required canonical document is empty: {doc}")
    return errors

def validate_instruction_architecture(workspace_root: Path) -> list[str]:
    """Validate AGENTS.md, CLAUDE.md, and their shared import relationship."""
    errors = []
    agents_file = workspace_root / "AGENTS.md"
    claude_file = workspace_root / "CLAUDE.md"

    if not agents_file.exists():
        errors.append("Root AGENTS.md does not exist.")
    else:
        content = agents_file.read_text(encoding="utf-8")
        if "Computer Vision" not in content and "NLP" not in content:
            errors.append("AGENTS.md does not mention priority research domains.")

    if not claude_file.exists():
        errors.append("Root CLAUDE.md does not exist.")
    else:
        content = claude_file.read_text(encoding="utf-8")
        if "@AGENTS.md" not in content:
            errors.append("CLAUDE.md does not import @AGENTS.md using Claude Code import syntax.")

    return errors

def validate_relative_links(workspace_root: Path) -> list[str]:
    """Validate relative markdown links inside canonical research documents and skill manifests."""
    errors = []
    link_pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    docs_to_check = [workspace_root / doc for doc in REQUIRED_CANONICAL_DOCUMENTS]
    skills_dir = workspace_root / ".agents" / "skills"
    if skills_dir.exists():
        docs_to_check.extend(sorted(skills_dir.glob("*/SKILL.md")))

    for doc_path in docs_to_check:
        if not doc_path.exists():
            continue
        try:
            raw = doc_path.read_text(encoding="utf-8")
        except Exception:
            continue

        # Strip fenced code blocks so illustrative templates are not checked as live links
        content = re.sub(r"```.*?```", "", raw, flags=re.DOTALL)
        rel_doc = doc_path.relative_to(workspace_root).as_posix()

        for match in link_pattern.finditer(content):
            url = match.group(2).strip()
            # Ignore web links, anchors, mailto, and conversation/file uris
            if url.startswith(("http://", "https://", "#", "mailto:", "conversation:", "file://")):
                continue

            # Remove optional anchor in file path (e.g. file.md#section)
            clean_path = url.split("#")[0]
            if not clean_path:
                continue

            target = (doc_path.parent / clean_path).resolve()
            if not target.exists():
                errors.append(f"Broken relative link in {rel_doc}: '{url}' -> target does not exist")

    return errors

def main():
    print("=" * 70)
    print("CROSS-PLATFORM THESIS WORKSPACE VALIDATION SUITE")
    print("=" * 70)

    script_dir = Path(__file__).resolve().parent
    workspace_root = script_dir.parent if script_dir.name == "tools" else script_dir
    canonical_skills = workspace_root / ".agents" / "skills"
    mirror_skills = workspace_root / ".claude" / "skills"

    all_errors = []

    print("\n[1/5] Validating Canonical Skills (.agents/skills/)...")
    skill_errors = validate_skills(canonical_skills)
    if skill_errors:
        for e in skill_errors:
            print(f"  [FAIL] {e}")
        all_errors.extend(skill_errors)
    else:
        count = len([p for p in canonical_skills.iterdir() if p.is_dir()])
        print(f"  [PASS] All {count} canonical skills have valid manifests and matching frontmatter.")

    print("\n[2/5] Validating Skill Mirror Synchronization (.claude/skills/)...")
    sync_errors = validate_mirror_sync(canonical_skills, mirror_skills)
    if sync_errors:
        for e in sync_errors:
            print(f"  [FAIL] {e}")
        all_errors.extend(sync_errors)
    else:
        print("  [PASS] All canonical skills are perfectly mirrored in .claude/skills/.")

    print("\n[3/5] Validating Required Canonical Thesis Documents...")
    doc_errors = validate_canonical_documents(workspace_root)
    if doc_errors:
        for e in doc_errors:
            print(f"  [FAIL] {e}")
        all_errors.extend(doc_errors)
    else:
        print(f"  [PASS] All {len(REQUIRED_CANONICAL_DOCUMENTS)} canonical documents exist and are populated.")

    print("\n[4/5] Validating Cross-Platform Instruction Architecture...")
    inst_errors = validate_instruction_architecture(workspace_root)
    if inst_errors:
        for e in inst_errors:
            print(f"  [FAIL] {e}")
        all_errors.extend(inst_errors)
    else:
        print("  [PASS] AGENTS.md and CLAUDE.md (@AGENTS.md import) properly configured.")

    print("\n[5/5] Validating Relative Markdown Links...")
    link_errors = validate_relative_links(workspace_root)
    if link_errors:
        for e in link_errors:
            print(f"  [FAIL] {e}")
        all_errors.extend(link_errors)
    else:
        print("  [PASS] All relative links inside canonical documents resolve successfully.")

    print("\n" + "=" * 70)
    if all_errors:
        print(f"VALIDATION FAILED: {len(all_errors)} issue(s) detected.")
        print("=" * 70)
        sys.exit(1)
    else:
        print("ALL VALIDATION CHECKS PASSED. WORKSPACE IS FULLY COMPLIANT.")
        print("=" * 70)
        sys.exit(0)

if __name__ == "__main__":
    main()

