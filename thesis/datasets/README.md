# Datasets

Raw videos go in `raw/<dataset>/` and extracted features in `features/<dataset>/<encoder>_<fps>/`. **Both folders are git-ignored**: never commit them. Commit only manifests, licence notes and split files (small CSV/JSON).

## Candidate datasets (none downloaded or verified for this project yet)

Figures below are leads from the team's earlier notes. Each needs checking against the official paper and download page before anyone cites it or relies on it. Update **Verified by/date** when you do.

| Dataset | Why relevant | Reported scale (unverified) | Licence / access (unverified) | Role | Verified by/date |
|---|---|---|---|---|---|
| UCA — UCF-Crime Annotation (Yuan et al., CVPR 2024) | Timestamped sentence queries over long surveillance videos | 1,854 videos · 110.7 h · 23,542 sentences | Annotations reportedly Apache-2.0; videos under UCF-Crime academic terms | **Primary** | — |
| UCF-Crime (Sultani et al., CVPR 2018) | Underlying long untrimmed surveillance videos, incl. road accidents | ~1,900 videos, ~128 h | Academic, non-commercial | Source videos | — |
| Charades-STA (Gao et al., ICCV 2017) | Standard sentence-grounding benchmark | ~30 s indoor clips | Academic, non-commercial | Sanity check only | — |
| QVHighlights (Lei et al., NeurIPS 2021) | Free-form queries + saliency, moment retrieval | ~150 s clips | Check official repo | Secondary | — |
| HIVAU-70k (Holmes-VAU, CVPR 2025) | Hierarchical anomaly understanding | check | Repo licence reportedly MIT; check video terms | Optional subset | — |
| MAD (Soldan et al., CVPR 2022) | Hour-long movies with sentence grounding | check | Features only, by request | Long-video reference (review) | — |
| Ego4D NLQ (Grauman et al., CVPR 2022) | Natural-language queries in long egocentric video | check | Licence agreement required | Review paper | — |
| Traffic datasets (e.g. CityFlow-NL, DoTA, WTS) | Traffic angle of the review paper | check | check | Review paper survey | — |

## Per-dataset manifest (create `<dataset>_MANIFEST.md` when you download)

Record: official URL, version/date, licence text (quoted), download size and unpacked size, checksum, number of videos/queries actually present, video duration statistics, known annotation issues, and who downloaded it where.

## Splits

Split **by source video / camera scene**, never by query or clip. All queries, overlapping windows and paraphrases of one video stay in one split. Save split files as `splits/<dataset>_split_v1.json` and test zero overlap.

## Other files

- `ORIGINAL_DATA_COLLECTION_PROTOCOL.md/.pdf`: feasibility analysis for collecting our own videos (2026-11-28). Not started.
