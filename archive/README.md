# Archive (read-only reference)

Nothing here is active work. Agents must not edit, cite as current, or revive these topics unless a team member explicitly asks.

| Path | Contents | Archived |
|---|---|---|
| `on_hold/fahmid_medical_vqa_grounding/` | Former Topic B: *Spatial Grounding and Selective Abstention for Medical VQA*. Brief, proposal, handbook, dataset manifest. Raw datasets (~3.4 GB) are kept locally but git-ignored | 2026-12-22 (on hold) |
| `on_hold/anika_image_manipulation_localization/` | Former Topic C: *Can AI Explain Which Pixels Make a Photograph Suspicious?* (brief) | 2026-12-22 (on hold) |
| `on_hold/skills_snapshot_2026-12-22/` | The agent skills as they were when all three topics were active, including the medical-VQA and forensics protocols. Restore from here if a topic resumes | 2026-12-22 |
| `legacy/` | Three-topic-era scope file, topic brief, agent compatibility/tooling docs, department topic ranking, retired `thesis-topic-discovery` skill | 2026-12-22 |

Older material (discovery reports, shortlists, and `archive/original_research/`) was deleted from the working tree before 2026-12-22. It is still in git history (commit `208df7b`) and can be recovered with:

```bash
git checkout 208df7b -- archive/original_research
```

## Resuming an on-hold topic

1. Move its folder back under `thesis/` or a new top-level project folder (agree with the team first, record it in `thesis/DECISIONS.md`).
2. Copy the relevant skill versions back from `skills_snapshot_2026-12-22/` into `.agents/skills/` under new names, and run `python tools/sync_agent_skills.py --sync --force --prune`.
