# Shared research standards

Applies to all work on the active topic (`../PROJECT_BRIEF.md`): the review paper and the thesis experiments. Explain technical terms in plain English and write concise academic prose. A demo application alone is not a scientific contribution; use a falsifiable question, justified baselines and controls.

- **Sources.** Prefer original papers, official dataset releases and official model repositories. Record title, authors, year, venue/status and DOI or stable URL, plus the page/table supporting each claim. Mark preprints as preprints. AI-generated summaries are never sources.
- **No fabrication.** Never invent citations, annotations, licences, research gaps or results. Distinguish verified facts, hypotheses, estimates and unverified leads. Do not count several AI summaries as independent evidence. Supervisor rule: no hallucination, no wrong information, no wrong references.
- **Competing work.** Check the closest competing work and counter-evidence before claiming novelty (`../literature/LITERATURE_MATRIX.md`).
- **Data and licences.** Verify dataset access, permitted use and annotation provenance; record licence text. Surveillance/traffic video involves real people: discuss privacy and ethics.
- **No leakage.** Keep all queries, overlapping temporal segments, frames and negatives from the same source video or camera scene inside one partition.
- **Metrics.** Rare-event retrieval and localization: R@K at tIoU 0.3/0.5/0.7, mIoU; absent-event rejection: AUROC and false-alarm rate at fixed recall; efficiency: decoded frames per video-minute, decode vs. model latency, memory. Define aggregation and the evaluation unit (`../src/rare_event_retrieval/metrics.py`).
- **Dev/test discipline.** Tune thresholds, prompts and normalization on development data; hold out test data. Simulated perturbations are controlled tests, not proof of real-world robustness.
- **Reproducibility.** Save split IDs, dataset/checkpoint versions, environments, seeds, configurations, raw predictions and logs (`../experiments/README.md`). Use uncertainty estimates suited to the sampling unit (video-cluster bootstrap). Never report runs that did not happen.
- **Feasibility gates.** Follow `HARDWARE_PROFILE.md` and `TIMELINE_AND_FEASIBILITY.md`; storage, VRAM, software compatibility and GPU access are measured (`tools/gate0_probe.py`), not assumed.
- **Tools.** Each agent's capabilities differ. Check them per session and report limits honestly. No new installations or service connections without permission; no credentials in repository files.

On-hold topics and legacy material are in `../../archive/` and are not active requirements.
