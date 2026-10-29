# Undergraduate CSE Thesis Research Landscape (2021–2026)

> **Purpose of This Document:** This document provides an evidence-backed, critical investigation of four major Computer Science and Engineering (CSE) research domains—**Internet of Things (IoT)**, **Human-Computer Interaction (HCI)**, **Bioinformatics & Computational Biology**, and **Artificial Intelligence / Machine Learning (AI/ML)**—specifically tailored for a final-year undergraduate thesis with a **2-month pre-defence (proposal/initial results)** and a **4–5 month final defence** window.

---

## Executive Framework: Distinguishing Four Dimensions of Thesis Viability

Before examining individual domains, it is critical to separate four concepts that undergraduate students and advisors frequently conflate:

| Dimension | Definition | Why It Matters for Your 4–5 Month Timeline |
| :--- | :--- | :--- |
| **1. Scientific Novelty** | The degree to which a theoretical proof, algorithm, or physical system has never been proposed before. | High pure novelty (e.g., inventing a new transformer attention mechanism or a new cryptographic primitive) often requires 12–24 months of mathematical iteration and massive compute. Moderate algorithmic novelty paired with **high empirical/methodological novelty** is the sweet spot for an undergraduate thesis. |
| **2. Publication Potential** | The likelihood that the work passes peer review at a reputable IEEE, ACM, Springer, Elsevier, or Oxford/Nature venue. | Reviewers reject papers not primarily for lacking a complex new architecture, but for **weak baselines, data leakage, single-dataset overfitting, and lack of statistical rigor**. A rigorous empirical paper fixing a methodological flaw is more publishable than a "yet-another-hybrid-CNN-LSTM" paper. |
| **3. Implementation Feasibility** | How straightforward it is to write the code, configure the pipeline, or wire the hardware. | A project can have high implementation feasibility (e.g., running YOLOv8 on a traffic video dataset) but **zero research value** because it is purely an engineering exercise. |
| **4. Undergraduate Feasibility** | Whether a small undergraduate team can formulate the problem, gather data/participants, run controlled experiments, and defend valid results within 4–5 months using standard university/student resources. | Requires zero dependency on slow institutional bottlenecks (e.g., multi-month hospital IRB approvals, wet-lab biological synthesis, custom PCB fabrication, or 8×A100 GPU clusters). |

---

## Domain 1: Internet of Things (IoT)

### 1.1 Current Research Landscape & What Researchers Are Investigating
Between 2021 and 2026, academic IoT research has shifted decisively away from basic "connect a sensor to a cloud dashboard" architectures toward **edge intelligence, resource-constrained security, sustainable/battery-free operation, and physical-layer robustness**. Because billions of microcontroller-class devices (e.g., ESP32, ARM Cortex-M4/M7, nRF52840) operate in untrusted, noisy, and energy-starved environments, current research focuses on:
1. **TinyML and Hardware-Aware Edge Inference:** Compressing machine learning models (via INT8/INT4 quantization, structured pruning, and neural architecture search) to run within `<256 KB` SRAM and `<1 MB` Flash while maintaining accuracy and low millijoule-per-inference energy profiles.
2. **Cross-Domain IoT/IIoT Intrusion Detection Systems (IDS):** Detecting botnets, DDoS, MQTT/CoAP protocol exploits, and reconnaissance attacks at the network edge without relying on cloud backhaul.
3. **Device-Free Wireless Sensing (Wi-Fi CSI / UWB / mmWave):** Using Channel State Information (CSI) from commodity Wi-Fi chips (such as ESP32 or Intel 5300/AX210) for human activity recognition (HAR), fall detection, and occupancy counting without cameras.
4. **Lightweight Post-Quantum & Authenticated Encryption for Constrained Nodes:** Evaluating NIST-standardized post-quantum cryptography (ML-KEM/Kyber, ML-DSA/Dilithium) and NIST lightweight cryptography (Ascon) on 32-bit microcontrollers under memory, latency, and power constraints.
5. **LPWAN (LoRaWAN / NB-IoT) Link Reliability & Adaptive Data Rate (ADR):** Mitigating packet collisions, urban multipath fading, and energy waste in dense low-power wide-area networks.

### 1.2 Why These Problems Matter
- **Security & Resilience:** Industrial IoT (IIoT) and smart-infrastructure deployments cannot afford the latency or privacy risk of streaming raw telemetry to cloud servers for anomaly detection.
- **Sustainability & Maintenance Cost:** Replacing batteries across thousands of deployed nodes is logistically prohibitive; cutting inference or transmission energy by 40% directly extends device lifetime by years.
- **Privacy:** Camera-based monitoring in homes and hospitals faces severe privacy resistance; RF/Wi-Fi CSI sensing and local TinyML processing preserve privacy by design.

### 1.3 Peak Attention vs. Oversaturated Directions
| Status | Subfields / Topics | Why? |
| :--- | :--- | :--- |
| **Oversaturated (Avoid)** | • Smart agriculture/irrigation prototypes (DHT11 + soil moisture + Blynk/ThingSpeak)<br>• Basic smart home/parking prototypes<br>• Training heavy CNN-LSTM/BiLSTM models on a single IoT IDS dataset (e.g., BoT-IoT or NSL-KDD) on a desktop GPU and claiming "99.9% accuracy for IoT" | Reviewers at IEEE IoT Journal, ACM SenSys, and reputable conferences immediately desk-reject hardware-stitching projects that lack algorithmic/empirical inquiry, as well as "IoT security" papers that never test models on actual microcontroller memory/latency budgets or across different network datasets. |
| **High Attention & Meaningful Gaps** | • **Cross-dataset generalization in IoT IDS** (training on `Edge-IIoTset`, testing on `CICIoT2023` / `TON_IoT`)<br>• **Physical TinyML deployment trade-offs** (quantization-induced accuracy drop vs. CPU clock frequency, SRAM peak, and milliwatt draw on ESP32/STM32)<br>• **Cross-environment Wi-Fi CSI sensing** (models trained in Room A failing in Room B)<br>• **Benchmarking NIST Ascon & PQC (ML-KEM) on constrained IoT RTOS (FreeRTOS/Zephyr)** | These problems expose the gap between **simulated benchmark optimism** and **physical edge reality**. Very few papers combine software benchmarks with real microcontroller profiling ($5–$15 hardware). |

### 1.4 Realistic vs. Infeasible Directions for a 4–5 Month Undergraduate Thesis
* **Realistic (High Undergraduate Feasibility):**
  * Buying 2–3 commodity microcontrollers (e.g., ESP32-S3, Raspberry Pi Pico, or STM32 Nucleo—costing `$6–$15` locally) and conducting a rigorous **hardware-in-the-loop benchmark** of quantized TinyML anomaly detectors or lightweight cryptographic handshakes, measuring exact SRAM, Flash, inference latency (ms), and power draw across clock frequencies.
  * Conducting a **cross-dataset generalization and feature-stability study** across modern public IoT security datasets (`CICIoT2023`, `Edge-IIoTset`, `TON_IoT`), quantifying how feature distribution shifts collapse detection F1-scores and evaluating domain-invariant feature selection or lightweight test-time adaptation.
* **Too Large / Expensive / Infeasible (Avoid):**
  * Deploying a 50-node outdoor LoRaWAN mesh across a city or agricultural field (hardware cost, weatherproofing, and spectrum/gateway logistics will consume 4+ months before any data is collected).
  * Designing custom energy-harvesting PCBs or custom silicon/FPGA accelerators from scratch.
  * Proposing a brand-new MAC-layer network routing protocol tested only in NS-3/OMNeT++ without physical validation (high risk of reviewer skepticism regarding simulation assumptions).

---

## Domain 2: Human-Computer Interaction (HCI)

### 2.1 Current Research Landscape & What Researchers Are Investigating
Modern HCI (published at venues like ACM CHI, CSCW, UIST, ASSETS, and IJHCS) is not "UI design" or "building an app and asking 10 friends if they like it." It is a rigorous empirical discipline investigating **how humans perceive, trust, collaborate with, and experience friction within interactive computing systems**. From 2022 to 2026, four themes dominate:
1. **Human-AI Interaction (HAI) & Cognitive Load in Generative AI Workflows:** Understanding how users interact with Large Language Models (LLMs) and AI coding/writing assistants—specifically investigating **over-reliance (automation bias)**, metacognitive monitoring, verification fatigue, and mental workload (measured via NASA-TLX and behavioral logs).
2. **Computational & Experiential Web/Mobile Accessibility (a11y):** Auditing and repairing accessibility barriers (WCAG 2.1/2.2 violations, broken ARIA landmarks, screen-reader navigation traps, cognitive overload) using automated tools, LLMs, and empirical studies with assistive-technology users.
3. **Deceptive Design ("Dark Patterns") & Usable Privacy/Security:** Quantifying how manipulative UI patterns in e-commerce, regional mobile apps, cookie consent banners, and financial apps coerce user behavior, and designing friction-aware interventions that protect users without causing warning fatigue.
4. **Inclusive & Low-Resource / Dialect-Aware Interaction:** Investigating how standard interfaces, voice assistants, and AI tools fail non-Western, multilingual, low-literacy, or neurodivergent user populations.

### 2.2 Why These Problems Matter
- **The Verification Crisis in AI:** As developers and students increasingly rely on AI-generated code and text, empirical CHI studies (2023–2025) show that while task speed appears to increase, users often accept subtle security bugs or factual hallucinations because current UIs do not scaffold **critical verification**.
- **Digital Exclusion:** Over 90% of top websites still exhibit detectable WCAG accessibility failures, and automated LLM code generators (like GPT-4o or Copilot) routinely generate inaccessible HTML/React components unless specifically constrained.
- **Consumer Harm:** Dark patterns in regional fintech, e-commerce, and subscription interfaces directly exploit cognitive biases, particularly among less digitally literate populations.

### 2.3 Peak Attention vs. Oversaturated Directions
| Status | Subfields / Topics | Why? |
| :--- | :--- | :--- |
| **Oversaturated (Avoid)** | • Building a generic mobile/web app (e.g., mental health tracker, campus navigator, e-learning portal) and evaluating it solely with a 10-question System Usability Scale (SUS) survey on 15 classmates<br>• Basic VR/AR museum or classroom tours without a controlled comparative interaction hypothesis<br>• Unstructured "prompt engineering" studies without controlled cognitive or behavioral variables | A system build + SUS questionnaire is an undergraduate software engineering capstone, **not an HCI research thesis**. Reviewers reject studies that lack a controlled experimental design (e.g., within-subjects counterbalanced conditions) or objective behavioral metrics. |
| **High Attention & Meaningful Gaps** | • **Accessibility of LLM-generated UI code** (systematic auditing + repair pipelines such as ReAct/feedback loops for WCAG/ARIA compliance)<br>• **Calibrating trust and reducing cognitive load (NASA-TLX) in AI-assisted programming/debugging** via explanation scaffolding or uncertainty highlighting<br>• **Cross-cultural / regional taxonomy and empirical impact of Dark Patterns** in mobile apps<br>• **Methodological rigor in mental workload (NASA-TLX) and usability evaluation** combining objective task telemetry (time-on-task, error rates, gaze/scroll behavior) with validated scales | These topics do not require building a massive backend; they require a **clever interface prototype or auditing pipeline** and a **tightly controlled within-subjects experiment ($N=24\text{--}40$)** or large-scale automated UI corpus analysis. |

### 2.4 Realistic vs. Infeasible Directions for a 4–5 Month Undergraduate Thesis
* **Realistic (High Undergraduate Feasibility):**
  * **Automated + Empirical Accessibility Research:** Evaluating and improving how LLMs generate or repair accessible web components (e.g., using `axe-core`, Pa11y, and DOM tree feedback loops across a benchmark of 200–500 UI components), optionally paired with a focused usability evaluation.
  * **Controlled Within-Subjects Human-AI Study ($N=24\text{--}36$ CSE students):** Investigating how different interface interventions (e.g., inline confidence highlighting, step-by-step verification checklists, or contrastive explanations) affect bug detection rate, verification time, and NASA-TLX cognitive load when reviewing AI-generated code. Because the target population is **novice/intermediate programmers**, recruiting 30 CSE undergraduates on campus is 100% legitimate, fast, and free!
  * **Corpus-Based + User Evaluation of Dark Patterns:** Auditing 100–200 regional e-commerce/fintech apps against established dark-pattern taxonomies (Gray et al., Mathur et al.) and running a controlled A/B experiment on user comprehension and consent fatigue.
* **Too Large / Expensive / Infeasible (Avoid):**
  * Clinical HCI studies requiring hospital patients, children, or vulnerable clinical populations (IRB/ethics approval and recruitment alone take 4–8 months).
  * Longitudinal field deployments lasting 3–6 months (impossible within a 4–5 month total thesis window).
  * Custom BCI (Brain-Computer Interface) or expensive eye-tracking / motion-capture hardware studies if your university lab does not already own and calibrate the equipment daily.

---

## Domain 3: Bioinformatics & Computational Biology

### 3.1 Current Research Landscape & What Researchers Are Investigating
Computational biology has undergone a paradigm shift with protein language models (ESM-2, ProtTrans), geometric deep learning (graph neural networks on molecular structures), and high-throughput single-cell omics. However, recent landmark critiques in *Briefings in Bioinformatics*, *Nature Machine Intelligence*, and *Bioinformatics* (2023–2026) have exposed a massive **generalization and data-leakage crisis**. Active research now centers on:
1. **Leakage-Free & Cold-Start Drug-Target Interaction (DTI) / Affinity (DTA) Prediction:** Moving away from random train-test splits on datasets like Davis, KIBA, and BindingDB toward **cold-drug, cold-target, and scaffold/sequence-homology-aware splits** (using frameworks like *Therapeutics Data Commons (TDC)* and *DataSAIL*) so models learn biophysical interactions rather than memorizing sequence similarity.
2. **Antimicrobial Peptide (AMP) & Therapeutic Peptide Discovery:** Using sequence embeddings (ESM-2) and physicochemical descriptors to identify peptides effective against multidrug-resistant (ESKAPE) pathogens, while controlling for hemolytic toxicity and negative-sample selection bias.
3. **Single-Cell RNA Sequencing (scRNA-seq) Batch Integration & Cross-Tissue Cell-Type Annotation:** Developing lightweight, interpretable models that annotate cell types across different sequencing platforms (10x Genomics, Smart-seq2) and donor batches without collapsing rare cell populations.
4. **Genomic Antimicrobial Resistance (AMR) & Pathogen Virulence Prediction:** Predicting antibiotic resistance phenotypes directly from whole-genome sequencing (WGS) $k$-mer profiles or pan-genome graphs (e.g., PATRIC / BV-BRC datasets) with explainable gene/mutation attribution.

### 3.2 Why These Problems Matter
- **Preventing False Scientific Claims in Drug Discovery:** Dozens of published deep learning DTI models claim $>0.95$ AUROC under random splitting, yet their performance drops to near-random ($0.55\text{--}0.62$ AUROC) when tested on an unseen protein family or novel chemical scaffold. Fixing and benchmarking this leakage is a top priority in computational biology today.
- **Global Health & Antibiotic Resistance:** AMR is a leading global mortality threat, especially in South Asia. Computational screening of AMPs and genomic AMR markers dramatically narrows down wet-lab candidates at zero wet-lab cost.

### 3.3 Peak Attention vs. Oversaturated Directions
| Status | Subfields / Topics | Why? |
| :--- | :--- | :--- |
| **Oversaturated (Avoid)** | • Running standard classifiers (SVM, Random Forest, basic CNN) on small, legacy microarray cancer gene-expression datasets (e.g., TCGA subsets or colon/leukemia microarrays) with random 80/20 splits<br>• Proposing complex black-box GNN+Transformer fusion architectures on Davis/KIBA using **random splits** without cold-start or homology-disjoint evaluation<br>• COVID-19 X-ray / CT classification (belongs to medical imaging, completely oversaturated and largely rejected now) | Legacy microarray classification is 15 years outdated. Meanwhile, reviewers at *Bioinformatics* and *Briefings in Bioinformatics* now actively reject DTI or protein-prediction papers that rely on random splitting because sequence homology leaks training answers into the test set. |
| **High Attention & Meaningful Gaps** | • **Systematic auditing & mitigation of sequence-homology / scaffold data leakage** in DTI, AMP, or DNA-binding protein benchmarks using cluster-based/DataSAIL splits<br>• **Lightweight ESM-2 / PLM representation fusion with biophysical features** for cold-start peptide toxicity/activity prediction<br>• **Out-of-distribution (OOD) robustness in scRNA-seq cell-type annotation** across unseen donors/batches<br>• **Explainable pan-genome / $k$-mer AMR phenotype prediction** across geographic isolates | These directions require **zero wet-lab experiments**, rely on gold-standard public repositories (TDC, DBAASP, UniProt, CellxGene, BV-BRC), and directly address the #1 methodological concern of 2024–2026 bioinformatics reviewers. |

### 3.4 Realistic vs. Infeasible Directions for a 4–5 Month Undergraduate Thesis
* **Realistic (High Undergraduate Feasibility):**
  * **Dry-Lab Benchmarking & Methodological Innovation:** Using pre-computed protein language model embeddings (e.g., `ESM2-t6_8M` or `ESM2-t12_35M`, which run easily on a free Google Colab T4 GPU or Kaggle 2×T4) and molecular fingerprints (RDKit Morgan/ECFP4, MACCS) on curated **Therapeutics Data Commons (TDC)** or **DBAASP** datasets to investigate cold-start generalization, negative-sampling bias, or domain adaptation.
  * **Explainable Genomic AMR / Peptide Classification:** Training and interpreting gradient-boosted trees, sparse linear models, and lightweight neural networks across geographically or phylogenetically stratified splits to test whether discovered biomarkers remain stable across splits.
* **Too Large / Expensive / Infeasible (Avoid):**
  * **3D Molecular Dynamics (MD) Simulations or Full AlphaFold3/Rosetta Retraining:** All-atom GROMACS simulations or training 3D equivariant diffusion models from scratch require hundreds of GPU-hours and deep biophysics expertise.
  * **Wet-Lab Validation:** Synthesizing peptides or sequencing local hospital samples cannot be completed within a 4–5 month CSE thesis budget or timeline.
  * **Whole-Genome Assembly Pipelines on Raw Terabyte FASTQ Reads:** Storage and RAM bottlenecks (`>64–128 GB` RAM required) make raw read assembly impractical on student hardware; always work with processed contigs, $k$-mer matrices, protein sequences, or curated gene-count matrices.

---

## Domain 4: Artificial Intelligence / Machine Learning (AI/ML)

### 4.1 Current Research Landscape & What Researchers Are Investigating
In 2024–2026, the AI/ML landscape is bifurcated: industrial labs with thousands of GPUs dominate foundation-model pre-training, while academic researchers (at NeurIPS, ICML, ICLR, AAAI, ACL, EMNLP, and IEEE TNNLS) focus intensely on **evaluation rigor, efficiency, reliability, tabular/time-series foundations, and domain-specific adaptation**. Key research directions include:
1. **Tabular Machine Learning under Real-World Imperfections:** Following landmark studies (Grinsztajn et al., NeurIPS 2022; McElfresh et al., NeurIPS 2023; *TabArena*, 2025), researchers are investigating *when and why* Gradient Boosted Decision Trees (XGBoost, LightGBM, CatBoost) still outperform or lose to modern tabular deep learning (TabPFN, FT-Transformer, RealMLP) under **temporal drift, missing data mechanisms (MCAR/MAR/MNAR), class imbalance, and uninformative features**.
2. **Time-Series Forecasting & Anomaly Detection Rigor:** After Zeng et al. (AAAI 2023, *LTSF-Linear*) proved that simple one-layer linear models beat complex Transformers on standard benchmarks, recent work (*TimesNet*, *PatchTST*, *TFB*, and *TAB* 2024–2025) focuses on disentangling preprocessing (instance normalization, patching) from model architecture and fixing flawed anomaly-detection metrics (such as the "point-adjustment" protocol flaw).
3. **Retrieval-Augmented Generation (RAG) Faithfulness & Small Language Model (SLM) Hallucination Auditing:** Evaluating and mitigating subtle, span-level hallucinations (using benchmarks like *RAGTruth*, *HaluEval*, and *TruthfulQA*) in compact open-weight models (`1B–8B` parameters like Llama-3.2, Qwen-2.5, Gemma-2) when retrieving over noisy, contradictory, or low-resource documents.
4. **Robust Federated & Edge Learning:** Defending federated aggregation against client data poisoning, label-flipping, and severe non-IID data heterogeneity without heavy cryptographic overhead.
5. **Post-Training Quantization (PTQ) & Calibration Sensitivity:** Investigating how 4-bit/8-bit quantization (AWQ, GPTQ, GGUF) disproportionately degrades reasoning, minority-language performance, or calibration confidence in small language and vision models.

### 4.2 Why These Problems Matter
- **The Reproducibility & Benchmark Crisis:** Across AI/ML, complex architectures have repeatedly claimed state-of-the-art results due to unfair baseline tuning, flawed metrics, or static benchmark overfitting. Papers that provide **clean, controlled, statistically rigorous ablations** are among the most cited and respected contributions at top venues.
- **Practical Deployment:** Most real-world enterprise, medical, and scientific data is **tabular or time-series**, not raw web text, and most organizations can only afford to run **quantized small models (`1B–7B`)** or tree ensembles rather than massive proprietary APIs.

### 4.3 Peak Attention vs. Oversaturated Directions
| Status | Subfields / Topics | Why? |
| :--- | :--- | :--- |
| **Oversaturated (Avoid)** | • "Sentiment analysis / fake news detection on social media using BERT/RoBERTa"<br>• "Plant leaf disease / brain tumor / chest X-ray classification using transfer learning (ResNet50/VGG16/YOLOv8)"<br>• "Stock/crypto price prediction using LSTM/GRU"<br>• Wrapping an OpenAI/Gemini API call into a chatbot PDF reader and calling it a "RAG thesis" | Thousands of nearly identical undergraduate papers are submitted on these exact topics every year. Reviewers reject them immediately because they offer zero methodological insight, rely on toy datasets, and merely call standard `.fit()` pipelines. |
| **High Attention & Meaningful Gaps** | • **Tabular ML vs. Tabular DL (TabPFN / FT-Transformer vs. GBDTs)** under realistic data corruption (MNAR missingness, concept drift, label noise)<br>• **Auditing & mitigating span-level hallucinations in RAG with Small Language Models (`1B–7B`)** under conflicting or noisy retrieved context<br>• **Deconstructing time-series forecasting / anomaly detection pipelines** (evaluating normalization, lookback horizon, and non-stationarity across simple linear vs. patch-based models)<br>• **Quantization-induced degradation & calibration drift** in compact models across reasoning and low-resource tasks | These topics are **compute-efficient** (runnable on a single consumer GPU or free Colab/Kaggle T4/P100), address high-impact debates in 2024–2026 NeurIPS/ICML/ACL literature, and produce clear, publishable empirical matrices. |

### 4.4 Realistic vs. Infeasible Directions for a 4–5 Month Undergraduate Thesis
* **Realistic (High Undergraduate Feasibility):**
  * **Controlled Empirical/Ablation Studies on Tabular, Time-Series, or SLM/RAG Benchmarks:** Running systematic experiments across 15–30 curated datasets (OpenML/TabArena, Monash Time Series, or RAGTruth subsets) with strict cross-validation, hyperparameter budgets (Optuna), statistical significance testing (Wilcoxon signed-rank test, Critical Difference diagrams), and slice-based error analysis.
  * **Federated Learning Robustness Simulation:** Using the *Flower* (`flwr`) framework on a single machine to simulate 20–100 heterogeneous clients under non-IID Dirichlet partitions ($\alpha \in \{0.1, 0.5, 1.0\}$) and Byzantine poisoning attacks, evaluating lightweight aggregation defenses.
* **Too Large / Expensive / Infeasible (Avoid):**
  * Pre-training an LLM or Vision Foundation Model from scratch.
  * Fine-tuning `30B–70B+` parameter models requiring multi-node A100/H100 clusters.
  * Pure theoretical convergence proofs for deep non-convex optimization without strong prior graduate-level math preparation.

---

## Cross-Domain Summary: Where Does Undergraduate Research Shine?

```mermaid
flowchart TD
    A["4 CSE Thesis Domains"] --> B["1. IoT"]
    A --> C["2. HCI"]
    A --> D["3. Bioinformatics"]
    A --> E["4. AI/ML"]

    B --> B1["Best Angle: Cross-Dataset IDS Generalization & Physical TinyML Profiling on ESP32"]
    C --> C1["Best Angle: LLM UI Accessibility Auditing/Repair & Controlled Code-Verification Cognitive Load Studies"]
    D --> D1["Best Angle: Leakage-Free (Cold-Start/Homology-Aware) DTI & Antimicrobial Peptide Prediction"]
    E --> E1["Best Angle: Tabular/Time-Series Robustness under Drift & RAG Faithfulness in Small Models"]
```

| Domain | Primary Bottleneck for Undergrads | Best Strategy to Guarantee 4–5 Month Completion | Typical Target Venues for Strong Undergrad Work |
| :--- | :--- | :--- | :--- |
| **IoT** | Hardware debugging delays & simulation-only skepticism | Combine **multi-dataset software evaluation** (`CICIoT2023` + `Edge-IIoTset`) with **1–2 physical boards** (`ESP32`) for real latency/memory/power profiling. | *IEEE Internet of Things Journal*, *IEEE Access*, *Computer Communications*, ACM SenSys/MobiSys Workshops, IEEE ICC/GLOBECOM. |
| **HCI** | Participant recruitment & shallow "SUS-only" evaluation | Either study **developers/CS students** ($N=30$ on campus) with objective telemetry + NASA-TLX, or pair **automated UI/accessibility corpus auditing** with a focused user study. | ACM CHI (Late-Breaking Work / Full Paper), ACM ASSETS, CSCW, *International Journal of Human-Computer Studies (IJHCS)*, OzCHI/NordiCHI. |
| **Bioinformatics** | Biological jargon & massive raw sequencing files | Focus on **dry-lab tabular/sequence benchmarks** (TDC, DBAASP, preprocessed scRNA-seq matrices) using pretrained protein embeddings (`ESM-2`) and strict leakage-free splitting (`DataSAIL`). | *Briefings in Bioinformatics*, *Bioinformatics* (Oxford), *IEEE/ACM TCBB*, *Computers in Biology and Medicine*, BIBM. |
| **AI/ML** | GPU compute limits & "yet-another-model" oversaturation | Focus on **data-centric and evaluation-centric research** (tabular drift, time-series ablations, RAG hallucination detection, or quantized SLM calibration) that runs on 1 GPU. | NeurIPS/ICML/ICLR Datasets & Benchmarks Track or Workshops, AAAI, ACL/EMNLP Findings, *Pattern Recognition*, *Expert Systems with Applications*. |
