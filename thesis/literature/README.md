# Literature

| Path | Purpose |
|---|---|
| `LITERATURE_MATRIX.md` | One verified entry per paper, shared by the review paper and the thesis |
| `papers/` | PDFs + `papers/README.md` index (marks which files are citable) |
| `notes/` | Reading notes: `notes/<bibkey>.md` or `notes/<member>_<theme>.md` |

## Adding a paper (humans and agents)

1. Find the **official** version (publisher, CVF Open Access, ACL Anthology, OpenReview, arXiv). Prefer the peer-reviewed version over the preprint.
2. Check title, authors, year, venue and DOI/arXiv ID on that page.
3. Add the BibTeX entry to `../review_paper/references.bib` (with `doi` or `eprint`), then run `python tools/verify_references.py thesis/review_paper/references.bib`.
4. Add a matrix entry (template in `LITERATURE_MATRIX.md`) noting **how deeply you read it** (full text / abstract only) and the page or table behind each number you record.
5. If you add the PDF, add a row to `papers/README.md`.

Never record a number you did not see in the paper. Write `[not checked]` instead.
