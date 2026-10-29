# Final Recommendation: Choosing an Expanded CSE Thesis Direction

**Prepared:** 10 October 2026  
**Recommendation confidence:** Moderate; a focused novelty search and small feasibility pilot are still required.

## Bottom line

My first recommendation is **Robust Bengali Information Retrieval Under Orthographic and Query-Form Variation**. It gives you a clear research question, accessible published baselines, manageable computing needs, and a real information-access problem. Crucially, it can be a research thesis without training a new large model: the core contribution is a carefully designed robustness evaluation, transparent query variants, comparative experiments, and reproducible error analysis.

This is a **provisional best fit, not a claim that the gap is proven novel**. MIRACL already provides Bengali retrieval judgments and baseline results, so the proposed contribution must be the validated query-variation evaluation and its analysis—not “Bengali search” itself. Before committing, search for newer papers on Bengali transliteration, spelling variation, and code-mixed retrieval. If a similar benchmark already exists, replicate it carefully or choose a less studied variation rather than claiming first-ever novelty.

The strongest alternatives are (1) exploit-aware open-source dependency vulnerability prioritization and (2) repeatability of software-energy measurements. API authorization test coverage is a strong security alternative, especially if you can access an appropriate supervisor.

## The five domains I would investigate further

### 1. Cybersecurity and software supply-chain security

**Why it deserves attention:** Third-party packages, package versions, build processes and APIs create real security dependencies. Public sources such as [OSV](https://google.github.io/osv.dev/api/), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and [OpenSSF Scorecard](https://openssf.org/projects/scorecard/) make empirical work possible without private enterprise data.

**Research questions worth asking:** Do multi-signal vulnerability rankings reduce maintainer triage effort over severity-only rankings? What do security tools miss about object/role/property-level authorization? Do public project-health signals identify risks that severity scores do not?

**Trade-off:** Security topics can be highly practical, but labels and identifiers are imperfect. A data join that cannot be validated should trigger a scope change quickly.

### 2. Information retrieval and lower-resource language access

**Why it deserves attention:** Having documents online does not mean people can find them, especially when spelling, script and query form differ. [MIRACL](https://aclanthology.org/2023.tacl-1.63/) includes Bengali and published retrieval baselines; [BEIR](https://arxiv.org/abs/2104.08663) is a useful reminder that systems should be tested across more than one narrow condition.

**Research questions:** How much retrieval quality is lost under transliteration, spelling variants and code-mixing? Which retrieval systems remain robust? What quality/latency trade-off would be practical for a resource-constrained search system?

**Trade-off:** It overlaps with NLP/AI technology, but the thesis need not be model-centric. The research center is benchmark design and system evaluation. Novelty depends on how new and carefully validated the challenge set is.

### 3. Green software and energy-efficient computing

**Why it deserves attention:** As more services and data workloads run continuously, energy efficiency becomes a systems and software-design question. The 2024 [Green Software Measurement Model](https://doi.org/10.1016/j.future.2024.01.033) identifies measurement uncertainty and a lack of standardization as important issues; the [Software Carbon Intensity specification](https://greensoftware.foundation/standards/sci/) offers a consistent way to report emissions per unit of useful work.

**Research questions:** Are measured savings repeatable? Does the ranking of implementations change with workload size or background load? How much does the measurement tool itself affect results?

**Trade-off:** Excellent sustainability and systems angle, but only a good thesis if credible energy measurement is available and the system boundary is honestly reported.

### 4. Climate and disaster geospatial computing

**Why it deserves attention:** Remote sensing can support flood mapping and disaster assessment, but a visually convincing output is not enough. [Sen1Floods11](https://ieeexplore.ieee.org/document/9150760) is a multi-event Sentinel-1 benchmark; [Copernicus](https://dataspace.copernicus.eu/about) provides openly accessible Sentinel data.

**Research questions:** How well does a flood-map model transfer to an unseen event? Do random chip splits exaggerate real-event performance? Where are the most consequential errors and how uncertain are they?

**Trade-off:** High societal relevance and a strong scientific-computing angle, but preprocessing, labels and storage make it higher-risk than the first three topics.

### 5. Data engineering, reliability and reproducible science

**Why it deserves attention:** Data can be corrupted by duplicates, gaps, delayed events, schema changes or leakage between training and test data. This matters to analytics well beyond AI. Kapoor and Narayanan report leakage problems across 294 papers and 17 fields ([2023 paper](https://doi.org/10.1016/j.patter.2023.100804)); a 2025 overview details multiple leakage scenarios ([paper](https://doi.org/10.1186/s40537-025-01193-8)).

**Research questions:** How much do realistic event faults change the correctness/latency/resource trade-off? How sensitive are environmental benchmark results to leakage-safe spatial or temporal splits? Which lightweight data-quality checks prevent the most consequential errors?

**Trade-off:** It can produce useful non-ML CSE research, but a broad “data pipeline” topic turns into system building. A narrow fault matrix, split design or workload is necessary.

## Strongest three thesis topics

### 1. Robust Bengali IR under query-form variation — best overall fit

The published MIRACL benchmark makes the baseline setup relatively clear, and metrics such as nDCG@10, MRR@10 and Recall@100 are standard. You can make a meaningful contribution with 150–250 held-out queries, a small human-validated set of variants, and three retrieval approaches. There is no need to train a model from scratch.

**What counts as success:** A reproducible estimate of the loss in retrieval quality under each query variation, an honest analysis of whether a hybrid retriever helps, and a useful explanation of which cases fail. A finding that no approach is robust enough can be academically meaningful.

### 2. Exploit-aware dependency vulnerability prioritization

A practical cybersecurity study with public data and clear ranking evaluation. Compare severity-only prioritization to a small number of predeclared signals, using CISA KEV entries only as a narrow external reference for known exploitation—not a universal truth label.

**What counts as success:** Evidence about top-k triage quality and alert burden, plus an auditable account of missing or mismatched identifiers. This ranks second because the join between package advisories and known-exploited CVEs may be too sparse; run that check before proposal approval.

### 3. Software-energy measurement repeatability

A systems-oriented topic with direct sustainability relevance and no requirement to use AI. It can ask whether observed savings are larger than measurement noise, whether rankings change when the workload changes, and which reporting details make results reproducible.

**What counts as success:** A transparent measurement protocol and repeated data with uncertainty. This ranks third because you must verify instrumentation before deciding; proxy estimates cannot be described as directly measured energy without qualification.

## Best overall topic: detailed plan

### Recommended title

**Robust Bengali Information Retrieval Under Orthographic and Query-Form Variation: A Reproducible Comparison of Lexical, Dense, and Hybrid Search**

### Why the problem matters

Information access can fail even when high-quality information is already available. A search engine trained/evaluated only on well-formed queries can underperform when people type common spelling alternatives, Romanized Bangla or mixed Bengali-English text. The problem is testable without assuming a model is the only solution.

### Evidence for a research foundation

MIRACL is a published multilingual retrieval benchmark with Bengali relevance judgments and baseline scores ([paper and dataset description](https://aclanthology.org/2023.tacl-1.63/)). Its results support direct comparisons between BM25, dense retrieval and hybrid methods. BEIR's heterogeneous benchmark is a useful precedent for testing beyond one narrow setting ([paper](https://arxiv.org/abs/2104.08663)). These sources establish available infrastructure and evaluation practice; they do **not** by themselves prove the specific query-variation gap is novel.

### The realistic research contribution

The minimum viable contribution is:

- A documented subset of Bengali retrieval queries and a small, human-validated challenge set.
- A fair comparison of BM25, one multilingual dense retriever, and one hybrid method.
- Robustness-drop, ranking-quality and latency measurements for each query type.
- An error analysis and open evaluation code, subject to dataset licensing rules.

That is narrower and more defensible than building a Bangla RAG chatbot and declaring it useful based on a few demonstrations.

### How to test it

Use a fixed dataset split and freeze the final test set before tuning. Make a set of query variants only for a subset of held-out queries. Have two Bengali-proficient reviewers check meaning preservation and document disagreements. Evaluate nDCG@10, MRR@10, Recall@100, latency and memory; report per-variant performance and confidence intervals. Do not use a test set repeatedly to choose a model. If only one reviewer is available, say so and reduce the strength of the claims.

### Resources and skills

Essential: MIRACL Bengali data and its documented terms, BM25 retrieval implementation, a released multilingual embedding/retrieval model, an evaluation library, Python, basic paired statistics and Bengali-proficient query validation. A GPU is optional if the candidate dense model is small enough to run on CPU or inference can be batched. Do not begin model training before the baselines work.

### Main trade-offs

The benchmark is primarily Wikipedia retrieval, so findings do not automatically generalize to government forms, health information or all Bengali web search. Constructed query variants may not represent real user behavior. A small reviewer panel may not represent all dialects or literacy levels. State these limitations openly, and do not claim broad population-level impact.

### Fallback plan

If the full challenge set is too hard to create, reduce it to two variants—spelling variation and Romanized Bangla—and 100–150 queries. If dense model inference becomes too expensive, compare BM25 with one available multilingual model and focus on reproducibility plus error analysis. If recent work already covers those variants, choose the least-studied validated category or pivot to a replication/extension with a clearly distinct corpus or latency constraint.

## Topics to avoid or heavily narrow

- **Generic crop-disease classifier:** A crowded area with existing field datasets and recent cross-domain studies; the broad limitation is already known. Only proceed with a novel, carefully checked reliability question.
- **Generic phishing or intrusion detector:** Often just a public dataset plus a standard classifier. Require temporal generalization, meaningful threat modeling or a clearly different evaluation target.
- **Generic Bangla RAG chatbot:** A demo is not a research contribution. Evaluate retrieval and citation correctness under a fixed corpus, query set and failure taxonomy if you choose this family.
- **Blockchain for public records:** Do not assume decentralization is needed. Compare it against signatures, append-only logs and ordinary databases under a threat model.
- **New AI model requiring large training resources:** Training cost does not imply research value, and it increases schedule risk.
- **Clinical prediction or diagnosis without approved data and domain supervision:** The validation/ethics burden is inappropriate for a short student project.
- **A Bangladesh-only OpenAQ forecast before checking sensor coverage:** Data availability is an empirical question; perform the pilot first.

## First four weeks: practical work plan

### Week 1 — Reproduce the landscape and check the data

- Read the MIRACL TACL paper and skim its data/evaluation setup.
- Search 2022–2026 papers for “Bengali information retrieval,” “Bangla transliteration retrieval,” “Romanized Bengali search,” “code-mixed retrieval,” “query variation,” and papers citing MIRACL.
- Download the data using the official route; inspect fields, split sizes, judgments, language representation and applicable terms.
- Produce a one-page table of the closest 8–12 papers: RQ, corpus, query type, retrieval methods, metrics, finding, limitation and what differs.

**Week 1 deliverable:** a source-linked literature map and data-access confirmation—not code-heavy implementation.

### Week 2 — Replicate a transparent baseline

- Set up one retrieval environment with pinned versions.
- Run BM25 on the official development split and compare the metrics with the paper as closely as differences in implementation permit.
- Record hardware, memory, runtime, tokenization and preprocessing.
- Inspect a handful of failed and successful queries and verify that the relevance judgments are interpreted correctly.

**Week 2 gate:** If the data do not download, its terms do not permit the intended use, or the baseline cannot be reproduced reasonably, resolve this before expanding the scope.

### Week 3 — Prove the challenge set can be made reliably

- Define two or three variant classes, not an unlimited list.
- Create 30–50 pilot variants from a small held-out query subset.
- Have at least two Bengali-proficient reviewers judge whether the query still expresses the same information need; measure agreement and keep notes on disagreements.
- Decide how to report query-level pairing, variant difficulty and exclusions.

**Week 3 gate:** If the variants often change the meaning or reviewer agreement is poor, simplify the transformations or redesign the task.

### Week 4 — Freeze the thesis question and pre-defence path

- Run a small comparison of BM25 and one available multilingual dense retriever on original and pilot queries.
- Measure quality, runtime and memory on the same machine.
- Check whether newer papers already answer the same robustness question.
- Finalize two to four research questions, a split protocol, a metric table, risks, ethics requirements and a fallback.
- Draft the proposal title and contribution statement with the supervisor.

**Week 4 deliverable:** a defensible proposal with related work, data evidence, pilot numbers, clear evaluation and fallback—rather than a polished prototype with an unverified gap.

## Semester milestones at a glance

| Period | Required milestone | Go/no-go decision |
|---|---|---|
| Month 1 | Related work, confirmed data, baseline and query-variant pilot | Is the gap still credible and measurable? |
| Month 2 | Final method, RQs, evaluation plan, first preliminary results | Can the scope be defended at pre-defence? |
| Month 3 | Challenge set frozen and validated; all baselines running | Does the protocol avoid test leakage? |
| Month 4 | Main experiments and statistical analysis | Are the results reproducible and informative? |
| Month 5 | Error analysis, robustness checks, limitations | Is the claim no broader than the evidence? |
| Month 6 or final thesis window | Writing, supervisor revisions, reproducibility artifacts, defence | Can another student reproduce the key results? |

Adjust the month sequence to the actual university calendar. The schedule intentionally puts literature validation and a real baseline before large-scale implementation.

## References to begin with

1. Zhang et al., “MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages,” TACL 2023. https://aclanthology.org/2023.tacl-1.63/
2. Thakur et al., “BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models,” 2021. https://arxiv.org/abs/2104.08663
3. Kapoor & Narayanan, “Leakage and the reproducibility crisis in machine-learning-based science,” Patterns 2023. https://doi.org/10.1016/j.patter.2023.100804
4. Sasse et al., “Overview of leakage scenarios in supervised machine learning,” Journal of Big Data 2025. https://doi.org/10.1186/s40537-025-01193-8
5. Green Software Measurement Model, Future Generation Computer Systems 2024. https://doi.org/10.1016/j.future.2024.01.033
6. “A dataset on vulnerabilities affecting dependencies in software package managers,” Data in Brief 2025. https://doi.org/10.1016/j.dib.2025.111903
7. “Software Composition Analysis and Supply Chain Security in Apache Projects: an Empirical Study,” MSR 2025. https://doi.org/10.1109/MSR66628.2025.00027
8. OWASP API Security Top 10 2023. https://api-security.owasp.org/editions/2023/en/0x11-t10/
9. Sen1Floods11: Sentinel-1 flood benchmark. https://ieeexplore.ieee.org/document/9150760
10. Yang et al., “From laboratory to field: cross-domain few-shot learning for crop disease identification in the field,” 2024. https://doi.org/10.3389/fpls.2024.1434222
