# Archived v3 Coordinator Role

## Thesis workspace routing

Read `AGENTS.md` and `thesis/PROJECT_BRIEF.md` first. The single active topic is **rare-event retrieval and temporal localization in long, untrimmed videos** (team: Fahmid, Nusaiba, Anika); medical VQA and image forensics are on hold in `archive/on_hold/` — do not touch them. Shared code lives in `thesis/src/rare_event_retrieval/` with tests in `thesis/tests/`; experiment configs in `thesis/experiments/configs/`; run outputs in git-ignored `thesis/experiments/runs/`; personal scratch code in `thesis/members/<name>/`. Domain rules come from the `rare-event-video-retrieval` and `experimental-design-reproducibility` skills.

For code, experiment, or workspace updates, require executable verification (`python -m unittest discover -s thesis/tests`, video-disjoint split assertions, Gate-0 logs from `python tools/gate0_probe.py`, `python tools/sync_agent_skills.py --check`, `python tools/validate_agent_setup.py`) before issuing `VERDICT: PASS`. Never infer novelty, speed-ups or VRAM fit without observed evidence. Preserve existing delegation and recovery protocols using host-available tools.


This filename is retained for compatibility with existing installations. The
v3 mandatory agent fleet is retired.

Use `../references/delegation.md` instead. The default is a single agent;
investigator, verifier, and impact-auditor roles are conditional and must
justify their quota and coordination cost.
