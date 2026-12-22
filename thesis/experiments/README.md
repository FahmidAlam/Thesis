# Experiments

| Path | Contents | In git? |
|---|---|---|
| `gate0/` | Hardware/software probe results (`python tools/gate0_probe.py --out thesis/experiments/gate0/`) | yes |
| `configs/` | YAML/JSON configs: dataset, encoder, fps/frame budget, seeds, thresholds | yes |
| `runs/<date>_<member>_<name>/` | Predictions, logs, metrics, plots | **no** (git-ignored); copy the summary into `results.md` |
| `checkpoints/` | Model weights | **no** |
| `results.md` | Running table of finished runs: run ID, config, metrics, who, notes | yes |

Rules:
- Every run has a config file and writes its exact command, git commit hash, environment and seed into its run folder.
- Report decode time separately from model time; count frames actually decoded.
- Tune thresholds on dev data only; touch the test split once per frozen config.
- Never write a metric into a document unless it came from a run folder you can point to.
