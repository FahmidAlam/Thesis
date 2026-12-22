---
name: thesis-writing-review
description: Audits the team's written work — review-paper sections, thesis chapters, proposal, pre-defence slides, and manuscripts — for factual errors, unverified or wrong citations, overclaims, plagiarism risk, logical gaps, RQ-objective-metric alignment and clarity, and prepares defence committee questions with answers. Use when asked to review, proofread, critique, check readiness or rehearse a defence.
---

# Thesis & paper review skill

Read `thesis/PROJECT_BRIEF.md` first. Review the document; do not rewrite another member's section unless they asked you to.

## 1. Audit checklist (run in this order)

1. **Citations:** run `python tools/verify_references.py thesis/review_paper/references.bib --sections <folder>`. Then spot-check that each cited paper actually supports the sentence citing it: open the paper or its matrix entry. Flag `[UNVERIFIED]`/`[CITATION NEEDED]` leftovers.
2. **Facts and numbers:** every number traceable to a matrix entry or run folder. Flag any number without a source.
3. **Overclaims:** "first", "novel", "state-of-the-art", "real-time", "robust", "solves" → require evidence; check the competitor watchlist (`.agents/skills/rare-event-video-retrieval/references/competitor-watchlist.md`).
4. **Video-specific traps:**
   - efficiency claimed without decode-time accounting;
   - short-clip (Charades-STA) evidence used for long-video claims;
   - no absent-event evaluation despite promising "No Relevant Event Found";
   - query-level splits (leakage);
   - test-set tuning.
5. **Alignment:** map each objective (O1–O4) and review RQ to a method, dataset, metric and result/plan. List orphans.
6. **Plagiarism/patch-writing risk:** sentences that read like copied abstracts; figures reproduced without permission.
7. **Ethics:** surveillance privacy, consent, bias, misuse discussed where relevant.
8. **Clarity:** terms defined at first use, consistent terminology, plain English, logical flow, figure/table captions self-contained.
9. **Stage fit:** pre-defence (month ~3) needs literature, gap, objectives, methodology, feasibility and an optional pilot, *not* final results; final defence needs executed experiments with CIs.

## 2. Defence rehearsal

Generate the 5 hardest examiner questions for the specific document (e.g. "How is this different from CONE/AKS?", "Why not just decode everything on the GPU?", "How do you know the absent-event negatives are truly absent?", "Isn't UCF-Crime privacy-sensitive?", "Your speed-up ignores decoding — why?") with concise, evidence-based answers. Mark any answer we cannot yet support.

## 3. Report format

```markdown
### Review: <document> — <stage> — <date>
- Verdict: ready | minor fixes | major fixes
- Citation check: <tool result summary + spot-check findings>
- Factual/number issues: <location → issue → fix>
- Overclaims & traps: <quote → fix>
- RQ/objective alignment: <pass or orphan list>
- Clarity/style: <top items>
- Defence questions: <Q → A (or "not yet supportable")>
- Priority fixes (max 7): …
```
