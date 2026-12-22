# Methodology

Design documents for the thesis experiments. One file per component, e.g.:

- `pipeline_overview.md`: the end-to-end flow (decode → encode → Stage-1 coarse scan → Stage-2 refinement → rarity normalization → absent-event gate)
- `baselines.md`: uniform sparse / dense sampling, sliding window, published comparators
- `evaluation_protocol.md`: metrics, splits, statistics, matched-budget rules
- `absent_event_rejection.md`: how negative queries are built and how the threshold is calibrated

Start from `../PROJECT_BRIEF.md` §4 and the `experimental-design-reproducibility` skill. Mark every design choice as *hypothesis* until a pilot supports it.
