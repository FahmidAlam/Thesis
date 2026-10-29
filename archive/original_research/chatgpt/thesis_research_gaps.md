# Thesis Research Gaps & Literature Evidence Matrix

## How to read this file

Each gap is structured as:

**Problem → Existing approach → Evidence/limitation → Research gap → Testable contribution**

Where possible, limitations are separated into:

- **Author-stated:** directly identified by the authors/review.
- **Methodology-inferred:** an observation derived from how an experiment is designed, not a claim made by the authors.

The distinction matters because a defensible thesis proposal should never turn an inference into a fake citation.

---

# 1. IoT Research Gaps

## Gap IOT-1 — In-dataset IDS performance does not establish generalization

### Problem
IoT intrusion datasets differ in devices, protocols, attack taxonomies, feature distributions, class balance and collection environments.

### Existing approach
A large fraction of IDS studies train and test on a single dataset or on randomly mixed samples from one dataset.

### Evidence
A 2026 cross-dataset study evaluated temporal robustness and cross-domain transfer and reported significant performance degradation when models move to newer or different domains. citeturn625944search7

A separate 2026 paper found near-perfect in-dataset F1 but sharply lower cross-dataset performance and emphasized the role of consistent labeling and feature harmonization. citeturn625944search4

A 2025 IoTGeM study likewise framed limited generalization to unseen datasets as a central problem and used isolated train/test datasets to avoid leakage. citeturn993504search3

### Author-stated limitation
- Cross-dataset generalization is insufficiently demonstrated in prior work.
- Data leakage and local statistical distributions can inflate performance.

### Methodology-inferred limitation
Random train/test splits can allow near-duplicate or highly correlated flows from the same environment to appear in both training and testing, creating optimistic estimates of deployment performance.

### Research gap
**The strongest remaining undergraduate gap is not simply “test cross-dataset.” It is to quantify the trade-off between generalization, calibration and resource cost for lightweight models under a fixed evaluation protocol.**

### Testable contribution
Create a reproducible benchmark across 3 contemporary IoT datasets, using:

- source-only training,
- unseen-dataset testing,
- temporal holdout where timestamps support it,
- fixed model classes,
- macro-F1, FPR/FNR, PR-AUC,
- ECE/calibration,
- latency and memory.

---

## Gap IOT-2 — Dataset imbalance can invalidate “99% accuracy” claims

### Evidence
CICIoT2023 contains highly uneven attack distributions; some DDoS classes contain millions of rows while rare classes can be orders of magnitude smaller. Recent work explicitly discusses severe imbalance. citeturn470925search8turn470925search9

BoT-IoT is also extremely large, reinforcing the danger of treating accuracy as the primary metric. citeturn993504search0

### Research gap
A useful experimental question is whether commonly reported model rankings change when evaluation is done with realistic class weighting, macro metrics and scenario-level holdouts.

### Contribution
A **metric sensitivity study** can show whether model conclusions are stable under:

- raw data,
- class-balanced training,
- class-weighted loss,
- per-scenario holdout,
- macro-F1/PR-AUC instead of accuracy.

This is highly feasible and publication-compatible when performed across multiple datasets.

---

## Gap IOT-3 — Federated learning is promising but often evaluated in unrealistic client conditions

### Evidence
Reviews consistently identify non-IID data, communication overhead, hardware heterogeneity, energy limitations and privacy as practical challenges. citeturn205002search0turn205002search3turn205002search13

### Research gap
A practical undergraduate study can ask whether a chosen FL strategy still provides a useful accuracy/communication trade-off when clients differ in label distributions and compute budgets.

### Contribution
A simulator-based study with 5–10 virtual clients can vary:

- client data imbalance,
- client dropout,
- local epochs,
- aggregation strategy,
- communication compression.

Measure:

- macro-F1,
- convergence rounds,
- transmitted bytes,
- wall-clock training,
- client imbalance sensitivity.

Real hardware is optional rather than required.

---

# 2. HCI Research Gaps

## Gap HCI-1 — Explanations do not have a uniform positive effect on human reliance

### Evidence
The literature is explicitly mixed:

- Explanations influence appropriate reliance in a 200-person IUI experiment. citeturn115048search0
- Explanation + confidence can reduce overreliance while also creating underreliance. citeturn115048search16
- A 2025 CHI study with 308 participants found explanations increased reliance on both correct and incorrect LLM answers, while sources or inconsistencies reduced reliance on incorrect responses. citeturn115048search6
- A 2025 anomaly-diagnosis study found explanation effects vary with agent accuracy and measured both subjective and objective outcomes. citeturn115048search7

### Author-stated limitation
The field lacks agreement on when and how explanation should be used to foster appropriate reliance. Reviews note diversity in definitions and measures. citeturn611925search0turn611925search8

### Research gap
**Adaptive interface policies are less settled than static “show an explanation” designs.** A strong thesis can test whether uncertainty/source/inconsistency cues should be shown differently depending on task difficulty or estimated AI reliability.

### Contribution
A controlled experiment comparing:

1. no explanation,
2. explanation only,
3. explanation + source,
4. explanation + source + uncertainty/inconsistency cue.

Primary endpoint: **appropriate reliance**, not trust alone.

---

## Gap HCI-2 — Trust and reliance should not be treated as identical

### Evidence
A 2026 CHI extended abstract reports a dissociation between trust and reliance in education. citeturn625944search9

### Research gap
Many studies still use self-reported trust as the dominant outcome, while appropriate reliance is behavioral.

### Contribution
Use both:

- subjective trust,
- objective reliance behavior.

Then test whether trust predicts actual correctness-sensitive reliance.

That makes the thesis scientifically stronger than another “Likert-scale trust” study.

---

## Gap HCI-3 — Task difficulty is an important moderator

### Evidence
A 2024 study using EEG found high mental workload was associated with overreliance and that explanations did not solve the problem in either low- or high-workload settings. citeturn115048search2

Another 2025 study found explanation effects varied by decision context and accuracy. citeturn115048search7

### Research gap
A simple but strong undergraduate experiment is to test the interaction:

**interface cue × task difficulty × AI correctness**.

### Contribution
A 2×2 or 3×2 factorial design can reveal when an interface intervention helps, hurts or has no effect.

---

# 3. Bioinformatics Research Gaps

## Gap BIO-1 — Protein-LLM benchmark performance can be inflated by sequence overlap/pretraining leakage

### Evidence
A 2024 PMLR study explicitly demonstrated that ignoring overlap with pretraining data can create unrealistic downstream performance estimates in protein language model tasks. citeturn205002search17

A 2025 review emphasizes the importance of remote-homolog detection and the limits of classical similarity below low sequence identity. citeturn522518search5

### Author-stated limitation
Performance estimates can be misleading when the test set is not independent of pretraining or related sequences.

### Research gap
**Quantify how much protein-function performance survives stricter homology-aware and taxonomy-aware splits.**

### Contribution
Compare:

- random split,
- 30%/40%/50% identity cluster split,
- family-held-out split,
- taxonomy-held-out split.

Use frozen ESM-2/ProtT5 embeddings + lightweight classifiers to keep the project feasible.

---

## Gap BIO-2 — Modern protein-function methods may not generalize equally to unseen functions

### Evidence
Recent methods explicitly target unseen-function or remote-homology settings, indicating that standard closed-set prediction remains an active limitation. citeturn522518search12turn522518search13

CAFA remains an independent, community-scale evaluation of protein function prediction rather than a solved task. citeturn802885search15turn802885search6

### Research gap
Measure the difference between in-distribution and unseen-family/function performance for several representations under the *same* data split and protocol.

### Contribution
A careful evaluation framework may be more publishable than another classifier architecture, especially if the study exposes systematic failure modes.

---

## Gap BIO-3 — Single-cell integration involves a removal-vs-conservation trade-off

### Evidence
scIB found a real trade-off between removing batch effects and preserving biological variation. citeturn134567search1turn134567search4

2024 and 2026 benchmarks continue to find that method rankings vary with task complexity, batch size, modality and biological structure. citeturn134567search0turn625944search1

### Research gap
The field is too mature for “compare 10 algorithms.” A more defensible undergraduate question is:

> Under what controlled levels of sparsity, batch strength and biological overlap do strong integration methods begin to over-correct?

### Contribution
Produce response curves rather than a single leaderboard.

---

# 4. AI/ML Research Gaps

## Gap AI-1 — RAG is sensitive to the exact query and retrieval conditions

### Evidence
A 2025 study with 1,092 experiments showed that small query variations can significantly affect retrieval and downstream RAG behavior. citeturn456398search2

A 2026 study found substantial answer variation under retrieval permutations even with the gold document included. citeturn625944search12

A 2026 ACL paper found robustness issues arising from spurious features in grounding data. citeturn625944search2

### Research gap
**Joint robustness across multiple perturbation axes remains a tractable experimental opportunity.** Instead of inventing a retriever, test whether the same RAG system is stable under:

- paraphrase,
- spelling noise,
- query expansion,
- distractor passages,
- retrieval order changes,
- irrelevant metadata.

### Contribution
A reproducible robustness profile per retriever/LLM combination.

---

## Gap AI-2 — RAG evaluation itself can be unreliable under realistic conditions

### Evidence
RAG evaluation surveys identify the difficulty of scoring retrieval and generation together. citeturn205002academia120

ARES provides an automated evaluation framework for relevance and faithfulness. citeturn456398search0

RAGTruth provides approximately 18,000 annotated RAG responses and word-level hallucination labels. citeturn456398search8

MIRAGE adds robustness-oriented evaluation dimensions. citeturn456398search1

A 2026 ACL paper states that current hallucination-detection benchmarks still lack robust long-context RAG grounding and realistic label-noise stress tests. citeturn625944search10

### Research gap
**Automatic evaluators need to be tested for stability, not only absolute correlation on clean benchmark data.**

### Contribution
Compare multiple evaluators under controlled conditions:

- normal context,
- long context with distractors,
- noisy/ambiguous labels,
- model/domain shift.

Compare automatic metrics to a small human reference annotation set.

---

## Gap AI-3 — “LLM-as-a-judge” may disagree with human labels under distribution shift

### Evidence
ARES exists partly because manual RAG evaluation is expensive, and it uses a small number of human annotations to calibrate automated evaluation. citeturn456398search0

The 2026 benchmark paper on hallucination detection calls for better stress tests, including realistic label noise. citeturn625944search10

### Research gap
Test whether an evaluator’s ranking of systems remains stable when:

- the domain changes,
- context length changes,
- the generator model changes,
- labels contain controlled noise.

### Contribution
Report:

- Spearman/Kendall correlation with human judgments,
- pairwise ranking agreement,
- calibration,
- consistency under perturbation,
- token/API cost,
- evaluation latency.

This is one of the cleanest AI/ML thesis questions in the current literature.

---

# 5. Dataset Repetition Matrix

| Area | Repeated dataset pattern | Why this matters | Better research move |
|---|---|---|---|
| IoT IDS | CICIoT2023 / TON_IoT / BoT-IoT / IoT-23 reused heavily | Models may overfit environment-specific distributions | Cross-dataset + temporal + scenario holdout |
| Protein function | CAFA/UniProt-derived labels with random splits | Homologous sequences leak across folds | Sequence-cluster/family/taxonomy holdout |
| Single-cell | scIB-style benchmark datasets | Method rankings become benchmark-specific | Stress-test conditions, not only global leaderboard |
| RAG | KILT/RAGTruth/MIRAGE and newer RAG benchmarks | Clean benchmarks can hide robustness failures | Query/retrieval/context perturbation |
| Bengali LLM | Multiple new Bengali benchmark suites | Simple “model A vs B” quickly becomes repetitive | Causal error analysis: tokenization, code-switching, cultural/domain shift |

---

# 6. Methodological Weaknesses Worth Exploiting

## 6.1 Weak split design

The strongest general-purpose thesis move is to ask whether the reported result survives a more realistic split.

Examples:

- IoT: by scenario/device/time rather than random row split.
- Protein: by sequence cluster/family/taxonomy.
- RAG: by document family/domain rather than random question split.
- HCI: counterbalance participants and randomize trial order.

## 6.2 Weak baselines

A paper is more convincing when it includes the simplest credible baseline.

Examples:

- IoT: logistic regression / tree ensemble alongside deep models.
- Protein: BLAST or sequence similarity baseline + frozen PLM embeddings.
- RAG: BM25, dense retrieval and hybrid retrieval.
- HCI: answer-only interface + explanation interface.

## 6.3 Weak evaluation metrics

Common examples:

- Accuracy on imbalanced IoT data.
- Trust-only questionnaires in HCI.
- Single F1 value for multi-label GO prediction.
- One RAG score that conflates retrieval and generation.

## 6.4 Weak reproducibility

A publishable undergraduate thesis should freeze:

- dataset versions,
- preprocessing code,
- random seeds,
- split definitions,
- model/checkpoint versions,
- evaluation scripts,
- hardware/software environment,
- statistical analysis protocol.

This can itself be a strength of the paper even when the method is not algorithmically novel.

---

# 7. Evidence Quality Notes

### High-confidence evidence
- Peer-reviewed ACM/IEEE/Nature/Elsevier/PubMed/ACL publications and official dataset repositories.
- 2026 papers are used only where their publication record is visible in the source.

### Medium-confidence evidence
- arXiv/bioRxiv preprints where no peer-reviewed version was established in the search.

### Recommendation rule
A proposed gap is stronger when **multiple independent papers observe the same problem** or when a strong benchmark/review explicitly identifies the issue. A gap supported by one preprint alone should be treated as provisional.

---

# 8. Sources (selected, not exhaustive)

## IoT

1. Adhikari et al. (2024), *Recent advances in anomaly detection in Internet of Things: Status, challenges, and perspectives*. Computer Science Review. https://doi.org/10.1016/j.cosrev.2024.100665
2. *A survey on intrusion detection system in IoT networks* (2024). https://doi.org/10.1016/j.csa.2024.100082
3. Sah et al. (2025), *Federated learning at the edge in Industrial Internet of Things: A review*. https://doi.org/10.1016/j.suscom.2025.101087
4. *Federated learning and TinyML on IoT edge devices: Challenges, advances, and future directions* (2025). https://doi.org/10.1016/j.icte.2025.06.008
5. *Cross-Dataset Temporal and Semantic Generalization of Intrusion Detection Models for the Future Internet* (2026). https://www.mdpi.com/1999-5903/18/4/194
6. *A rule-based label harmonization framework for cross-dataset IoT intrusion detection* (2026). https://doi.org/10.1016/j.iot.2026.102030

## HCI

7. Mehrotra et al. (2024), *A Systematic Review on Fostering Appropriate Trust in Human-AI Interaction*. ACM JRC. https://doi.org/10.1145/3696449
8. Raees et al. (2024), *From explainable to interactive AI*. IJHCS. https://doi.org/10.1016/j.ijhcs.2024.103301
9. Kim et al. (2025), *Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies*. CHI 2025. https://www.microsoft.com/en-us/research/publication/fostering-appropriate-reliance-on-large-language-models-the-role-of-explanations-sources-and-inconsistencies/
10. *Cognitive Forcing for Better Decision-Making: Reducing Overreliance on AI Systems Through Partial Explanations* (2025). https://doi.org/10.1145/3710946
11. Xu et al. (2025), *Confronting verbalized uncertainty*. IJHCS. https://doi.org/10.1016/j.ijhcs.2025.103455

## Bioinformatics

12. Luecken et al. (2022), *Benchmarking atlas-level data integration in single-cell genomics*. Nature Methods. https://doi.org/10.1038/s41592-021-01336-8
13. Hu et al. (2024), *Benchmarking algorithms for single-cell multi-omics prediction and integration*. Nature Methods. https://doi.org/10.1038/s41592-024-02429-w
14. Hermann et al. (2024), *Beware of Data Leakage from Protein LLM Pretraining*. PMLR 261. https://proceedings.mlr.press/v261/hermann24a.html
15. Chen et al. (2025), *Evaluating the advancements in protein language models for encoding strategies in protein function prediction*. Frontiers. https://doi.org/10.3389/fbioe.2025.1506508
16. *SCMBench: benchmarking domain-specific and foundation models for single-cell multi-omics data integration* (2026). Nature Communications. https://doi.org/10.1038/s41467-026-72570-x

## AI/ML

17. Yu et al. (2024), *Evaluation of Retrieval-Augmented Generation: A Survey*. https://arxiv.org/abs/2405.07437
18. Saad-Falcon et al. (2024), *ARES*. NAACL 2024. https://aclanthology.org/2024.naacl-long.20/
19. Niu et al. (2024), *RAGTruth*. ACL 2024. https://aclanthology.org/2024.acl-long.585/
20. Park et al. (2025), *MIRAGE*. Findings of NAACL 2025. https://aclanthology.org/2025.findings-naacl.157/
21. Perçin et al. (2025), *Investigating the Robustness of Retrieval-Augmented Generation at the Query Level*. https://aclanthology.org/2025.gem-1.38/
22. Strich et al. (2026), *T2-RAGBench*. EACL 2026. https://aclanthology.org/2026.eacl-long.8/
23. Chen et al. (2026), *Rethinking Evaluation for LLM Hallucination Detection*. ACL 2026. https://aclanthology.org/2026.acl-long.680/
24. Yang et al. (2026), *Quantifying and Improving the Robustness of Retrieval-Augmented Language Models Against Spurious Features in Grounding Data*. ACL 2026. https://aclanthology.org/2026.acl-long.1545/

## Bengali/low-resource NLP (optional extension)

25. Kabir et al. (2024), *BenLLM-Eval*. LREC-COLING 2024. https://aclanthology.org/2024.lrec-main.201/
26. Ahmed et al. (2025), *BenNumEval*. Findings of ACL 2025. https://aclanthology.org/2025.findings-acl.915/
27. Mahfuz et al. (2025), *Too Late to Train, Too Early To Use?*. COLING 2025. https://aclanthology.org/2025.coling-main.79/
