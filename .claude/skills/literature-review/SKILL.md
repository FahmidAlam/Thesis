---
name: literature-review
description: Finds, screens, verifies and records research papers for the video-retrieval review paper and thesis. Use when searching for papers (arXiv, IEEE, ACM, CVF, Scholar), running PRISMA-style screening, checking that a citation's title/authors/venue/DOI are correct, adding BibTeX entries, building the evidence matrix, tracking competing work and counter-evidence, or judging whether a source is peer-reviewed, a preprint or an AI summary.
---

# Literature review skill

**Prime directive (supervisor):** no hallucination, no wrong information, no wrong reference. A gap in the bibliography is acceptable; a wrong entry is not.

## 0. Check your tools first (every session)

State which of these you actually have right now: web search, arXiv MCP / arXiv API, Firecrawl, PDF reading, shell. **If you have no web or paper access, do not verify anything from memory.** Instead, list what needs verifying and mark it `[UNVERIFIED]`. Running `python tools/verify_references.py` needs only Python and internet.

## 1. Search (record everything)

1. Use the review protocol: `thesis/review_paper/PROTOCOL.md` (research questions, sources, search strings, inclusion/exclusion).
2. Run each search exactly as written; log it in `thesis/review_paper/screening/search_log.csv` (date, database, query string, filters, hit count, who).
3. Sources by priority: CVF Open Access (CVPR/ICCV/WACV), ACL Anthology, OpenReview (ICLR/NeurIPS), IEEE Xplore, ACM DL, arXiv (cs.CV, cs.IR, cs.MM), DBLP for metadata, Semantic Scholar/Google Scholar for citation chasing.
4. **Snowball:** check the reference lists and "cited by" of key papers (e.g. UCA, CONE, AKS) and log what you add.

Starter query blocks (combine and adapt per database):
```
A: "temporal grounding" OR "moment retrieval" OR "video grounding" OR "temporal sentence grounding"
B: "long video" OR "untrimmed" OR "hour-long" OR "needle in a haystack"
C: "surveillance" OR "traffic" OR "anomaly" OR "accident" OR "rare event"
D: "vision-language" OR CLIP OR "multimodal large language model" OR "video LLM"
E: "keyframe selection" OR "frame sampling" OR "efficient" OR "coarse-to-fine"
F: "text-to-video retrieval" OR "video retrieval" OR "video search"
```

## 2. Screen (PRISMA 2020)

- Stage 1 title/abstract → Stage 2 full text. Log every record in `screening/screening_log.csv` with decision and **reason** for exclusion (counts feed the PRISMA flow diagram).
- Deduplicate (same paper as arXiv + venue version → keep the venue version, note the arXiv ID).
- When unsure, mark `maybe` and flag for a teammate. Never silently drop.

## 3. Verify each included paper

For every paper, before it enters any draft:
1. Open the **official** page (publisher / CVF / ACL Anthology / OpenReview / arXiv abs page).
2. Confirm title (exact), all authors (order), year, venue (main conference vs. workshop vs. journal), DOI or arXiv ID.
3. Classify status: `journal | conference | workshop | preprint | withdrawn`. An arXiv paper later published at a venue → cite the venue version.
4. Add BibTeX to `thesis/review_paper/references.bib` with `doi` or `eprint`; key `firstauthorYEARfirstword`.
5. Run `python tools/verify_references.py thesis/review_paper/references.bib` and fix every `MISMATCH`, `NOT_FOUND` and `NO_ID`; look manually at `CHECK`/`EXISTS`.
6. For each number you extract (dataset size, score), note the page/table. If you only read the abstract, say so.

Red flags: an AI summary as a source; a citation with a DOI whose title doesn't match; "predatory" venues; a retracted/withdrawn paper; numbers that appear only in blog posts. The PDFs `Academic Review and Gap Analysis…` and `VR_Papers_and_Datasets_Summary` in `thesis/literature/papers/` are AI summaries and **must not be cited**.

## 4. Record in the evidence matrix

Append to `thesis/literature/LITERATURE_MATRIX.md` using its template (read depth, theme, method, data & metrics with page/table, relevance, limitations/counter-evidence, who/when). Update `thesis/literature/papers/README.md` if you add a PDF.

## 5. Competing work and counter-evidence

Keep `.agents/skills/rare-event-video-retrieval/references/competitor-watchlist.md` in mind. For each close competitor write: what it already does, under what budget/data, and exactly how our thesis differs. Log papers that **weaken** our gap as prominently as those that support it.

## 6. Report back format

```markdown
### Literature update — <date> — <member/agent>
- Tools available this session: …
- Searches run: <ids from search_log.csv>
- Screened: N (included X, excluded Y, maybe Z)
- Verified & added to bib/matrix: <keys>
- Still unverified: <list + why>
- Notable competitor / counter-evidence: …
```
