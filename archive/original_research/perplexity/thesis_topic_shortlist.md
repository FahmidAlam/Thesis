# Thesis Topic Shortlist and Recommendation

## Scoring rubric
Scores are 1–10, where higher is better except **technical difficulty** and **cost**, where higher means harder/costlier. Scores are planning judgments based on accessible data, reproducible evaluation, and the stated undergraduate timeline; they are not acceptance probabilities.

| Research area | Research gap | Novelty | Dataset availability | Evaluation clarity | Technical difficulty | Cost | Predence feasibility | 4–5 month feasibility | Publication potential | Overall score |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IoT: cross-dataset lightweight IDS | Generalization and resource evidence, not another random-split score | 8 | 9 | 9 | 7 | 3 | 9 | 8 | 8 | 8.4 |
| HCI: uncertainty and recovery design for AI assistance | Appropriate reliance, not self-reported trust alone | 8 | 7 | 8 | 5 | 3 | 8 | 8 | 7 | 7.8 |
| Bioinformatics: cross-cohort gene-signature reproducibility | External validity and feature stability | 9 | 8 | 8 | 8 | 3 | 7 | 7 | 8 | 7.8 |
| AI/ML: shift-aware calibration of compact models | Calibration, robustness and reproducibility | 7 | 9 | 9 | 6 | 2 | 9 | 9 | 7 | 8.1 |
| IoT: TinyML activity/anomaly detection | Accuracy-energy-latency trade-off on actual hardware | 7 | 7 | 8 | 7 | 5 | 7 | 7 | 7 | 7.3 |
| HCI/HRI: detection of interaction breakdowns | Reproducible error detection and human factors | 7 | 6 | 7 | 7 | 4 | 6 | 6 | 7 | 6.7 |

## Shortlisted directions

### 1. Lightweight IoT IDS Under Dataset Shift
**Proposed title:** *Do Lightweight IoT Intrusion Detectors Generalize? A Cross-Dataset and Resource-Aware Evaluation.*

- **Problem:** High benchmark scores may not survive different device populations or traffic captures.
- **Existing research:** CICIoT2023 and older benchmarks are widely used with RF, boosting, CNN/LSTM and deep classifiers, often on controlled data and random splits.
- **Main gap:** Few student-scale studies jointly test independent-domain performance, probability calibration, and deployability with a leakage-resistant protocol.
- **RQs:** (1) How large is the in-domain to cross-domain macro-F1 drop? (2) Which compact model gives the best macro-F1/latency/model-size trade-off? (3) Does calibration/abstention reduce high-confidence errors under shift?
- **Setup:** CICIoT2023 subsample with deterministic sampling; N-BaIoT and/or a compatible 2024 CIC dataset as external test; Python, scikit-learn, XGBoost, PyTorch only if needed; optional Raspberry Pi.
- **Evaluation:** Macro-F1, balanced accuracy, per-class recall, AUPRC, ECE/Brier, bootstrap CIs, inference latency, RAM/model size; baselines: logistic regression, RF, XGBoost, compact MLP.
- **Expected contribution:** Reproducible evidence and a resource-aware model recommendation.
- **Risks:** Feature/label mismatch; very large data; unintended leakage.
- **Fallback:** One recent dataset with chronological/device-group splits plus N-BaIoT binary external test.

### 2. Interface Design for Appropriate Reliance on AI
**Proposed title:** *Uncertainty and Recovery Cues for Calibrated Reliance on an AI Study Assistant: A Controlled HCI Experiment.*

- **Problem:** Users can accept plausible but wrong AI suggestions, while trust questionnaires alone do not measure whether reliance is appropriate.
- **Existing research:** Human-AI interfaces commonly study trust/usability in short studies; HCI literature recognizes narrow samples and context limits.
- **Main gap:** A bounded task experiment can isolate whether uncertainty and recovery cues improve correct acceptance/rejection and recovery after scripted failures.
- **RQs:** (1) Do calibrated uncertainty cues improve appropriate reliance? (2) Which recovery cue improves correction success/time? (3) How do effects vary by AI experience?
- **Setup:** Web prototype; 24–40 adult students if ethics approval permits; deliberately seeded correct/incorrect recommendations; consent, anonymized logs, brief post-task interview.
- **Evaluation:** Task accuracy, correct acceptance/rejection, error-recovery time/success, SUS, NASA-TLX, trust scale, mixed-effects or paired tests as appropriate, qualitative thematic analysis.
- **Expected contribution:** Evidence-based interface recommendation with transparent scope.
- **Risks:** Ethics approval/recruitment and underpowered subgroup analysis.
- **Fallback:** Within-subject study with 20–24 participants; restrict claims to exploratory evidence and prioritize effect sizes/CIs.

### 3. Cross-Cohort Reproducibility of Gene-Expression Signatures
**Proposed title:** *External Validation and Feature Stability of Compact Gene-Expression Classifiers for [One Disease].*

- **Problem:** High-dimensional gene-expression classifiers can look strong internally but fail on independent cohorts.
- **Existing research:** TCGA/GEO feature-selection models commonly use SVM, random forest, LASSO and deep learning; many infer biomarkers from predictive importance.
- **Main gap:** A fully documented, external-cohort comparison of predictive transfer, calibration and gene-set stability is more defensible than another single-cohort classifier.
- **RQs:** (1) What is the external-performance drop? (2) Which model/feature-selection pipeline produces the most stable signature? (3) Does preprocessing choice materially change cross-cohort conclusions?
- **Setup:** Select one disease only after confirming two compatible public cohorts; TCGA/GEO; R/Bioconductor or Python; pathway enrichment as secondary interpretation.
- **Evaluation:** Nested CV, untouched external cohort, AUROC/AUPRC, Brier/calibration, balanced accuracy, bootstrap CI, stability selection/Jaccard; baselines: elastic net, SVM, RF.
- **Expected contribution:** Reproducible cross-cohort benchmark and candidate—not clinically validated—signature.
- **Risks:** Cohort compatibility, batch effects, label ambiguity, bioinformatics learning curve.
- **Fallback:** Binary disease-vs-control GEO-only task with two cohorts and standard normalization; omit multi-omics and deep learning.

### 4. Calibration Under Dataset Shift in Tabular ML
**Proposed title:** *Beyond Accuracy: Calibration and Robustness of Compact Tabular Classifiers Under Distribution Shift.*

- **Problem:** A model can rank examples well yet give misleading confidence when deployment data differs.
- **Existing research:** Many papers optimize accuracy/AUROC on random splits with boosted trees or neural networks.
- **Main gap:** A tightly scoped, statistically sound comparison of discrimination, calibration and operational threshold behavior across predefined domains/times.
- **RQs:** (1) Does best AUROC imply best calibration? (2) Do post-hoc calibrators improve decision quality under shift? (3) Are model differences stable over repeated splits/seeds?
- **Setup:** One public task with natural temporal/domain partition; Python, scikit-learn; logistic regression, RF, HistGradientBoosting/XGBoost, compact MLP.
- **Evaluation:** AUROC, AUPRC, Brier, ECE, calibration curves, risk-coverage, CIs, runtime/memory; baselines are the classical models.
- **Expected contribution:** A reusable evaluation template and evidence-driven model choice.
- **Risks:** Dataset must have a valid non-random split; overly generic framing.
- **Fallback:** Use documented train/test years or sites and limit to calibration plus repeatability.

### 5. TinyML Trade-offs for Sensor Classification
**Proposed title:** *Accuracy, Latency, and Memory Trade-offs of Quantized TinyML Models for Sensor-Based Activity Recognition.*

- **Problem:** cloud-quality classifiers may not fit microcontroller budgets.
- **Existing research:** Lightweight CNNs, quantization and pruning are common; comparisons often omit consistent hardware profiling.
- **Main gap:** A reproducible same-task comparison across float/quantized models on a named low-cost board.
- **RQs:** (1) What accuracy is lost from integer quantization? (2) Which architecture meets a fixed latency/RAM limit? (3) Do conclusions transfer across two public sensor datasets?
- **Setup:** UCI HAR/WISDM-like public datasets; TensorFlow Lite Micro; ESP32 or Arduino Nano 33 BLE Sense only if already available.
- **Evaluation:** Macro-F1, latency, flash/RAM, model size, optionally measured power; baselines: decision tree, 1D CNN, compact CNN.
- **Expected contribution:** Hardware-grounded deployment evidence.
- **Risks:** Hardware/toolchain issues and insufficient power instrumentation.
- **Fallback:** Benchmark latency/memory in emulator/Raspberry Pi and transparently omit energy claims.

### 6. Reproducible HRI Error-Detection Benchmark Study
**Proposed title:** *Robust Multimodal Detection of Interaction Breakdowns in a Public Human–Robot Interaction Benchmark.*

- **Problem:** HRI failures undermine user experience, and standardized evaluation remains limited.
- **Existing research:** ERR@HRI supplies multimodal failure labels; deep multimodal methods are common.
- **Main gap:** Compare simple unimodal/multimodal baselines with participant-independent splits and explain error modes.
- **RQs:** (1) Does multimodal fusion outperform the strongest unimodal baseline? (2) How does performance change under participant-held-out testing? (3) Which errors are systematically missed?
- **Setup:** ERR@HRI; Python; logistic/SVM plus compact temporal model if resources permit.
- **Evaluation:** Macro-F1, per-class recall, participant-held-out CV, confusion matrices, CIs.
- **Expected contribution:** Strong evaluation and failure analysis rather than a larger model.
- **Risks:** Access/preprocessing and specialized multimodal data.
- **Fallback:** Use supplied features, two modalities, and classical fusion models.

## Feasibility schedule
| Period | Deliverables |
|---|---|
| Weeks 1–2 | Read 25–35 core papers; make a claim-evidence matrix; choose one sharply bounded RQ and datasets; reproduce one baseline. |
| Weeks 3–4 | Final protocol, hypotheses, metrics, split rules, risk register, ethics submission if HCI; proposal draft. |
| Month 2 | Predence/proposal defence material; baseline pipeline; data card; pilot experiment and revision. |
| Month 3 | Main experiments; ablations limited to those answering RQs; logging, versioning and preliminary plots. |
| Month 4 | External/robustness evaluation; CI/statistical analysis; error analysis; repeat critical runs. |
| Month 5 | Write methods/results; package code/environment/data instructions; supervisor revisions; defence rehearsal. |

## Recommendation
### Best domain
**IoT security with rigorous ML evaluation** is the strongest overall fit when you want an experimental CSE thesis without dependence on participant recruitment or wet-lab access. It has mature public data, clear measurements, a practical systems/security motivation, and a gap that can be answered through careful experimental design rather than an unrealistic new algorithm.

### Best three topics
1. Cross-dataset lightweight IoT IDS.
2. Shift-aware calibration of compact tabular ML models.
3. Cross-cohort reproducibility of gene-expression signatures, if your team has bioinformatics supervision.

### Best overall topic
Choose **“Do Lightweight IoT Intrusion Detectors Generalize? A Cross-Dataset and Resource-Aware Evaluation.”** It supports a credible two-month proposal because datasets, baselines and metrics are immediately available; it fits 4–5 months by limiting the work to 3–4 models, two datasets, and a fixed protocol. Its trade-off is that the novelty is methodological/evaluative rather than a new neural architecture; this is a strength for a defensible undergraduate thesis, but publication requires meticulous leakage control, external validation, transparent code, and a clearly motivated venue.

### Topics to avoid on this timeline
- LLM/foundation-model training from scratch, large multimodal model development, or “novel architecture” projects: compute and baseline burden are too high.
- Wet-lab biomarker validation, drug discovery claims, or broad multi-omics integration: biological validation and harmonization exceed the schedule.
- Smart-city/industrial IoT field deployment: permissions, hardware failures, and longitudinal data collection are unpredictable.
- HCI work involving clinical populations, children, or accessibility communities without established ethical/recruitment support: it risks unethical scope and schedule failure.
- Blockchain/IoT systems without a concrete attacker, testbed, and measurable security/latency/energy outcome: usually becomes an implementation demo, not research.
