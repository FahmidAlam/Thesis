# Thesis Topic Shortlist & Selection Decision

## Scoring convention

All scores are **researcher/analyst estimates for undergraduate thesis suitability**, not measured facts from the literature.

- For positive criteria: **10 = highly favorable**.
- For technical difficulty: **10 = easier/manageable**.
- For cost: **10 = low cost**.
- Overall score = weighted judgment emphasizing gap strength, experimental clarity and feasibility.

The goal is not to identify the most glamorous topic. It is to identify the topic most likely to produce a **credible, defensible experiment** within 4–5 months.

---

# 1. Final Comparison of Strong Candidates

| Research Area | Research Direction | Gap Strength | Novelty | Literature | Dataset Availability | Evaluation Clarity | Technical Difficulty (10=easier) | Cost (10=low) | Predence Feasibility | 4–5 Month Feasibility | Publication Potential | Overall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **AI/ML** | Reliability of RAG/hallucination evaluators under long context + label noise | 10 | 9 | 10 | 10 | 10 | 8 | 9 | 9 | 9 | 9 | **9.3** |
| **HCI** | Adaptive explanations/sources/uncertainty for appropriate AI reliance | 9 | 9 | 10 | 9 | 10 | 7 | 9 | 8 | 9 | 9 | **9.0** |
| **IoT** | Resource-aware cross-dataset IoT IDS robustness | 9 | 8 | 10 | 10 | 10 | 8 | 9 | 9 | 9 | 8 | **9.0** |
| **Bio** | Homology-/leakage-aware protein function prediction with PLM embeddings | 9 | 8 | 10 | 9 | 9 | 7 | 9 | 9 | 8 | 8 | **8.7** |
| **AI/ML** | RAG robustness under query/retrieval perturbations | 8 | 8 | 10 | 10 | 10 | 8 | 9 | 9 | 9 | 8 | **8.9** |
| **IoT** | Federated intrusion detection under non-IID/resource constraints | 9 | 8 | 9 | 9 | 9 | 6 | 7 | 8 | 7 | 8 | **8.2** |
| **Bio** | Single-cell integration under controlled batch/sparsity stress | 8 | 7 | 10 | 9 | 10 | 6 | 9 | 8 | 7 | 7 | **8.1** |
| **HCI** | Accessibility/usability of AI assistants for users with disabilities | 9 | 8 | 9 | 7 | 9 | 6 | 8 | 5 | 6 | 8 | **7.4** |

### Interpretation

The highest-scoring topics are **evaluation-first** rather than algorithm-invention projects. This is intentional. The literature is already crowded with marginal architecture changes; a rigorous study showing that a system or evaluator fails under a meaningful condition is often easier to reproduce, explain and defend.

---

# 2. Detailed 10-Point Research-Value Scoring

**Scale:** 10 = strongest/favorable. For technical difficulty, 10 means easiest to execute. For cost, 10 means lowest expected cost. Scores are comparative estimates for the stated undergraduate timeline.

| Candidate | Current relevance | Future relevance | Novelty potential | Publication potential | Literature availability | Gap strength | Dataset/resource availability | Evaluation clarity | Reproducibility | Cost | Technical feasibility | Pre-defence feasibility | 4–5 month feasibility | Master's/PhD value |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| RAG evaluator reliability | 10 | 10 | 9 | 9 | 10 | 10 | 10 | 10 | 9 | 9 | 8 | 9 | 9 | 9 |
| Adaptive human reliance on AI | 10 | 10 | 9 | 9 | 10 | 9 | 9 | 10 | 8 | 9 | 7 | 8 | 9 | 9 |
| Cross-dataset IoT IDS robustness | 9 | 9 | 8 | 8 | 10 | 9 | 10 | 10 | 9 | 9 | 8 | 9 | 9 | 9 |
| Protein PLM leakage/homology evaluation | 9 | 10 | 8 | 8 | 10 | 9 | 9 | 9 | 9 | 9 | 7 | 9 | 8 | 9 |
| RAG robustness under perturbations | 10 | 10 | 8 | 8 | 10 | 8 | 10 | 10 | 9 | 9 | 8 | 9 | 9 | 9 |
| Federated IoT under non-IID constraints | 9 | 10 | 8 | 8 | 9 | 9 | 9 | 9 | 8 | 7 | 6 | 8 | 7 | 9 |
| Single-cell integration stress test | 9 | 10 | 7 | 7 | 10 | 8 | 9 | 10 | 9 | 9 | 6 | 8 | 7 | 9 |
| Accessibility of AI assistants | 10 | 10 | 8 | 8 | 9 | 9 | 7 | 9 | 7 | 8 | 6 | 5 | 6 | 9 |

### What the scores mean

The top scores do **not** mean those topics are automatically superior science. They mean the research question is unusually compatible with the project constraints. Publication potential is deliberately capped below 10 because venue acceptance depends on execution quality, novelty relative to contemporaneous work and reviewer fit.

---

# 2. Shortlist A — Best Overall

## Proposed Thesis Title

**Reliability of Automated RAG Evaluation Under Long-Context Distractors and Label Noise**

## Research Problem

RAG systems are increasingly evaluated by automated metrics and LLM-based judges because human evaluation is costly. However, current hallucination/RAG benchmarks do not fully test whether those evaluators remain reliable when contexts become long, contain distractors, or have noisy reference labels.

A 2026 ACL study explicitly identifies the lack of realistic long-context RAG hallucination benchmarks and realistic label-noise stress tests. citeturn625944search10

## Existing Research

ARES evaluates context relevance, answer faithfulness and answer relevance using automated judges plus a small amount of human annotation. citeturn456398search0

RAGTruth provides a large human-annotated RAG hallucination corpus. citeturn456398search8

MIRAGE provides component-level RAG evaluation and robustness-oriented metrics. citeturn456398search1

## Main Gap

The important question is not “which evaluator gives the highest score?” but:

> **How stable is evaluator ranking/correlation with human judgment when evaluation conditions depart from the clean benchmark setting?**

## Proposed Research Questions

### RQ1
How does increasing context length and distractor density affect agreement between automatic RAG evaluators and human judgments?

**Hypothesis:** agreement decreases as irrelevant but semantically plausible context increases.

### RQ2
How does controlled label noise affect the ranking reliability of automatic evaluators?

**Hypothesis:** LLM-based judges may be more robust than some fixed-reference metrics, but their agreement will degrade under domain-specific ambiguity.

### RQ3
Does evaluator reliability change across generator models and domains?

**Hypothesis:** evaluator ranking is not fully model-invariant.

### RQ4
Which evaluation dimension is most sensitive: retrieval relevance, faithfulness or answer relevance?

## Data / Experimental Setup

**Datasets:**
- RAGTruth
- MIRAGE
- optional subset of T2-RAGBench for text+table/longer-context experiments

**Evaluators:**
- one or more lexical/reference metrics,
- embedding/NLI-style metric,
- an LLM judge,
- ARES-style evaluator where practical.

**Human validation:** 100–300 carefully sampled items rather than thousands.

## Evaluation

- Spearman correlation
- Kendall tau
- pairwise ranking agreement
- macro-F1 where human labels are categorical
- calibration / reliability diagram
- consistency under perturbation
- evaluation latency
- cost per 1,000 items

## Expected Contribution

A reproducible stress-testing framework and evidence about which automatic RAG evaluation methods remain trustworthy under realistic deviations from clean benchmarks.

This is publishable even if the results show **little difference** between evaluators, because the contribution is the controlled evidence and protocol.

## Risks

- Some judge APIs may be expensive.
- Human annotation quality may be noisy.
- “Long context” can become computationally expensive.

## Fallback Plan

Use only 2–3 evaluators, one public benchmark and 100 human-reviewed cases. Create long-context variants by adding controlled distractor passages rather than constructing an entirely new benchmark.

## Difficulty

**Moderate.** Strong fit for a CSE team comfortable with Python, APIs and experiment automation.

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: effect of long-context distractors | Agreement falls as distractor density rises | RAGTruth/MIRAGE subset | Build controlled context-length variants; run fixed evaluators | Kendall/Spearman, F1 | Robustness curve for evaluators | Medium |
| RQ2: effect of label noise | Ranking reliability decreases nonlinearly with noisy labels | Human-validated subset | Inject controlled label flips/ambiguity | Correlation, pairwise agreement | Sensitivity profile | Medium |
| RQ3: model/domain shift | Judge agreement is not fully model-invariant | Same items generated by 2–3 generators/domains | Re-evaluate without changing evaluator | Rank correlation, calibration | Evidence of evaluator portability limits | Medium |
| RQ4: dimension sensitivity | Faithfulness is more fragile than relevance/quality under distractors | Same benchmark | Separate component-level scoring | Per-dimension robustness delta | Identifies which evaluation layer fails first | Medium |

---

# 3. Shortlist B — Best HCI Topic

## Proposed Thesis Title

**Calibrating Human Reliance on AI Decision Support Through Adaptive Explanations, Sources and Uncertainty Cues**

## Research Problem

Users can over-trust incorrect AI advice, but explanation interfaces do not consistently solve the problem. Recent work shows that explanations can increase reliance on incorrect outputs and that sources/inconsistencies may be more useful than explanations alone. citeturn115048search6

## Existing Research

Appropriate reliance has been explicitly conceptualized and experimentally measured, and recent CHI work continues to study sources, inconsistencies, mental workload and explanation design. citeturn115048search0turn115048search2turn115048search13

## Main Gap

Most interfaces are static: they always show the same explanation or confidence presentation.

The research gap is whether **adaptive presentation based on task difficulty or model reliability** can outperform static explanation-only interfaces.

## RQs

1. Does adding source evidence reduce overreliance on incorrect AI recommendations?
2. Does uncertainty presentation improve appropriate reliance relative to explanation-only interfaces?
3. Does task difficulty moderate the effect of these interventions?
4. Do trust and actual reliance move together or diverge?

## Participants

Target 60–120 adults, subject to institutional requirements and an a-priori power analysis.

## Task

Use an objective decision task such as anomaly diagnosis, image classification, or structured reasoning where the correct answer is known.

## Conditions

1. AI recommendation only
2. recommendation + explanation
3. recommendation + explanation + source
4. recommendation + explanation + source + uncertainty/inconsistency cue

## Primary Outcomes

**Behavioral:**
- final decision accuracy,
- appropriate reliance,
- overreliance,
- underreliance.

**Secondary:**
- trust,
- confidence,
- perceived usefulness,
- NASA-TLX,
- completion time.

## Expected Contribution

Evidence for a concrete UI intervention that targets **calibration**, not just trust.

### RQ matrix

| RQ | Hypothesis | Data/Participants | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: source evidence | Sources reduce reliance on incorrect AI advice | 60–120 participants; objective decision task | Compare recommendation-only vs explanation+source | Appropriate reliance, over/underreliance | Evidence for source-grounded calibration | Medium |
| RQ2: uncertainty | Uncertainty cues improve correctness-sensitive reliance | Same | Compare explanation-only vs explanation+uncertainty | Appropriate reliance, trust-accuracy gap | Tests uncertainty as calibration aid | Medium |
| RQ3: task difficulty | Interventions work differently on easy vs hard tasks | Same, stratified difficulty | Factorial analysis of cue × difficulty × AI correctness | Interaction effects, accuracy | Identifies when cue design helps/hurts | Medium |
| RQ4: trust vs behavior | Self-reported trust only partly predicts reliance | Same | Regression/correlation between trust and behavioral reliance | Correlation, predictive effect | Separates trust from actual use of AI | Medium |

## Risks

Recruitment and ethics are the major risks.

## Fallback Plan

Use a within-subject online study with synthetic/objective tasks, reducing recruitment complexity while keeping the research question intact.

---

# 4. Shortlist C — Best IoT Topic

## Proposed Thesis Title

**Cross-Dataset Robustness and Resource Efficiency of Lightweight Intrusion Detection Models for Heterogeneous IoT Networks**

## Research Problem

IoT IDS results are often very high within a single benchmark but degrade under cross-dataset or temporal shifts. 2026 studies make this problem explicit. citeturn625944search7turn625944search4

## Main Gap

Cross-dataset generalization is increasingly studied; a stronger undergraduate contribution is to connect it to **resource constraints and probability calibration**.

## RQs

1. How much does macro-F1 degrade across IoT datasets under a fixed cross-dataset protocol?
2. Which lightweight model family degrades least?
3. Which feature groups are most stable across domains?
4. Can a small amount of training data from the target domain recover performance without full retraining?

## Datasets

- CICIoT2023
- TON_IoT
- IoT-23
- optional BoT-IoT subset

## Models

- Logistic Regression
- Random Forest
- XGBoost/LightGBM if available
- small MLP
- optional 1D-CNN

Do not use 10–20 architectures.

## Evaluation

- Macro-F1
- per-class recall
- FPR/FNR
- PR-AUC
- ECE
- latency
- peak RAM

## Expected Contribution

A reproducible resource-vs-generalization benchmark showing which “small” IDS approaches remain useful when the environment changes.

## Risks

Data harmonization can become the entire project.

## Fallback Plan

Use two datasets and binary benign/malicious classification first. Keep the multiclass experiment secondary.

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: cross-dataset degradation | Macro-F1 falls substantially under unseen-dataset testing | CICIoT2023 + TON_IoT + IoT-23 | Train source/test target | Macro-F1, PR-AUC | Quantifies transfer gap | Medium |
| RQ2: model robustness | Tree-based/lightweight models degrade less than deeper models | Same | Fixed model set | Relative F1 loss, FNR | Practical model-selection evidence | Medium |
| RQ3: stable features | Temporal/flow features transfer better than domain-specific indicators | Same | Feature-group ablation | Cross-domain F1 | Interpretable robustness finding | Medium |
| RQ4: small target adaptation | Small target sample restores part of the lost performance | Same | Few-shot fine-tuning/reweighting | F1 recovery vs target samples | Practical adaptation result | Medium–high |

---

# 5. Shortlist D — Best Bioinformatics Topic

## Proposed Thesis Title

**How Reliable Are Protein Language Model Function Predictions Under Homology-Aware Evaluation?**

## Research Problem

Protein language models can produce strong representations, but random splits may place closely related sequences in both training and test sets. A 2024 study showed that pretraining-aware data leakage can inflate performance estimates. citeturn205002search17

## Main Gap

Quantify the performance difference across increasingly strict biological splits, using the same embeddings and classifier.

## RQs

1. How much does performance fall from random to sequence-clustered splits?
2. What happens when entire protein families are held out?
3. Does performance remain strong under taxonomy-aware holdout?
4. Which PLM representation remains most robust across low sequence identity?

## Data

CAFA/UniProt/GO-derived datasets.

## Setup

Frozen embeddings from ESM-2 or ProtT5 + lightweight classifiers.

No foundation-model training is required.

## Metrics

- Precision
- Recall
- F-max
- weighted ontology-aware metrics where appropriate
- performance by sequence-identity bucket
- calibration

## Contribution

A rigorous evaluation protocol that distinguishes memorization/near-homology from genuine functional generalization.

## Risks

Biology terminology and ontology handling require focused learning.

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: split sensitivity | Random splits materially overestimate performance | CAFA/UniProt GO data | Compare random vs clustered split | Fmax, precision/recall | Direct leakage estimate | Medium |
| RQ2: family holdout | Family-held-out performance is substantially lower | Same, family labels | Group split by family | Fmax by holdout | Generalization estimate | Medium |
| RQ3: taxonomy holdout | Cross-taxonomy performance reveals additional degradation | Same | Taxonomy-aware split | Fmax by taxon | Biological transfer evidence | Medium–high |
| RQ4: representation robustness | Some PLM representations degrade less under low similarity | Same | Frozen embeddings + small classifiers | Fmax, calibration | Representation comparison under strict splits | Medium |

## Fallback Plan

Choose one GO branch (e.g., Molecular Function) and one PLM embedding model first.

---

# 6. Shortlist E — RAG Robustness Topic

## Proposed Thesis Title

**Stress-Testing Retrieval-Augmented Generation Under Query, Retrieval and Context Perturbations**

## Research Problem

RAG can be brittle to small changes in user queries, retrieval order and grounding context. citeturn456398search2turn625944search12

## RQs

1. Which query perturbations produce the largest retrieval degradation?
2. How sensitive is answer faithfulness to retrieval permutation?
3. Are hybrid sparse+dense retrievers more stable than a single retrieval strategy?
4. Does increased context size improve or reduce robustness when distractors are added?

## Data

- MIRAGE
- T2-RAGBench
- RAGTruth

## Metrics

- Recall@k
- nDCG/MRR
- answer correctness
- faithfulness
- hallucination rate
- robustness delta between clean and perturbed inputs

## Contribution

A robustness profile rather than a leaderboard.

## Risk

Because this area is very active, the experiment must clearly differ from existing perturbation studies. The best way is to combine conditions under one controlled protocol and include a fixed compute/cost budget.

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: query perturbations | Minor query edits reduce retrieval quality | MIRAGE/T2-RAGBench | Controlled paraphrase/noise set | Recall@k, MRR | Robustness profile | Medium |
| RQ2: retrieval permutation | Ordering changes answer faithfulness | Same | Permute top-k results | Faithfulness delta, answer consistency | Retrieval-order finding | Medium |
| RQ3: hybrid retrieval | Hybrid retrieval is more stable than single-mode retrieval | Same | BM25 vs dense vs hybrid | Recall@k + robustness delta | Retriever design evidence | Medium |
| RQ4: distractor context | More plausible distractors amplify failure | Same | Controlled distractor injection | Hallucination/faithfulness | Context-sensitivity evidence | Medium |

---

# 7. Shortlist F — Federated IoT Topic

## Proposed Thesis Title

**Federated Intrusion Detection Under Non-IID and Resource-Constrained IoT Clients: An Experimental Study**

## RQs

1. How quickly does performance degrade as client data become more non-IID?
2. Does personalization recover the lost performance?
3. What is the communication cost of each strategy?
4. How sensitive are methods to client dropout?

## Setup

Simulated clients created from public IoT data. 5–10 clients are enough.

## Metrics

- macro-F1
- convergence rounds
- bytes transmitted
- client runtime
- robustness to dropout

## Risk

FL can expand rapidly into privacy attacks, secure aggregation and personalized models. Keep only one of these as a secondary extension.

---

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: non-IID severity | Performance degrades nonlinearly as client heterogeneity rises | IoT public data split into 5–10 clients | Controlled Dirichlet/label-skew partitions | Macro-F1, convergence rounds | Quantifies non-IID sensitivity | Medium |
| RQ2: personalization | Lightweight personalization recovers some local loss | Same | Compare FedAvg with one personalization baseline | Client/global F1 | Practical mitigation evidence | Medium–high |
| RQ3: communication cost | Accuracy gains have diminishing communication returns | Same | Vary local epochs/update frequency | Bytes, rounds, F1 | Accuracy–communication trade-off | Medium |
| RQ4: client dropout | Moderate dropout increases convergence time more than final F1 | Same | Random client dropout per round | Final F1, convergence, variance | Reliability under unreliable clients | Medium |

# 8. Shortlist G — Single-Cell Topic

## Proposed Thesis Title

**When Does Single-Cell Data Integration Over-Correct? A Stress Test Across Batch Strength, Sparsity and Biological Structure**

## RQs

1. How does performance change as batch strength increases?
2. At what point does biological conservation collapse?
3. Do simpler methods become preferable under small-data conditions?
4. How do runtime and memory trade off against integration quality?

## Data

A small subset of scIB benchmark datasets, not the entire multi-million-cell collection.

## Evaluation

Use scIB metrics:

- batch ASW,
- iLISI,
- kBET,
- ARI,
- NMI,
- cell-type ASW,
- graph connectivity,
- runtime/memory.

## Risk

SCMBench (2026) already covers many methods and efficiency dimensions. citeturn625944search1 A proposal must therefore identify a narrower stress condition or a new controlled experimental factor.

---

### RQ matrix

| RQ | Hypothesis | Data | Method | Metrics | Contribution | Difficulty |
|---|---|---|---|---|---|---|
| RQ1: batch strength | Stronger batch effects expose correction limits | 3–5 scIB datasets | Simulate/stratify batch severity | Batch ASW, iLISI, kBET | Stress curve for correction quality | Medium |
| RQ2: biological conservation | Beyond a correction threshold, biological structure is over-corrected | Same | Compare methods across controlled perturbations | ARI, NMI, cell-type ASW | Detects over-correction boundary | Medium–high |
| RQ3: small data | Simpler methods can outperform heavier models on small subsets | Controlled subsets | Downsample cells and compare method families | Biology/batch metrics | Practical method-selection rule | Medium |
| RQ4: efficiency | Integration quality has a measurable time/memory trade-off | Same | Record runtime and peak memory at fixed hardware | Runtime, RAM, quality metrics | Reproducible efficiency-quality frontier | Medium |

# 9. Topics That Are Interesting but Not Recommended as First Choice

## 9.1 Generic Bengali LLM benchmark

Bengali LLM evaluation is meaningful and has produced several recent datasets and benchmarks, but “compare 10 LLMs on Bengali” is already becoming repetitive. citeturn924209search2turn924209search4turn924209search9turn924209academia51

### Better version
Study a specific mechanism such as tokenization efficiency, code-switching, domain shift or culturally grounded reasoning under controlled perturbations.

## 9.2 New protein architecture

Large architectural novelty is unnecessarily risky unless the team already has strong computational-biology supervision and GPU access.

## 9.3 New IoT deep-learning hybrid

Very high repetition risk. The paper becomes difficult to distinguish from dozens of architecture-combination papers.

---

# 10. Two-Month Predence / Proposal Plan

This schedule applies to the top four topics.

| Week | Deliverable |
|---|---|
| **1** | Define problem; collect 20–30 core papers; make literature matrix |
| **2** | Narrow gap; identify 2–4 research questions; freeze candidate datasets |
| **3** | Reproduce one baseline; document exact split/evaluation protocol |
| **4** | Run a small pilot; verify that the proposed gap is observable |
| **5** | Complete methodology, variables, hypotheses and threat-to-validity section |
| **6** | Draft proposal/predence; finalize experiment budget and timeline |
| **7** | Pilot figures/tables; prepare expected-results scenarios |
| **8** | Proposal/predence presentation and revision |

### Critical advice
Do **not** wait until after the predence to discover that the dataset is too large, labels are incompatible or the effect is impossible to observe. The pilot must happen before the proposal is frozen.

---

# 11. Four-to-Five-Month Thesis Execution Plan

## Month 1 — Literature + baseline + protocol

- Freeze literature matrix.
- Freeze datasets and versions.
- Reproduce one baseline.
- Finalize split strategy.
- Implement experiment runner.

## Month 2 — Core experimentation

- Run all baseline conditions.
- Validate statistical pipeline.
- Record failures.
- Begin ablation/stress conditions.

## Month 3 — Main results

- Complete full experiment grid.
- Repeat key runs with controlled seeds.
- Run significance/effect-size analysis.
- Produce main tables and figures.

## Month 4 — Robustness + thesis writing

- Cross-condition validation.
- Error/failure analysis.
- Reproduce key findings.
- Write Results and Discussion.

## Month 5 — Refinement + paper + defence

- Final experiment audit.
- Thesis editing.
- Optional workshop/conference paper version.
- Slides and demo.

---

# 12. Research Contribution Ladder

A useful undergraduate thesis does **not** need a completely new algorithm.

| Level | Contribution | Value |
|---|---|---|
| 1 | Reproduction of published result | Low–moderate |
| 2 | Reproduction + stronger evaluation/split | **Good** |
| 3 | New stress condition / controlled experiment | **Very good** |
| 4 | New benchmark/protocol + mitigation | **Strong publication potential** |
| 5 | New algorithm with theory and broad validation | Very strong but usually too risky |

The recommended topics target levels **2–4**.

---

# 13. Best 3 Topics

## 1. RAG evaluator reliability under long-context + label noise

**Why #1:** best combination of current relevance, clean research gap, public data, software-only execution, measurable metrics, reproducibility and publication potential. The gap is explicitly identified in 2026 literature, which reduces the risk of inventing a fake problem. citeturn625944search10

## 2. Adaptive human reliance on AI using source/uncertainty cues

**Why #2:** unusually rich contradictory literature; a positive or null result is scientifically useful; HCI publication venues value rigorous user studies. The main cost is recruitment/ethics. citeturn115048search6turn115048search0

## 3. Cross-dataset resource-aware IoT IDS robustness

**Why #3:** strong engineering relevance and excellent public datasets, with concrete deployment-oriented metrics. The main challenge is differentiating the study from the rapidly growing 2025–2026 cross-dataset literature. citeturn625944search7turn625944search4

---

# 14. Best Overall Topic — Final Recommendation

## **Reliability of Automated RAG Evaluation Under Long-Context Distractors and Label Noise**

### Why this wins

**1. The problem is real.**
Recent work explicitly identifies deficiencies in current hallucination/RAG evaluation benchmarks. citeturn625944search10

**2. The problem is experimentally testable.**
You can vary context length, distractor density and label noise in controlled steps.

**3. It does not require training a giant model.**
The contribution is evaluation methodology and evidence.

**4. Public resources exist.**
RAGTruth, MIRAGE and newer RAG benchmarks provide public data/code resources. citeturn456398search8turn456398search1turn625944search3

**5. The metrics are measurable.**
Correlation, ranking agreement, accuracy against human labels, robustness deltas, calibration and evaluation cost can all be quantified.

**6. Negative results remain useful.**
If evaluator A is actually more stable than evaluator B, that is a result. If all evaluators collapse under long-context distractors, that is an even stronger result.

**7. It is future-proof.**
The research question is tied to evaluation reliability, which remains relevant even as specific LLM families change.

### Trade-offs

- It is less visually exciting than building an agent or product demo.
- The hardest part is experimental rigor, not coding.
- Human annotation still needs careful design.
- A top-tier venue would require a sharper methodological novelty than a basic benchmark comparison.

---

# 15. What I Would Avoid

### Avoid #1: “Novel hybrid CNN/LSTM/Transformer for IoT IDS”
High repetition, weak novelty and easy benchmark overfitting.

### Avoid #2: “Build a university RAG chatbot”
Good engineering, weak research unless the scientific question is central.

### Avoid #3: “Fine-tune a large LLM for a new task”
Unnecessary compute and ablation burden.

### Avoid #4: “New single-cell foundation model”
Too large for the timeline.

### Avoid #5: “HCI trust questionnaire with 15–20 students”
Too weak unless embedded in a well-designed behavioral experiment.

### Avoid #6: “Medical AI with clinicians”
Potentially excellent research, but recruitment, ethics and domain validation can easily exceed the schedule.

---

# 16. Final Decision Tree

### Choose AI/ML if…
You want the strongest software-only, evaluation-heavy route.

### Choose HCI if…
You can reliably recruit participants and want a human-subject empirical thesis.

### Choose IoT if…
You want a systems/security thesis and can differentiate your evaluation from existing IDS benchmarks.

### Choose Bioinformatics if…
You are willing to learn enough biology to formulate a precise computational question and want strong scientific-domain credibility.

---

# 17. One-Sentence Thesis Selection Rule

> **Choose the topic for which a pilot experiment can falsify your central hypothesis before the proposal defence.**

That single rule protects the 4–5 month timeline better than choosing by trendiness, algorithm popularity or perceived prestige.
