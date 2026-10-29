---
name: literature-review
description: Conducts rigorous scholarly literature reviews, audits claims, verifies paper metadata, tracks counterevidence, and maintains the literature evidence matrix.
---

# Literature Review Skill

## 1. When to Activate
Activate this skill when:
- Conducting comprehensive academic literature searches for thesis topics.
- Verifying whether a proposed research gap is genuine or already solved.
- Auditing paper citations, DOIs, publication venues, and quantitative results.
- Tracking evidence both *supporting* and *challenging* a research hypothesis.
- Updating or expanding `LITERATURE_EVIDENCE_MATRIX.md`.

## 2. Required Inputs
Before beginning a literature review, gather:
- **Research Topic / Query Concepts:** Target domain, core models, task formulation, and failure modes.
- **Inclusion / Exclusion Criteria:** Date range (typically 2022–2026), peer-reviewed proceedings vs. preprints, language constraints.
- **Available Discovery Tools:** Verify which search tools, metadata APIs, or web retrieval mechanisms are actually available in the current environment before executing.

## 3. Ordered Workflow

### Step 1: Query Formulation & Search Logging
- Formulate systematic search queries combining:
  `[Domain / Architecture] AND [Specific Problem / Failure Mode] AND [Benchmark / Method]`
  *(e.g., `"Vision-Language Models" AND ("object hallucination" OR "contrastive decoding") AND "POPE"`)*.
- Record the exact query string, target database (e.g., arXiv, Google Scholar, DBLP, Semantic Scholar), and date of search.

### Step 2: Source Discovery & Venue Classification
- Distinguish publication venues rigorously:
  - **Tier-1 Peer-Reviewed Proceedings:** CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, NAACL, Science, Nature.
  - **Workshops & Secondary Conferences:** BMVC, WACV, ICIP, Findings of ACL/EMNLP.
  - **Preprints:** arXiv, bioRxiv, OpenReview under review (label clearly as *Preprint / Unreviewed*).
- Reject vanity or predatory journals.

### Step 3: Deep Paper Extraction
For each candidate paper, extract:
- Official bibliographic metadata: Authors, Year, Title, Venue, DOI / stable arXiv URL.
- Core technical contribution and architectural mechanism.
- Evaluated benchmarks, datasets, and split protocols.
- Baselines compared and quantitative metrics reported.
- Key quantitative results (with baseline comparisons).
- Author-acknowledged limitations, failure modes, and hardware setups.

### Step 4: Counterevidence & Gap Collision Analysis
- Search specifically for papers that **challenge or restrict** the proposed gap:
  - Has another team published the exact method in 2025–2026?
  - Does an existing paper prove the assumption is false or that baseline models already solve it?
  - Is the problem an artifact of a flawed benchmark rather than a genuine model flaw?
- Document conflicting claims side-by-side.

### Step 5: Evidence Matrix Synthesis
- Integrate findings into the standard tabular and deep-dive formats in `LITERATURE_EVIDENCE_MATRIX.md`.

## 4. Expected Output Structure
When logging an audited paper, produce:
```markdown
### [Citation Key: Author et al., Venue Year]
- **Full Citation:** [Author(s), Year, Title, Conference/Journal, Volume/Pages]
- **DOI / Stable URL:** [https://doi.org/... or https://arxiv.org/abs/...]
- **Relevance:** [Direct relevance to Candidate X]
- **Methodology:** [Technical approach, architecture, loss function]
- **Datasets & Baselines:** [Datasets used, splits, baseline models]
- **Key Quantitative Results:** [Specific numerical metrics: e.g., F1, mAP, AUROC]
- **Explicit Limitations:** [Author-acknowledged limitations or compute constraints]
- **Evidence Assessment:**
  - *Supporting Gap:* [What open problem this paper validates]
  - *Challenging Gap:* [Where this paper restricts or preempts naive ideas]
```

## 5. Source Verification and Evidence Requirements
- **Zero Fabrication:** Never invent paper titles, authors, DOIs, or quantitative scores.
- **Primary Source Check:** Check the actual paper text or official abstract; do not rely on second-hand summaries or conversational memory.
- If a DOI cannot be confirmed, link directly to the stable arXiv abstract page or publisher portal.
- Verify whether an arXiv paper has been accepted to a subsequent peer-reviewed venue.

## 6. Common Failure Modes
- **Confirmation Bias:** Searching only for papers supporting the hypothesis while ignoring papers proving it is already solved.
- **Citation Hallucination:** Accepting an unverified paper cited by an AI without checking its existence.
- **Preemption Blindness:** Missing a preprint published within the last 3–6 months that directly solves the intended contribution.
- **Superficial Reading:** Extracting abstract claims without checking whether experimental baselines were weak or biased.

## 7. Reporting Uncertainty and Missing Information
- If access to a full-text PDF is unavailable, mark: `Audit Status: Abstract / OpenReview Only — Full Text Unverified`.
- If an author’s claims conflict with independent reproduction papers, explicitly state: `Disputed Findings: Claim X questioned by Author Y (Year)`.
- Never claim an experimental check was completed unless primary verification was executed.

