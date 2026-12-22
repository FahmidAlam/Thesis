---
name: vlm-query-understanding
description: Guides the language and vision-language side of rare-event video retrieval — text query encoding with CLIP/SigLIP/video-text models, prompt and paraphrase sensitivity, verb/motion blindness probes, LLM/VLM query rewriting or reranking, and calibrated absent-event ("No Relevant Event Found") rejection. Use when designing or debugging how natural-language queries are matched to video, building negative/absent queries, or writing the review paper's VLM applications section.
---

# VLM & query-understanding skill

Scope: only the text and vision-language parts of the active thesis (`thesis/PROJECT_BRIEF.md`). Not for standalone NLP topics.

## 1. Query encoding checks (do before any experiment)

1. **Token limits:** CLIP's text encoder takes 77 tokens; check the exact limit of any other encoder on its model card. Measure query lengths in the dataset and count how many would be truncated. Truncation can silently drop the event clause.
2. **Normalization:** lowercase, strip timestamps/IDs embedded in annotation text, keep negations, and record every transformation.
3. **Prompt templates:** compare the raw query with templated forms ("a surveillance video of …"). Choose on dev only.

## 2. Known weakness to test: nouns over verbs

Frame-level image–text encoders tend to match scene nouns ("car", "road", "person") more than brief actions ("falls", "crashes", "runs a red light"). Probe it:
- **Verb-swap test:** same nouns, different action ("a person falls on the road" vs. "a person walks on the road"). Does the top segment change?
- **Paraphrase test:** meaning-preserving rewrites on held-out videos. Report the variance in R@1.
- **Noun-only test:** drop the verb; if scores barely change, the model is ignoring the action.
Log the results as evidence for or against the need for motion-aware (video–text) encoders.

## 3. Absent-event (no-match) rejection

1. Build negatives inside the **same split**: (a) real queries paired with videos where that event does not occur (verified by annotations), and (b) normal-only videos with anomaly queries.
2. Candidate confidence scores: peak window similarity; peak minus video median (background margin); z-scored peak; Stage-2 refined score.
3. Fit/choose the score and threshold **on dev only**, freeze, then evaluate on test: AUROC, FPR@95%TPR, accept/reject accuracy (see `thesis/src/rare_event_retrieval/metrics.py`).
4. Report the trade-off: how much R@1 is lost on present queries at the chosen threshold.

## 4. LLM/VLM extensions (optional, Gate-0 first)

- **Query expansion/rewriting** with an LLM (e.g. generate synonyms or visual descriptions), as an ablation that must be compared at equal compute.
- **VLM reranking** of the top-K Stage-1 windows with a compact open VLM: measure VRAM and seconds per window first; budget the number of windows.
- No paid APIs in the evaluation loop; use open models, and record model ID, version, precision and prompt.
- Watch for **data contamination**: a VLM may have seen benchmark videos or captions during pretraining. Mention it as a limitation.

## 5. Review-paper support

For the "Applications (VLMs)" section, organize by role: (1) frozen dual encoders for zero-shot retrieval, (2) video–text pretrained encoders, (3) VLM/LLM rerankers and captioners, (4) agentic/RAG pipelines over long video. For each, give its strengths, its costs, and evidence from verified papers only.

## Output format

```markdown
### Query/VLM note: <topic>
- Encoder(s) + limits checked:
- Probe or design:
- Dev-only choices made:
- Metrics + result (with run folder) or "not yet run":
- Limitations / contamination risk:
```
