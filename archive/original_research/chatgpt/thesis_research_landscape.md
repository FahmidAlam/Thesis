# Undergraduate CSE Thesis Research Landscape (2021–2026)

**Research horizon:** 2021–2026, with older foundational work where useful  
**Target:** a small undergraduate CSE research team with ~2 months to proposal/pre-defence and ~4–5 months to thesis completion  
**Selection principle:** prefer a falsifiable research question and strong evaluation design over a merely fashionable application or a marginal benchmark score improvement.

---

## Executive Summary

The four domains are all active, but they do not offer the same undergraduate risk profile.

| Domain | Current research activity | Typical repetition | Stronger remaining gaps | Undergraduate fit |
|---|---|---|---|---|
| **IoT** | Edge AI/TinyML, IoT/IIoT security, federated learning, anomaly detection | Single-dataset IDS; CNN/LSTM/ensemble comparisons; very high accuracy claims | Cross-dataset/temporal robustness, resource-performance trade-offs, label harmonization, realistic deployment | **Good**, especially with public traffic data; hardware improves realism but is not mandatory |
| **HCI** | Human–AI interaction, trust/reliance, explainability, user agency, accessibility, multimodal systems | Chatbot satisfaction studies; generic Likert questionnaires; explanation-only interventions | Behavioral trust calibration, uncertainty/source presentation, user agency, task difficulty, accessibility | **Good–very good**, but participant recruitment/ethics are the main bottlenecks |
| **Bioinformatics & Computational Biology** | Single-cell multi-omics, protein language models, function prediction, foundation models | Classify one dataset with one embedding/model; naïve protein splits; isolated integration benchmarks | Leakage-aware evaluation, homology/generalization, batch-effect trade-offs, computational efficiency | **Good**, if the team is willing to learn basic biology and use existing pipelines |
| **AI/ML** | RAG, LLM evaluation, robustness, safety, agent reliability, efficient adaptation | Generic RAG app demos; prompt-only studies; single benchmark and one metric | Robustness under perturbation, evaluator reliability, long-context grounding, label noise, distribution shift | **Very good**, provided the project is framed as a research experiment rather than a product demo |

### Main cross-domain finding

A repeated pattern in 2024–2026 literature is that **closed-world / in-dataset performance is much easier to achieve than reliable behavior under changed conditions**. Recent IoT work reports sharp cross-dataset degradation; RAG research increasingly measures query, retrieval, permutation, OCR and spurious-feature robustness; protein-LLM work has explicitly raised pretraining/data-leakage concerns; and HCI research finds that explanations can increase both appropriate and inappropriate reliance. These are unusually good conditions for an undergraduate thesis because the research contribution can be an experimentally demonstrated limitation and a principled mitigation rather than a new foundation model.

---

# 1. Internet of Things (IoT)

## 1.1 What researchers are currently investigating

The most active IoT research directions relevant to CSE include:

1. **IoT/IIoT cybersecurity and intrusion/anomaly detection** — ML/DL models for detecting attacks, malware, botnets and anomalous traffic.
2. **Edge AI and TinyML** — moving inference/training closer to devices under memory, compute, latency and energy constraints.
3. **Federated learning at the edge** — decentralized learning for privacy and reduced data movement.
4. **Cross-device/device heterogeneity** — handling different protocols, sensors, operating conditions and client distributions.
5. **Robustness and data drift** — maintaining performance when environments, traffic patterns or attacks change.
6. **6G/semantic communications and intelligent sensing** — important research frontier, but generally too large for a 4–5 month undergraduate thesis.

Recent reviews explicitly identify privacy, communication overhead, resource allocation, latency and heterogeneity as persistent FL-IoT issues. citeturn205002search0turn205002search1turn205002search8

## 1.2 What is oversaturated

The weakest undergraduate IoT thesis pattern is:

> One public IDS dataset → preprocessing → CNN/LSTM/Random Forest/XGBoost comparison → accuracy/F1 table → claim of a “novel” hybrid model.

The literature contains many such studies, while recent reviews continue to flag dataset imbalance, realism and generalization as problems. citeturn205002search9turn205002search14

This does not mean ML-based IoT security is a bad area. It means the **research question should be about reliability, transferability, resource efficiency or experimental validity**, not “can model X get 99.9% accuracy on dataset Y?”.

## 1.3 Promising undergraduate directions

### A. Resource-aware cross-dataset IoT intrusion detection

**Why it is strong:** recent 2026 evidence shows serious performance degradation under temporal and cross-domain shifts. Separate 2026 work also demonstrates that dataset-label harmonization itself can dominate cross-dataset conclusions. citeturn625944search7turn625944search4

**Good thesis question:** how much robustness is lost when lightweight IDS models move across IoT environments, and which feature sets/models preserve performance best under a fixed resource budget?

**Likely contribution:** a reproducible protocol comparing a small set of lightweight models on multiple datasets using macro-F1, false-positive rate, calibration, inference latency and memory, rather than only accuracy.

### B. Federated learning under realistic non-IID and resource constraints

FL on constrained IoT devices remains an active area; reviews highlight compute, communication, heterogeneity and privacy as unresolved practical barriers. citeturn205002search3turn205002search13

**Good thesis question:** what is the accuracy/communication/latency trade-off between FedAvg and a small set of personalization or client-selection strategies when client distributions are deliberately made non-IID?

This can be done entirely in simulation using public datasets and a laptop, then optionally validated on Raspberry Pi-class hardware. It is more manageable than building a real multi-device FL network.

### C. TinyML anomaly detection with resource/performance trade-off

The literature mapping of TinyML anomaly detection shows heavy use of classification models and Raspberry-family hardware, suggesting substantial methodological concentration. citeturn205002search5

A useful gap is not “another TinyML classifier” but a controlled study of how quantization/model compression affects **F1, false negatives, latency, RAM and energy proxy** under realistic sensor conditions.

## 1.4 Dataset landscape

| Dataset | What it contains | Public? | Useful for | Major caution |
|---|---|---|---|---|
| **CICIoT2023** | Traffic from 105 IoT devices; 33 attacks in 7 broad categories | Yes | Modern IoT IDS, transfer tests | Highly imbalanced and dominated by some attack families |
| **TON_IoT** | Heterogeneous telemetry, OS and network traffic from IoT/IIoT testbeds | Yes | Multimodal IDS, heterogeneous data | Different modalities make clean cross-dataset comparisons harder |
| **IoT-23** | 20 malicious and 3 benign IoT scenarios; real device captures | Yes | Malware/traffic generalization | Large download and older capture period |
| **BoT-IoT** | Large botnet/normal traffic corpus from IoT cyber range | Yes | Botnet/attack classification | Very large and severely skewed; naïve accuracy is misleading |

CICIoT2023 was built with 105 real IoT devices and 33 attacks. citeturn470925search4turn470925search0 TON_IoT contains heterogeneous IoT/IIoT telemetry, operating-system and network data. citeturn993504search5 IoT-23 has 20 malicious and 3 benign scenarios and is publicly downloadable. citeturn189698search0 BoT-IoT contains tens of millions of records and multiple attack families, but the full dataset is very large. citeturn993504search0

## 1.5 Evaluation quality

The key methodological failure mode is **in-dataset validation mistaken for deployment validity**. Recent 2026 studies explicitly test temporal and cross-domain transfer and find meaningful degradation. citeturn625944search7 Another 2026 study reports near-perfect in-dataset F1 but severe cross-dataset degradation, emphasizing consistent labels and standardized features as an independent research problem. citeturn625944search4

### Recommended metrics

- Macro-F1 and per-class recall
- False-positive rate / false-negative rate
- Balanced accuracy for skewed data
- PR-AUC where positive classes are rare
- Calibration error (ECE) if probabilities are used
- Inference latency and memory footprint
- Communication cost for FL studies
- Optional energy measurement on Raspberry Pi/MCU hardware

### IoT recommendation

**Best thesis angle:** treat the dataset/model pipeline as a *generalization problem*, not a classifier-construction problem.

---

# 2. Human–Computer Interaction (HCI)

## 2.1 What researchers are currently investigating

Current HCI research is heavily shaped by the rise of generative AI. Important directions include:

1. Appropriate trust and reliance on AI advice.
2. Human–AI collaboration and user agency.
3. Explanations, uncertainty communication and transparency.
4. AI-assisted decision making in high-stakes or complex tasks.
5. Human-centered evaluation of XAI systems.
6. Accessibility and inclusive AI interaction.
7. Multimodal and conversational interaction.
8. AI systems that users can contest, correct or steer.

A 2024 systematic review of appropriate trust found a fragmented terminology and many differing ways of defining/measuring appropriate trust. citeturn611925search0 A 2024 review of interactive AI highlighted insufficient user agency beyond one-way explanations and emphasized co-adaptation between users and AI. citeturn611925search1turn611925search13

## 2.2 What is oversaturated

Weak HCI undergraduate topics tend to be:

- “Design a chatbot and measure satisfaction.”
- “Compare dark mode and light mode.”
- “Ask 15 students to rate an AI app.”
- “Use SUS once and report the mean.”
- “Add SHAP explanations and ask whether users like them.”

These can be useful design projects but are weak research unless tied to a falsifiable behavioral mechanism.

## 2.3 Promising undergraduate direction: calibrated reliance on AI

This is one of the strongest HCI research opportunities because the literature is **active, contradictory and measurable**.

Evidence is intentionally mixed:

- A 2023 IUI experiment with 200 participants introduced a quantifiable appropriateness-of-reliance concept and found explanations affected reliance. citeturn115048search0
- A 2024 experiment found explanations plus confidence scores could reduce overreliance but also risk underreliance. citeturn115048search16
- A 2025 CHI study with 308 participants found explanations increased reliance on correct **and incorrect** LLM responses, while sources or explanation inconsistencies reduced reliance on incorrect responses. citeturn115048search6
- A 2025 study found explanation effects can depend on task difficulty and accuracy. citeturn115048search7
- A 2026 CHI extended abstract reports that trust and reliance can diverge, especially in educational contexts. citeturn625944search9

That disagreement is not a weakness of the field; it is a research opportunity.

### Strong thesis framing

> Do adaptive uncertainty/source cues improve users’ ability to accept correct AI recommendations and reject incorrect ones better than explanation-only interfaces?

This is much stronger than “does explainable AI increase trust?”.

## 2.4 Experimental design

A practical undergraduate design:

**Independent variables**
- AI accuracy condition: high vs moderate vs intentionally wrong items
- Interface condition: answer-only vs explanation vs explanation+source/uncertainty cue
- Optional task difficulty: easy vs hard

**Dependent variables**
- Final decision accuracy
- Appropriate reliance rate
- Overreliance on incorrect AI suggestions
- Underreliance on correct AI suggestions
- Task completion time
- NASA-TLX / workload
- Trust, perceived usefulness, confidence and satisfaction as secondary measures

### Recommended analysis

Use a mixed-effects or repeated-measures analysis where appropriate rather than only independent t-tests. Report effect sizes and confidence intervals. Pre-register the hypotheses and the primary outcome if feasible.

## 2.5 Accessibility as a secondary HCI direction

Accessibility of AI assistants is important and underexplored relative to the speed of AI deployment, but it has a higher execution risk because recruiting users with specific accessibility needs is difficult. Treat it as a strong research direction only when participant access and institutional ethics support are already realistic.

---

# 3. Bioinformatics & Computational Biology

## 3.1 Current research landscape

The strongest CSE-friendly bioinformatics directions are:

1. Single-cell RNA-seq and multi-omics integration.
2. Protein language models (PLMs) for sequence/function prediction.
3. Protein function and remote-homology prediction.
4. Biological foundation models.
5. Computational phenotyping and disease-related transcriptomics.
6. Efficient or explainable biological representation learning.

## 3.2 Oversaturated directions

Avoid:

- “Train a CNN on a protein dataset.”
- “Use ESM-2 embeddings + XGBoost and report accuracy.”
- “Compare three cell-type classifiers on one public scRNA dataset.”
- “Run a large foundation model without a clear scientific question.”

The field now has extensive benchmark infrastructure. The 2022 scIB work benchmarked 16 integration methods across 85 batches and 14 metrics; the 2024 Nature Methods benchmark compared 14 prediction and 18 integration algorithms using 47 single-cell multi-omics datasets; and SCMBench in 2026 benchmarked 23 methods and also measured computational efficiency. citeturn134567search1turn134567search0turn625944search1

A thesis that merely repeats those comparisons adds little.

## 3.3 Promising direction A: leakage-aware protein function prediction

This is stronger than generic protein classification because **evaluation validity itself is a biological research issue**.

A 2024 PMLR paper demonstrated that naïve downstream splits can overestimate generalization when protein language model pretraining data overlaps with the downstream task. They showed that pretraining-aware splits can materially change evaluation in protein property prediction. citeturn205002search17

Recent reviews and methods continue to emphasize the importance of remote homology and sequence similarity. citeturn522518search5

### Strong thesis framing

> How much does protein-function prediction performance change when evaluation is controlled for sequence similarity, taxonomy and potential pretraining leakage?

This is experimentally clean and can use existing pretrained embeddings rather than expensive model training.

## 3.4 Promising direction B: single-cell integration under stress conditions

Batch-effect removal is a mature benchmark problem, but the literature repeatedly identifies a fundamental trade-off: removing technical variation can also remove meaningful biology. The scIB benchmark explicitly observed this trade-off and showed that performance depends on task complexity. citeturn134567search1turn134567search4

A viable undergraduate contribution is therefore not “new batch correction algorithm,” but:

> controlled stress testing of a small set of strong integration methods under increasing batch size, sparsity and biological overlap, while tracking both batch removal and biological conservation plus runtime/memory.

The caveat is saturation: SCMBench (2026) already covers many methods and metrics. citeturn625944search1 This is a good thesis if the question is narrower and scientifically motivated, but it is not my first choice for publication.

## 3.5 Dataset landscape

| Dataset/source | Use | Accessibility | Thesis value |
|---|---|---|---|
| scIB benchmark datasets | Integration/batch-effect experiments | Public/reproducible code | Excellent for controlled replication/extension |
| CAFA / CAFA-derived data | Protein function prediction | Public challenge resources | Excellent |
| UniProt + Gene Ontology | Protein sequence/function labels | Public | Excellent, but requires careful versioning |
| CellxGene ecosystem | Large single-cell collections | Public | Excellent, but can become computationally huge |
| RAG-ESM / PLM-related released resources | Protein representations/retrieval | Public code/data varies | Useful for advanced extension |

CAFA provides independent community evaluation of protein function prediction; the CAFA4 report covers 46,205 proteins and multiple methods. citeturn802885search15 CAFA6 resources include sequence, GO ontology and taxonomy files, with labels sourced from UniProtKB. citeturn802885search6

## 3.6 Evaluation priorities

For protein function research:

- Precision/recall and F-max
- GO-term-weighted metrics where appropriate
- Performance across sequence-identity bins
- Performance across taxonomic holdouts
- Calibration if probabilistic outputs are produced
- Cross-dataset or longitudinal validation

For single-cell integration:

- Batch-removal metrics (kBET, iLISI, batch ASW)
- Biological conservation (ARI, NMI, cell-type ASW, cLISI)
- Trajectory/cell-cycle conservation when relevant
- Runtime and memory

The scIB software already exposes many of these metrics. citeturn802885search0

---

# 4. Artificial Intelligence / Machine Learning

## 4.1 Current research landscape

The most research-rich AI/ML subfields for a 4–5 month thesis are:

1. RAG evaluation and robustness.
2. LLM factuality/hallucination evaluation.
3. LLM-as-a-judge reliability.
4. Efficient adaptation/PEFT of small models.
5. Agent reliability and tool-use evaluation.
6. Multilingual/low-resource NLP.
7. Robustness under distribution shift.

## 4.2 What is oversaturated

The weakest AI thesis pattern is:

> “Build a RAG chatbot for university PDFs and compare chunk sizes.”

A demo can be useful, but without a controlled research question it is mostly an engineering project.

Prompt engineering-only studies are similarly saturated unless the prompts expose a novel mechanism, interaction effect or reliability failure.

## 4.3 Promising direction A: RAG robustness

RAG evaluation is now a distinct research problem. The 2024 RAG evaluation survey highlights the difficulty of jointly evaluating retrieval and generation; ARES measures context relevance, answer faithfulness and answer relevance; RAGTruth provides nearly 18,000 annotated RAG responses; and MIRAGE adds explicit robustness-oriented metrics. citeturn205002academia120turn456398search0turn456398search8turn456398search1

The field is moving from generic accuracy toward stress testing:

- query perturbations (2025),
- retrieval permutation sensitivity (2026),
- spurious features in grounding data (2026),
- OCR/document structure robustness (2026),
- text+table RAG (2026). citeturn456398search2turn625944search12turn625944search2turn625944search0turn625944search3

This strongly suggests that a thesis should study **where RAG breaks**, not merely whether it answers questions correctly on a clean benchmark.

## 4.4 Promising direction B: reliability of RAG/hallucination evaluators

This is especially attractive because current literature identifies weaknesses in the evaluation layer itself.

A 2026 ACL paper explicitly argues that existing hallucination-detection benchmarks lack two important properties: realistic long-context RAG grounding and realistic label noise for stress-testing detectors. citeturn625944search10

That creates a very clean thesis problem:

> Do commonly used automatic RAG/hallucination evaluators remain reliable when context length, distractor content and label noise change?

A thesis can compare several evaluators against a small human-annotated reference set. This is much cheaper than training a new LLM.

## 4.5 Promising direction C: low-resource Bengali NLP/LLM evaluation

Low-resource language research remains active. BenLLM-Eval (LREC-COLING 2024) found substantial weaknesses for LLMs on Bengali across several NLP tasks. citeturn924209search2

More recent work introduced Bengali-specific benchmarks for numerical reasoning, culture/linguistic knowledge and broader multilingual evaluation. citeturn924209search4turn924209search9turn924209academia51

The opportunity is no longer “benchmark an LLM in Bengali” — that is already well underway. A more defensible gap is:

> controlled evaluation of **why** Bengali performance changes under tokenization, code-switching, translation artifacts, domain shift or culturally grounded content.

That produces a causal or ablation-style experiment rather than another leaderboard.

---

# 5. Directions to Avoid for a 4–5 Month Thesis

| Direction | Why risky |
|---|---|
| Training a new foundation model | Compute and data requirements are far beyond the timeline |
| Autonomous multi-agent system as a “new algorithm” | Scope explodes; evaluation is often weak |
| New IoT protocol/security hardware stack from scratch | Hardware/debugging can dominate the research |
| Wet-lab bioinformatics project | Requires facilities, biological validation and longer cycles |
| Large-scale single-cell foundation model training | Compute, preprocessing and domain complexity |
| Generic chatbot/RAG application | More engineering than research unless the experimental question is central |
| Medical diagnosis with recruited clinicians | High recruitment/ethics/time risk for an undergraduate team |
| New HCI accessibility study without participant access | Recruitment can block the project even when the prototype is easy |
| “Novel hybrid deep learning model” on one public dataset | Extremely repetitive and often difficult to publish |

---

# 6. Domain Verdict

## Best domain overall: **AI/ML**, specifically evaluation/robustness

**Reason:** the domain offers the best combination of accessible public datasets, software-only experimentation, rapid iteration, strong recent literature, reproducible evaluation and a current gap at the *evaluation layer*. The main trade-off is saturation: the thesis must be framed around a sharp stress condition or methodological weakness rather than “better RAG.”

## Best alternative: **HCI**, specifically appropriate human reliance on AI

This has excellent scientific value and strong publication potential because empirical findings remain mixed. The main risk is participants and experimental design.

## Best non-LLM domain: **IoT security/generalization**

The data are public and the metrics are concrete. The challenge is avoiding repetition with the large number of single-dataset IDS papers.

## Best computational-biology option: **leakage-aware protein function prediction**

The problem is scientifically meaningful and computation-friendly. The learning curve in biology is the main cost.
