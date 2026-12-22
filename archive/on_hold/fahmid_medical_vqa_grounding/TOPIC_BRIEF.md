# Spatial Grounding and Selective Abstention for Medical Visual Question Answering

**Owner:** Fahmid | **Topic:** B

**Domain:** Medical Computer Vision, Vision-Language Models and Reliable AI.

**Research question:** At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?

## Problem

A plausible medical answer may come from language patterns or irrelevant image regions, rather than the anatomy needed by the question.

## Initial method and evaluation

Restrict to one modality and a small set of visually answerable closed-answer questions. Compare question-only and frozen image/text feature baselines where appropriate. Compare confidence-only refusal with a region-consistency rule at matched answer coverage. Calibrate on development data only. Contrast relevant-region perturbation with equal-area irrelevant-region and random-region controls; evaluate controlled noise/contrast levels. Report answer accuracy, accepted-answer error, coverage and degradation-specific performance. Evaluate localization independently on checked region labels.

## Data possibilities and unresolved questions

SLAKE, VQA-RAD, or justified verified alternatives. Existing masks/boxes are not automatically question-specific evidence. Check image reuse, licenses, patient/source linkage and duplicates; keep all questions and corruptions from one image in one split and group by patient/source where identifiers allow. Record missing linkage. Obtain qualified review for uncertain question-region mappings; exclude unsupported mappings. Do not fabricate medical ground truth. Region perturbation can introduce artifacts and is not proof of causal reasoning. This is not a clinically validated diagnostic system. Modality, answer set, label-review access and suitable checkpoint remain unresolved.

## Evidence status and next checks

This is a preliminary direction, not a completed literature review or verified novelty claim. Dataset access, licenses, annotation suitability, official checkpoints and software compatibility require verification. No dataset was downloaded, model run or performance result established by this transition. Read `../../shared/RESEARCH_STANDARDS.md` and `../../shared/TIMELINE_AND_FEASIBILITY.md` before planning experiments.

Use literature/, datasets/, methodology/, experiments/ and advisor_material/ for substantive future work; empty directories are reserved locally, without filler documents. Keep sources, split manifests, configurations, predictions and logs when generated.
