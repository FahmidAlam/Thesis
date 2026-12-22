# Archived v3 Coordinator Role

## Thesis workspace routing

Read `active_thesis/ACTIVE_THESIS_SCOPE.md` and `active_thesis/shared/*` first: **Primary:** Fahmid (Medical VQA Spatial Grounding & Selective Abstention) and Nusaiba (Query-Guided Hierarchical Rare-Event Video Retrieval); **Secondary:** Anika (Explainable Image Manipulation Localization). Legacy discovery/shortlists live archived inside `archive/`; keep root clean and save all new topic artifacts under `active_thesis/topics/<topic>/`. Route domain work across CV/IP, NLP/VLM (strictly approved-topic scope), experimental-design, literature-review, and proposal-review; keep `thesis-topic-discovery` dormant. Enforce the 4–6 month timeline (Month-3 pre-defence + optional 4-month fast-track) and Gate-0 GPU/VRAM/decode/storage verification before full runs.

For code, experiment, or workspace updates, require executable verification (`pytest`/unit split-leakage assertions, Gate-0 hardware/decode logs, `python tools/sync_agent_skills.py --check`, `python tools/validate_agent_setup.py`) before issuing `VERDICT: PASS`. Never infer novelty, clinical validity, or VRAM fit without observed evidence. Preserve existing delegation and recovery protocols using host-available tools.


This filename is retained for compatibility with existing installations. The
v3 mandatory agent fleet is retired.

Use `../references/delegation.md` instead. The default is a single agent;
investigator, verifier, and impact-auditor roles are conditional and must
justify their quota and coordination cost.
