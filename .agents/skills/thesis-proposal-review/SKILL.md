---
name: thesis-proposal-review
description: Audits thesis proposals, research papers, advisor briefs, and defence slide decks for internal consistency, scientific rigor, unsupported claims, and defence readiness.
---

# Thesis Proposal Review Skill

## 1. When to Activate
Activate this skill when:
- Reviewing drafted thesis proposal sections, chapters, abstracts, advisor briefing notes, or defence slides.
- Auditing the logical and empirical consistency between Research Questions (RQs), Methodology, Results, and Conclusions.
- Checking for unsupported novelty claims, unverified citations, or exaggerated generalizations.
- Preparing for the Month-3 Pre-Defence or Final Undergraduate Thesis Defence.
- Auditing advisor documents such as `ADVISOR_BRIEF.md`.

## 2. Required Inputs
Before conducting a review, gather:
- **Draft Manuscript / Proposal:** The target text (Markdown, LaTeX source, or presentation outline).
- **Core Thesis Blueprint:** Canonical research documents (`THESIS_RESEARCH_MASTER.md`, `THESIS_TOPIC_SHORTLIST.md`, `LITERATURE_EVIDENCE_MATRIX.md`).
- **Target Audience / Milestone:** Advisor consultation, Month-3 Pre-Defence Committee, or Final Thesis Examination.

## 3. Ordered Workflow

### Step 1: Research Question & Methodology Consistency Audit
- Check alignment between RQs and Experiments:
  - For every stated Research Question ($RQ_i$), is there an explicit, controlled experiment designed to answer it?
  - Does the methodology measure the exact variables required by the RQ?
  - Are metrics appropriate for the question (e.g., if claiming improved calibration, is ECE/Brier score evaluated, not just accuracy)?

### Step 2: Novelty & Overclaim Detection
- Audit all claims of novelty, superiority, and generality:
  - Flag phrases like *"first ever"*, *"completely novel"*, or *"outperforms all existing methods"*. Verify whether literature actually supports this.
  - Check whether the baseline models represent the true current state of the art or merely outdated/weak strawmen.
  - Verify that claims do not rely on rejected directions (e.g., protein-AI / ESM-2).

### Step 3: Citation & Provenance Integrity Verification
- Perform a systematic citation check:
  - Verify that all cited authors, venues, and publication years correspond to real, verified publications.
  - Ensure that claims cited from literature are not distorted (e.g., confirming whether an author claimed $+15\%$ on a 7B model vs. a 70B model).
  - Verify that preprints are accurately identified as preprints rather than peer-reviewed proceedings.

### Step 4: Results, Discussion, and Conclusion Alignment
- Check internal narrative consistency:
  - Do the conclusions strictly follow from the presented quantitative tables, or do they jump to speculative claims?
  - Are negative results, limitations, and failure cases transparently reported and analyzed?
  - Does the abstract accurately reflect what was actually implemented and measured, rather than what was planned?

### Step 5: Defence Vulnerability & Committee Question Simulation
- Simulate challenging cross-examination questions from departmental defence committee members:
  - *"Why didn't you compare against Baseline X?"*
  - *"Isn't this just an engineering wrapper over Library Y?"*
  - *"How do you know this improvement isn't just an artifact of your random seed or dataset split?"*
  - Provide concise, bulletproof rebuttal strategies for each simulated question.

## 4. Expected Output Structure
When delivering a review report, produce:
```markdown
### Thesis Document Review: [Document Title / Section]
- **Review Summary:** [Overall evaluation: Ready / Minor Revisions / Major Structural Pivot Required]
- **Internal Consistency Audit:**
  - *RQ-to-Method Alignment:* [Pass / Gap identified]
  - *Method-to-Result Alignment:* [Pass / Inconsistency identified]
  - *Result-to-Conclusion Alignment:* [Pass / Overclaim identified]
- **Flagged Overclaims & Unsupported Assertions:**
  - *Location / Quote:* "[Specific text]" $\rightarrow$ *Issue & Suggested Revision*
- **Citation & Provenance Check:** [All verified / X citations require verification]
- **Simulated Defence Committee Questions & Rebuttals:**
  1. *Q:* "[Challenging question on methodology/novelty]"
     *Suggested Rebuttal:* "[Evidence-grounded response citing specific controls]"
- **Actionable Next Steps:** [Bulleted checklist of prioritized edits]
```

## 5. Source Verification and Evidence Requirements
- Never certify a document as "defence-ready" if it contains unverified citations or un-run experimental claims.
- Verify all cited quantitative numbers against raw experimental logs or the `LITERATURE_EVIDENCE_MATRIX.md`.
- Ensure supervisor constraints (CV, IP, NLP, LLM priority; zero ESM-2) are strictly respected across all sections.

## 6. Common Failure Modes
- **The Halo Effect:** Assuming that fluent prose or impressive diagrams compensate for a missing control baseline.
- **Speculative Conclusions:** Letting the conclusion assert that the method "solves real-world AI reliability" when it was only tested on 500 benchmark queries.
- **Ignoring Negative Results:** Glossing over cases where the baseline beat the proposed method, which defence examiners immediately notice.
- **Unaddressed Committee Biases:** Failing to anticipate that local examiners prioritize measurable engineering contributions and public reproducibility.

## 7. Reporting Uncertainty and Missing Information
- If an empirical claim cannot be verified because experimental logs are absent, flag as: `Unverified Finding: Requires Raw Log / Checkpoint Verification`.
- Clearly separate structural writing issues from foundational scientific flaws.

