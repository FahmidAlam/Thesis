# Can AI Explain Which Pixels Make a Photograph Suspicious?

**Owner:** Anika | **Topic:** C

**Domain:** Image Processing, Image Forensics, Computer Vision and Explainable AI.

**Research question:** How accurately do AI explanation/localization maps identify the true manipulated region, and how robust are these explanations after realistic image transformations?

## Problem

Research-oriented description: **Explainable Image Manipulation Localization**.

A detector can classify an image correctly while marking the wrong area. The study asks whether spatial maps identify the manipulated region and remain useful after realistic transformations.

## Initial method and evaluation

Use a suitable pretrained manipulation detection/localization model producing heatmaps or masks. Compare against checked manipulation masks. Evaluate IoU, Dice/F1, pixel-level AUROC, precision, recall and an explicitly defined localization error where appropriate. Compare originals and compressed/resized variants; include visual error analysis. Align transformed masks with images using documented interpolation and coordinate handling; choose thresholds on development data. Heatmap overlap measures localization, not automatically explanation faithfulness.

## Data possibilities and unresolved questions

CASIA v2 resources, Columbia Image Splicing Dataset, other verified resources, or controlled edits of openly licensed/self-created photographs with saved masks. Verify mask provenance/quality, access and licenses rather than assuming all releases contain masks. Keep source photographs, edits and transformed variants in one split. Avoid private IDs and personal photographs without permission. Checkpoint, dataset release, transform levels and explanation/localization interpretation remain unresolved.

## Evidence status and next checks

This is a preliminary direction, not a completed literature review or verified novelty claim. Dataset access, licenses, annotation suitability, official checkpoints and software compatibility require verification. No dataset was downloaded, model run or performance result established by this transition. Read `../../shared/RESEARCH_STANDARDS.md` and `../../shared/TIMELINE_AND_FEASIBILITY.md` before planning experiments.

Use literature/, datasets/, methodology/, experiments/ and advisor_material/ for substantive future work; empty directories are reserved locally, without filler documents. Keep sources, split manifests, configurations, predictions and logs when generated.
