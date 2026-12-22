---
name: review-paper-writing
description: Drafts, structures and improves sections of the team's Q1-level review paper on video retrieval (traffic + general video retrieval) with zero-hallucination, verified-citation discipline. Use when outlining or writing a section (introduction, background, review methodology/PRISMA, SOTA, datasets, VLM applications, evaluation, challenges and ethics, future directions, conclusion), building comparison tables or taxonomies, writing the abstract, or preparing the paper for journal submission.
---

# Review-paper writing skill

The deliverable, structure, owners and workflow are in `thesis/review_paper/README.md`. The supervisor's reference reviews are in `Jalal Sir's papers/`; study their structure and depth (e.g. *Vision-Language Models in Healthcare: A Comprehensive Review from Data to Diagnosis*). Never copy their text.

## Hard rules

1. **Only cite keys that exist in `thesis/review_paper/references.bib` and have been verified** (`literature-review` skill). If the evidence is missing, write `[CITATION NEEDED]`. Do not cite from memory.
2. **Every factual sentence is traceable**: to a cited paper (and ideally a page/table) or to our own screening data.
3. **Owner-only edits:** edit only the section files claimed by the member you are working for. Suggestions for other sections go in that member's worklog or a PR.
4. **No numbers without sources.** Dataset sizes, scores and dates must come from the verified matrix entry.
5. **Paraphrase, don't patch-write.** Synthesize across papers ("Three families of approach…"); never paste abstracts.
6. Mark unfinished or uncertain text with `[UNVERIFIED]` / `[TODO]` so it is visible in review.

## What makes a review "Q1-level"

- **A clear contribution statement**: what this review adds over existing surveys (find and cite the existing video-retrieval / temporal-grounding / VAD surveys first, and state the difference: e.g. focus on long-video rare events, traffic, efficiency and absent-event reliability).
- **A transparent method**: PRISMA 2020 flow diagram, databases, dates, search strings, inclusion/exclusion, counts at each stage.
- **A taxonomy**, not a list: organize methods by formulation, supervision, architecture and efficiency strategy (see `rare-event-video-retrieval/references/task-taxonomy.md`).
- **Comparison tables** with consistent columns (method, year/venue, task, backbone, dataset, metric, reported score with source table, code availability). Note when protocols differ and numbers aren't comparable.
- **Critical synthesis**: trends, contradictions, what evidence is weak, and why.
- **Datasets section** with licences, scale, duration, annotation type, and limitations (privacy, bias, short clips).
- **Evaluation section** explaining metrics in plain English and pitfalls (split leakage, protocol mismatch, missing efficiency reporting, no absent-event tests).
- **Challenges & ethics**: surveillance privacy, consent, bias across demographics/locations, dual use, data protection law, compute/energy.
- **Future directions** tied to the gaps identified, not generic wishes.

## Section-drafting workflow

1. Read the section's row in `thesis/review_paper/README.md` and the relevant matrix entries.
2. Write a **bullet outline with citation keys per bullet** first; check every key exists in the bib.
3. Draft prose from the outline (plain-English academic style; define terms at first use).
4. Self-check: run `python tools/verify_references.py thesis/review_paper/references.bib --sections thesis/review_paper/sections`. It must report no missing keys.
5. Update the section header (`Owner`, `Status`, `Last verified`) and log the session in the member's `WORKLOG.md`.

## Section guides (meeting structure)

| Section | Must contain |
|---|---|
| 1 Introduction | Motivation (hours of footage, brief events), scope, contributions of this review, comparison with existing surveys, paper organization |
| 2 Background | Definitions: TVR, VMR/TSG, VCMR, VAD, long-video grounding; video representation basics; CLIP-style contrastive learning |
| 3 Review methodology | RQs, PRISMA flow, databases, dates, strings, criteria, screening process, quality assessment |
| 4 SOTA | Taxonomy + method families + comparison tables + trends |
| 5 Datasets | Table of datasets (scale, duration, domain, annotations, licence), traffic/surveillance datasets, limitations |
| 6 Applications (VLMs) | How CLIP/SigLIP/video-LLMs/agents are used for retrieval; traffic/surveillance use cases |
| 7 Evaluation | Metrics (R@K/tIoU, mIoU, mAP, AUC), protocols, efficiency reporting, pitfalls |
| 8 Challenges & ethics | Technical challenges + privacy, consent, bias, misuse, regulation |
| 9 Future directions | Concrete, gap-linked directions |
| 10 Conclusion | Answers to the review RQs; no new claims |

## Before submission

- `verify_references.py` → zero problems; every `[UNVERIFIED]`/`[CITATION NEEDED]` resolved.
- Consistent terminology across sections (one glossary).
- Figures/tables have sources and permissions; redraw rather than copy published figures.
- Check the target journal's author guidelines (length, reference style, review-article requirements) and record the choice in `thesis/DECISIONS.md`.
- Run the `thesis-writing-review` skill for a full audit.
