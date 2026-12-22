# Datasets: leads to verify

**Status:** every number below is a lead from earlier team notes or general background knowledge. **None has been verified for this project.** Before you use a figure in writing, open the official paper or dataset page, confirm it, and record where you found it (page/table/URL) in `thesis/datasets/README.md` or the literature matrix.

## Long-video / rare-event (core to the thesis)

| Dataset | Paper (verify) | What it offers | Reported scale (verify) | Licence notes (verify) |
|---|---|---|---|---|
| UCA (UCF-Crime Annotation) | Yuan et al., "Towards Surveillance Video-and-Language Understanding", CVPR 2024 | Sentence-level temporal annotations on surveillance video; tasks include temporal sentence grounding and captioning | 1,854 videos, 110.7 h, 23,542 sentences | Annotations reportedly Apache-2.0; underlying UCF-Crime video terms apply |
| UCF-Crime | Sultani, Chen, Shah, "Real-world Anomaly Detection in Surveillance Videos", CVPR 2018 | Long untrimmed surveillance videos, 13 anomaly classes (incl. road accidents) + normal | ~1,900 videos, ~128 h | Academic / non-commercial |
| XD-Violence | Wu et al., ECCV 2020 | Weakly labelled violence videos from films/web with audio | ~4,754 videos, ~217 h | Check |
| HIVAU-70k | Holmes-VAU (Zhang et al.), CVPR 2025 | Hierarchical (clip/event/video) anomaly annotations | check | Code reportedly MIT; check data terms |
| MAD | Soldan et al., CVPR 2022 | Sentence grounding in full-length movies (hours) | ~1.2k h, ~384k sentences | Features only, access by request |
| Ego4D NLQ | Grauman et al., CVPR 2022 | Natural-language queries over long egocentric video | check | Licence agreement required |

## Short / medium clip grounding (sanity checks, baselines)

| Dataset | Paper (verify) | Notes |
|---|---|---|
| Charades-STA | Gao et al., "TALL", ICCV 2017 | ~30 s indoor clips; the standard TSG benchmark. **Sanity check only** for us |
| ActivityNet Captions | Krishna et al., ICCV 2017 | Minutes-long YouTube videos with dense captions |
| TACoS | Regneri et al., TACL 2013 | Cooking videos, longer than Charades |
| QVHighlights | Lei et al., NeurIPS 2021 | Queries + moments + saliency; standard for Moment-DETR-style models |

## Traffic-domain leads (for the review paper's traffic angle)

Names only. Verify existence, venue, scale and licence before writing anything about them:
- **CityFlow-NL** (natural-language vehicle retrieval; AI City Challenge track).
- **DoTA**: Detection of Traffic Anomaly (dashcam).
- **CADP**: car accident detection and prediction (CCTV).
- **WTS**: Woven Traffic Safety (traffic-safety video + text descriptions; AI City Challenge).
- UCF-Crime's *RoadAccidents* class.
Search for others with the `literature-review` skill; record each in `thesis/datasets/README.md`.

## Checklist before committing to a dataset

1. Official source URL and version; licence text quoted.
2. Download size vs. free disk (run `python tools/gate0_probe.py --disk <drive>`).
3. Video duration distribution: is it actually long and untrimmed?
4. Annotation format: one moment per query? multiple? any absent-event queries?
5. Can splits be made video-disjoint? Are official splits already video-disjoint?
6. Privacy/ethics: surveillance footage of real people. Note this for the ethics section.
