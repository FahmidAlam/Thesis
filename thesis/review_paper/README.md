# Review paper — video retrieval (traffic + general)

**Goal:** a Q1-journal-level review paper, submitted before the pre-defence (team meeting 2026-12-10).
**Supervisor's non-negotiables:** factual text · no hallucination · no wrong information · no wrong references.
**Style models:** the review papers in `../../Jalal Sir's papers/` (e.g. *Vision-Language Models in Healthcare: A Comprehensive Review from Data to Diagnosis*). Read them for structure, depth and tone — do not copy text.

## Workflow (from the meeting)

`screening` → `draft` → `each member chooses sections (individual)` → `every update is individual`

1. **Protocol** (`PROTOCOL.md`): fix research questions, databases, search strings, inclusion/exclusion before searching.
2. **Screening** (`screening/`): log every search and every screened paper (include/exclude + reason). This produces the PRISMA flow diagram.
3. **Evidence**: included papers go into `../literature/LITERATURE_MATRIX.md` with verified metadata.
4. **Drafting** (`sections/`): each member drafts their own sections, citing only verified entries from `references.bib`.
5. **Verification**: `python tools/verify_references.py thesis/review_paper/references.bib` must report zero problems before submission.

## Section plan and owners

| # | Section (meeting structure) | File | Owner | Status |
|---|---|---|---|---|
| 1 | Introduction | `sections/01_introduction.md` | | todo |
| 2 | Background study | `sections/02_background.md` | | todo |
| 3 | Review methodology (PRISMA) | `sections/03_review_methodology.md` | | todo |
| 4 | State of the art (SOTA) | `sections/04_sota.md` | | todo |
| 5 | Data (datasets) | `sections/05_datasets.md` | | todo |
| 6 | Application (VLMs) | `sections/06_applications_vlms.md` | | todo |
| 7 | Evaluation methodologies | `sections/07_evaluation.md` | | todo |
| 8 | Challenges & ethical considerations | `sections/08_challenges_ethics.md` | | todo |
| 9 | Future directions | `sections/09_future_directions.md` | | todo |
| 10 | Conclusion | `sections/10_conclusion.md` | | todo |

Put your name in **Owner** to claim a section. Only the owner edits that file.

## Citation rules

- Cite as `[@bibkey]` in Markdown drafts; every key must exist in `references.bib`.
- Add a BibTeX entry only after checking it against the publisher/DOI/arXiv page. Include `doi` or `eprint` (arXiv ID) so the verifier can check it.
- Mark preprints with `note = {Preprint}`.
- Never cite the AI-generated summaries in `../literature/papers/` (see its README).
