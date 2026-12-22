# Review protocol (fill in before searching)

Status: **DRAFT — not yet agreed.** Follows the PRISMA 2020 reporting guideline (Page et al., *BMJ* 2021; doi:10.1136/bmj.n71).

## 1. Title and scope

- Working title: _to decide (task R1)_
- Scope decision: traffic-video retrieval only / general video retrieval with a traffic case study / other — _record in DECISIONS.md_

## 2. Review questions

- RQ1: _e.g. Which methods are used for natural-language retrieval and temporal localization of events in long videos?_
- RQ2: _e.g. Which datasets and evaluation protocols exist, and how do they handle rare or absent events?_
- RQ3: _e.g. How are vision-language models applied, and what are their efficiency costs?_
- RQ4: _e.g. What challenges (privacy, bias, ethics, compute) remain open?_

## 3. Information sources

| Source | Used? | Date searched | Who |
|---|---|---|---|
| IEEE Xplore | | | |
| ACM Digital Library | | | |
| Scopus / Web of Science (if accessible) | | | |
| arXiv (cs.CV, cs.IR, cs.MM) | | | |
| CVF Open Access (CVPR/ICCV/WACV) | | | |
| Google Scholar (supplementary) | | | |

## 4. Search strings (record exactly as run)

```
("video retrieval" OR "moment retrieval" OR "temporal grounding" OR "video grounding")
AND ("natural language" OR "text query" OR "vision-language")
AND ("long video" OR "untrimmed" OR "surveillance" OR "traffic")
```
_Adapt per database; save each variant and the hit count in `screening/search_log.csv`._

## 5. Eligibility criteria

| Include | Exclude |
|---|---|
| Years _(e.g. 2017–2026)_ | Non-English |
| Peer-reviewed journal/conference; preprints only if labelled | No method or evaluation (opinion pieces) |
| Natural-language or event-based video retrieval/localization | Image-only retrieval |
| _add_ | _add_ |

## 6. Screening procedure

- Two-stage: title/abstract, then full text.
- Each record screened by at least one member; disagreements resolved by discussion and logged.
- Record every exclusion reason (needed for the PRISMA diagram).

## 7. Data extraction fields

Task, method family, backbone/encoder, dataset(s), metrics and reported numbers (with table/page), compute cost, code availability, licence, limitations.

## 8. Quality / risk-of-bias assessment

_Decide criteria (e.g. reproducibility: code released? dataset split described? statistical uncertainty reported?)._
