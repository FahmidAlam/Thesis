# Emerging CSE Research Landscape (2022–2026): Domain Survey, Search Methodology, and Verified Source Log

**Target Profile:** Final-Year Undergraduate Computer Science & Engineering (CSE) Thesis (Two-Semester Timeline, Bangladesh / Global Graduate Admissions Target)  
**Date of Analysis:** October 2026  
**Scope:** Internet of Things (IoT) & Edge Systems, Human-Computer Interaction (HCI) & Usable Security, Bioinformatics & Computational Biology, Artificial Intelligence & Machine Learning (AI/ML) Robustness & Efficiency, and Wider CSE (Software Engineering, Program Analysis & Cybersecurity).

---

## 1. Executive Overview & Terminology Primer for Undergraduate Researchers

Selecting an undergraduate CSE thesis topic that stands out to Master's and PhD admissions committees in North America and Europe requires moving beyond **application-building projects** (e.g., *"Building an IoT smart irrigation app"* or *"Fine-tuning BERT on a scraped Bangla sentiment dataset"*). Admissions committees and peer reviewers look for **methodological rigor, falsifiable hypotheses, awareness of literature pitfalls, and reproducible empirical validation**.

To make this report accessible across multiple CSE subfields, key technical terms are defined below as they appear across the five domains:

* **Data Leakage / Data Snooping:** When information from the evaluation (test) set inadvertently contaminates the training process—for example, randomly splitting network packets from the *same continuous attack session* (`CICIoT2023`) or evolutionary clones of the *same bacterial outbreak* (`BV-BRC`) across train and test sets, inflating accuracy to $>98\%$ while real-world generalization collapses.
* **Shortcut Learning (Clever Hans Effect):** When a machine learning model achieves high accuracy by memorizing spurious background artifacts (such as specific IP addresses, C/C++ variable names, or hub protein degrees) rather than the underlying causal signal.
* **Concept Drift & Covariate Shift:** *Covariate shift* occurs when the input distribution $P(X)$ changes after deployment (e.g., a physical gas/IMU sensor ages, or traffic comes from a new hospital/network). *Concept drift* occurs when the conditional relationship $P(Y \mid X)$ changes over time (e.g., new attack variants or evolving user behaviors).
* **TinyML & On-Device Learning (ODL):** Deploying and updating machine learning models directly on ultra-constrained microcontrollers (MCUs like the ESP32-S3, STM32, or nRF52840) that typically have only **256 KB to 512 KB of SRAM** (volatile working memory) and **1 MB to 8 MB of Flash** (storage), with no operating system or GPU.
* **Matter & Thread Protocols:** *Matter* (developed by the Connectivity Standards Alliance, backed by Apple, Google, and Amazon) is the new industry-standard application-layer protocol for interoperable smart homes. *Thread* is an IPv6-based, low-power wireless mesh networking protocol (IEEE 802.15.4) commonly paired with Matter on battery-powered IoT devices.
* **Appropriate Reliance (RAIR / RSR):** In Human-AI Interaction, the goal is not maximizing blind user trust, but achieving *appropriate reliance*: adopting the AI's advice when it is correct (*Relative AI Reliance*) and overriding the AI when it hallucinates or errs (*Relative Self-Reliance*).
* **Dark Patterns (Deceptive Design):** User interface (UI) designs intentionally crafted to trick, coerce, or manipulate users into unintended decisions (e.g., hidden subscription fees, confirmshaming, pre-selected data-sharing opt-ins, or fake countdown timers).
* **WCAG & Screen-Reader Accessibility Tree:** The *Web Content Accessibility Guidelines (WCAG)* define international standards for accessible web/mobile design. Assistive technologies like **Android TalkBack** or **NVDA** rely on an underlying semantic tree (DOM/ARIA labels) to read interfaces aloud to blind and low-vision (BLV) users.
* **Antimicrobial Resistance (AMR) & Whole-Genome Sequencing (WGS):** *AMR* occurs when bacteria evolve mechanisms to survive antibiotic drugs. *WGS* determines the complete DNA sequence of a bacterium, allowing computational models to predict whether an isolate is **Susceptible (S)**, **Intermediate (I)**, or **Resistant (R)** to a drug.
* **$k$-mer & FracMinHash Sketching:** A *$k$-mer* is a substring of length $k$ (e.g., $k=31$ nucleotides) extracted from DNA/RNA reads. *FracMinHash sketching* (used in tools like `sylph` and `sourmash`) hashes all $k$-mers and retains only a deterministic fraction (e.g., $1/200$th of hashes below a threshold), compressing gigabytes of genomic data into megabytes of RAM.
* **Post-Training Quantization (PTQ) & Expected Calibration Error (ECE):** *PTQ* compresses neural network weights and activations from 16-bit floating point (FP16) down to 8-bit or 4-bit integers (INT8/INT4/NF4) without retraining. *ECE* measures whether a model's predicted confidence probability matches its true empirical accuracy.
* **Program Slicing & Paired Vulnerability Evaluation (`PrimeVul`):** *Program slicing* uses static control-flow and data-flow analysis (via Abstract Syntax Trees and Program Dependence Graphs) to extract only the lines of code that influence a specific variable or security sink. *Paired evaluation* tests whether a vulnerability detector can distinguish a vulnerable function $f_{\text{vuln}}$ from its exact patched version $f_{\text{patch}}$ after a security commit.

---

## 2. Systematic Search Strategy & Epistemic Transparency Statement

### 2.1 Search Strategy & Information Sources
Rather than relying on generic topic lists, we conducted a multi-stage systematic literature and resource investigation across five major CSE domains:
1. **Primary Academic Databases & Venues Queried:**
   * **Systems, IoT & Security:** USENIX Security, NDSS, IEEE S&P, ACM CCS, RAID, ACM SenSys, ACM/IEEE IPSN, IEEE IoT Journal, IEEE TNNLS, and MDPI *Sensors*.
   * **Human-Computer Interaction & Accessibility:** ACM CHI, ACM CSCW (`PACM HCI`), ACM ASSETS, ACM FAccT, ACM COMPASS, W4A, and ACL BLP (Bangla Language Processing Workshop).
   * **Bioinformatics & Computational Biology:** *Nature Methods*, *Nature Biotechnology*, *Nature Communications*, *Science*, *PNAS*, *Genome Biology*, *Nucleic Acids Research (NAR)*, *Bioinformatics* (Oxford), and *Briefings in Bioinformatics*.
   * **AI/ML & Software Engineering:** NeurIPS (including Datasets & Benchmarks Track), ICML, ICLR, ACL/EMNLP/NAACL/EACL, IEEE/ACM ICSE, ACM FSE, ISSTA, and MSR.
2. **Time Window & Citation Tracing:**
   * Prioritized peer-reviewed studies and high-impact preprints published between **2022 and 2026**, using backward citation tracing to identify foundational benchmarks (e.g., `CAMI II` 2022, `Arp et al.` 2022, `LineVul` 2022) and forward citation tracing to identify recent critiques, audit studies, and 2025–2026 follow-ups (e.g., `PrimeVul` ICSE 2025, `ALPAR` 2026, `Pavan et al.` 2026, `Schlett et al.` 2026).
3. **Failure-Mode & Limitation Targeting:**
   * Executed targeted boolean searches for `"data leakage"`, `"cross-dataset generalization"`, `"concept drift"`, `"shortcut learning"`, `"negative results"`, `"empirical study"`, `"overreliance"`, and `"benchmark contamination"` within each domain to distinguish genuine unresolved scientific gaps from hyped, overcrowded tasks.

### 2.2 Transparency on Access & Inspection Levels
In strict compliance with research integrity standards:
* **No Fabrication:** Every paper title, author list, publication year, venue, DOI/URL, dataset URL, and reported metric in this report has been verified against live public bibliographic records, open-access repositories (arXiv, PubMed Central, ACL Anthology, USENIX, NDSS, Nature Communications, Genome Biology), and official GitHub repositories.
* **Explicit Inspection Labels:** In Section 4 (Verified Source Log), each of the **69 cataloged papers** explicitly states its **Inspection Level**. Where papers were open-access or hosted on public preprint/proceedings servers, we inspected the abstract, metadata, methodology, experimental metrics, and official code/dataset repositories. Where publisher paywalls applied (e.g., certain IEEE Xplore or ACM DL articles without open preprints), we relied strictly on verified abstracts, official author/publisher summaries, and public companion artifacts without claiming full-text PDF inspection.
* **Preprint Status:** Preprints from 2025–2026 (`arXiv`) are explicitly labeled as preprints and cross-checked against peer-reviewed foundations before being used to support any research gap.

---

## 3. Domain-by-Domain Research Landscape & Emerging Directions

Below, we map the research landscape across five CSE areas. For each area, we distinguish **overcrowded/saturated tropes** from **genuinely emerging or unresolved directions**, and trace the required five-part analytical chain:
> **Why it matters now $\rightarrow$ What researchers have already achieved $\rightarrow$ What remains unresolved $\rightarrow$ Why the gap matters $\rightarrow$ How an undergraduate researcher could investigate it.**

---

### 3.1 Domain 1: Internet of Things (IoT), Edge Computing & Cybersecurity

#### Landscape Overview
IoT research is undergoing a structural transition between 2022 and 2026. Early IoT research focused on basic cloud-connected sensor prototyping and training static deep learning models on tabular network traffic datasets. Today, three forces dominate serious academic venues (SenSys, NDSS, USENIX Security, IEEE IoT Journal):
1. **Methodological reckoning in IoT Network Intrusion Detection Systems (NIDS)** following landmark critiques of data leakage (`Arp et al., 2022`; `Cantone et al., 2024`).
2. **Post-deployment On-Device Learning (ODL) and Concept Drift adaptation** on bare-metal microcontrollers (`Lin et al., 2022`; `Disabato & Roveri, 2024`; `Pavan et al., 2026`).
3. **Security and privacy analysis of the newly standardized Matter and Thread protocols** (`Shashwat et al., 2023`; `Wang et al., 2025`; `Schlett et al., 2026`; `Nino et al., 2026`).

* **Established Field with Unresolved Questions:** Machine learning-based IoT Network Intrusion Detection (`CICIoT2023`, `TON_IoT`). Overcrowded with naive accuracy-chasing papers, yet wide open for rigorous cross-environment generalization and streaming drift adaptation.
* **Genuinely Emerging Directions (2024–2026):** Label-efficient continual learning on $<512\text{ KB}$ SRAM microcontrollers (`Pavan et al., 2026`) and encrypted traffic fingerprinting/defense in Matter-over-Thread/Wi-Fi smart homes (`Schlett et al., 2026`).

#### Direction 1.1: Leakage-Free, Cross-Environment & Drift-Adaptive IoT Intrusion Detection
* **Why it matters now:** Smart homes and industrial IoT networks face continuous botnet, DDoS, and reconnaissance attacks, requiring lightweight anomaly detection at the edge router/gateway.
* **What researchers have already achieved:** Large-scale benchmarks like `CICIoT2023` (Neto et al., 2023) and standardized NetFlow suites like `NF-UQ-NIDS` / `NF-ToN-IoT` (Sarhan et al., 2022) enabled hundreds of papers to report $98\%\text{--}99.9\%$ F1-scores using Random Forests, CNNs, and Transformers. Recently, Cantone et al. (2024) and Kılıç & Şengül (2026) applied cross-dataset evaluation and SHAP-based feature selection to diagnose generalization failures.
* **What remains unresolved:** Models trained on standard random splits of `CICIoT2023` exploit **session/temporal data snooping** (adjacent 100-packet windows from the same attack run appear in both train and test sets) and testbed shortcuts (window size, TTL, fixed attacker IPs). When tested across different devices, future time windows, or unseen networks, accuracy collapses to $35\%\text{--}55\%$. Static SHAP pruning (Kılıç & Şengül, 2026) removes static shortcuts but cannot adapt to dynamic temporal concept drift on an edge gateway.
* **Why the gap matters:** Deploying an IoT IDS evaluated via random splits creates a false sense of security while generating crippling false-alarm rates in real networks (Arp et al., 2022).
* **How an undergraduate researcher could investigate it:** Re-partition `CICIoT2023` and `NF-ToN-IoT` using strict chronological, session-disjoint, and device-disjoint splits; quantify the exact accuracy collapse across standard classifiers; prune testbed-specific shortcut features via multi-environment SHAP stability; and benchmark a lightweight streaming drift-adaptive classifier (e.g., Hoeffding Adaptive Tree or Frozen Backbone + Adaptive $k$-NN with Page-Hinkley drift detection) on a Raspberry Pi or Linux network emulator.

#### Direction 1.2: Label-Efficient On-Device Continual Learning for TinyML Under Sensor Drift
* **Why it matters now:** TinyML models deployed on low-cost microcontrollers (ESP32-S3, STM32, nRF52840) for predictive maintenance, acoustic monitoring, or environmental sensing degrade over weeks and months due to sensor aging, temperature shifts, and physical mounting drift.
* **What researchers have already achieved:** Lin et al. (NeurIPS 2022) demonstrated compile-time sparse backpropagation under 256 KB SRAM (*Tiny Training Engine*). Disabato & Roveri (IEEE TNNLS 2024) introduced *TML-CD* (combining a frozen CNN feature extractor with an adaptive $k$-NN and Page-Hinkley drift detector), while Custode et al. (SenSys 2024) demonstrated ultra-fast decision-tree inference (*Fast-Inf*) on batteryless MCUs.
* **What remains unresolved:** As highlighted in Pavan et al.'s (2026) survey of ~70 TinyML On-Device Learning studies, over $80\%$ of papers simulate adaptation in Python assuming **100% immediate ground-truth labels** arrive after every sample—an impossible assumption for unattended field sensors. Furthermore, the interaction between INT8 post-training quantization and out-of-distribution sensor drift, alongside exact millijoule ($\text{mJ}$) energy and SRAM costs on dual-core commodity MCUs, remains poorly quantified.
* **Why the gap matters:** Without label-scarce (unsupervised or $<5\%$ active-query/pseudo-labeled) adaptation verified on real MCU hardware, on-device learning cannot be deployed in real-world unattended IoT nodes.
* **How an undergraduate researcher could investigate it:** Benchmark frozen INT8 backbones paired with confidence-gated prototype/latent-replay updates and Page-Hinkley drift detection under $<5\%$ label budgets on public sensor-drift datasets (UCI Gas Sensor Drift, WISDM IMU, MIMII audio) and measure exact SRAM, latency, and current draw (via an INA219 sensor) on a $\$10$ ESP32-S3 or RP2040 board (or Renode MCU emulator).

#### Direction 1.3: Privacy vs. Energy Trade-offs in Encrypted Matter & Thread Smart Homes
* **Why it matters now:** Matter (over Wi-Fi and Thread) has become the unified industry standard for smart homes across Apple, Google, Amazon, and Samsung ecosystems.
* **What researchers have already achieved:** Shashwat et al. (IEEE CNS 2023) and Wang et al. (NDSS 2025) uncovered critical trust asymmetries and multi-admin access-control vulnerabilities in Matter controllers. In 2026, Schlett et al. (`arXiv:2602.01932`) proved that a passive wireless eavesdropper can identify Matter device types ($\ge 88\%$ accuracy) and specific user interactions ($>95\%$ accuracy) purely from encrypted packet sizes and inter-arrival times, while Nino et al. (`arXiv:2610.04141`) demonstrated physical flash credential extraction and node cloning.
* **What remains unresolved:** Existing studies stop at demonstrating the attacks or proposing conceptual mitigations. No study has implemented and benchmarked **energy- and latency-aware traffic-shaping defenses (adaptive packet padding and state-aware chaffing)** or **lightweight continuous session-counter attestation** inside the open-source Matter SDK (`connectedhomeip`) on actual resource-constrained Thread/Wi-Fi MCUs (ESP32-C6/H2).
* **Why the gap matters:** Naive constant-rate traffic padding or heavy cryptographic re-attestation drains coin-cell/AA batteries on Thread end-devices and introduces unacceptable smart-home command latency.
* **How an undergraduate researcher could investigate it:** Compile the open-source `connectedhomeip` Matter SDK on Linux virtual nodes and/or 2–3 low-cost ESP32-C6 boards ($\$8\text{--}\$10$ each); reproduce the Schlett et al. (2026) encrypted traffic fingerprinting classifier; implement cluster-aware quantized packet padding + scheduled low-duty-cycle chaffing in the Matter transport layer; and map the Pareto frontier of attacker F1 reduction vs. MCU energy ($\text{mWh}$) and latency ($\text{ms}$).

---

### 3.2 Domain 2: Human-Computer Interaction (HCI), Usable Security & Accessibility

#### Landscape Overview
Between 2023 and 2026, HCI research at CHI, CSCW, ASSETS, and FAccT has pivoted sharply toward the human bottlenecks of generative AI and digital inclusion:
1. **Cognitive cost-benefit models of human over-reliance on AI** (`Vasconcelos et al., 2023`; `Kim et al., 2024`; `Kabir et al., 2024`).
2. **Automated and developer-in-the-loop auditing of accessibility violations and deceptive dark patterns** in LLM-generated UIs (`Aljedaani et al., 2024`; `Zhong et al., 2025`; `Fathallah et al., 2025`; `Chen et al., 2025`; `Tang et al., 2025`).
3. **Global South / Bangladesh-grounded usable security, e-commerce trust, and multilingual interaction** (`Sultana et al., 2023`; `Sharma et al., 2023`; `Mim et al., 2024`; `Rahman et al., 2025`; `Hasan & Dipta, 2025`).

* **Established Field with Unresolved Questions:** Web/mobile accessibility evaluation and developer usable security (`Perry et al., 2023`).
* **Genuinely Emerging Directions (2024–2026):** Mitigating "dual-harm" (WCAG accessibility failures + deceptive dark patterns) introduced during LLM "vibe coding" (`Chen et al., 2025`; `Fathallah et al., 2025`), and cross-script (Bangla/Banglish/English) verification interfaces to combat LLM hallucination over-reliance.

#### Direction 2.1: Mitigating Human Over-Reliance on Bilingual (Bangla/Banglish/English) LLM Outputs via Low-Friction Verification UIs
* **Why it matters now:** Students, professionals, and general internet users in Bangladesh rely daily on conversational LLMs across three linguistic modalities—standard Bangla script, Romanized "Banglish", and English—for coding, health, legal, and financial decisions.
* **What researchers have already achieved:** Vasconcelos et al. (CSCW 2023) established that users verify AI advice only when the cognitive effort of verification is lower than the perceived utility of accuracy. Kabir et al. (CHI 2024) showed programmers overlook ChatGPT misinformation $39\%$ of the time due to its polite, authoritative style, while Kim et al. (FAccT 2024) showed first-person uncertainty hedging (*"I'm not sure, but..."*) reduces over-reliance in English.
* **What remains unresolved:** Prior studies tested only monolingual English crowdworkers in Western contexts. In diglossic South Asian settings, LLMs hallucinate more frequently in Bangla/Banglish, yet users face a **double barrier**: (1) *language prestige bias* (treating English or formal Bangla prose as inherently authoritative) and (2) *high cross-lingual verification friction* (having to manually translate a Bangla/Banglish AI claim into English search queries to verify it against reliable web sources).
* **Why the gap matters:** Linguistic hedging alone fails when verifying a claim requires cross-lingual query formulation and tab-switching.
* **How an undergraduate researcher could investigate it:** Build a lightweight web experimental testbed (*BornoVerify*) that segments LLM responses into atomic claims, highlights uncertain claims, and provides a **1-click bilingual verification drawer** (auto-fetching parallel Bangla and English source snippets). Conduct a counterbalanced $3 \text{ (UI)} \times 3 \text{ (Script: Bangla, Banglish, English)}$ within-subjects study with $N=36$ bilingual participants in Bangladesh using pre-cached, seeded correct/hallucinated scenarios, analyzing over-reliance via Generalized Linear Mixed-Effects Models (GLMM).

#### Direction 2.2: Preventing "Hidden Darkness" (Dark Patterns) and Accessibility Debt in AI-Assisted Front-End Development
* **Why it matters now:** Developers increasingly generate front-end HTML/React/Flutter components using LLM coding assistants ("vibe coding") without manual UI/UX review.
* **What researchers have already achieved:** Aljedaani et al. (W4A 2024) found that **$84\%$ of ChatGPT-generated websites contain WCAG accessibility errors**. Fathallah et al. (*AccessGuru*, ASSETS 2025) demonstrated taxonomy-driven LLM repair of HTML accessibility errors across 3,500+ violations. Concurrently, Chen et al. (2025, `arXiv:2502.13499`) discovered that **over $33\%$ of LLM-generated e-commerce UI components contain deceptive dark patterns** (fake urgency, hidden costs, pre-selected opt-ins) even under neutral prompts.
* **What remains unresolved:** Existing studies evaluate generated code in isolation without a **human developer-in-the-loop**. No study has examined whether software developers notice and remove LLM-injected dark patterns and accessibility barriers during coding tasks, or whether an integrated IDE/browser auditing assistant can simultaneously remediate both harms without slowing down development.
* **Why the gap matters:** Unchecked AI code generation is rapidly scaling both digital exclusion (for screen-reader users) and consumer manipulation (dark patterns) across web and mobile ecosystems.
* **How an undergraduate researcher could investigate it:** First, construct an empirical benchmark auditing 200+ LLM-generated UI components for e-commerce/fintech workflows across 4 open/commercial LLMs using Axe-Playwright (`AccessGuru`) and a structured dark-pattern rubric (`DECEPTICON` / Chen et al.). Second, run a within-subjects lab study with $N=30\text{--}36$ CSE students/web developers comparing standard LLM UI coding against a lightweight browser/VS Code auditing companion that flags dark patterns and WCAG/screen-reader traps with 1-click corrective re-prompting.

#### Direction 2.3: Multimodal LLM Auditing of Screen-Reader Accessibility in Mixed-Script (Bangla + English) Mobile Apps
* **Why it matters now:** Essential mobile apps in Bangladesh—mobile financial services (bKash, Nagad), e-government portals, ride-sharing, and e-commerce—use dense mixed-script (Bangla + English) layouts, image-only promotional banners, and cross-platform frameworks (Flutter/React Native).
* **What researchers have already achieved:** Zhong et al. (*ScreenAudit*, CHI 2025) showed that feeding Android view hierarchies and TalkBack traversal transcripts to an LLM detects $69.2\%$ of screen-reader interaction errors compared to $31.3\%$ for Google's rule-based Accessibility Scanner. Perera et al. (CHI 2025) and Kodandaram et al. (*Savant*, ASSETS 2024) explored LLM mediation for blind users.
* **What remains unresolved:** Both rule-based scanners and English-centric LLM auditors (`ScreenAudit`) fail on **mixed-script South Asian apps**, where English text-to-speech (TTS) engines misread Romanized or untagged Bangla strings, bilingual dynamic modals trap TalkBack focus, and localized icons lack culturally meaningful Bangla content descriptions.
* **Why the gap matters:** Over 750,000 visually impaired people and millions of low-literacy users in Bangladesh depend on audio/screen-reader navigation for financial and public services.
* **How an undergraduate researcher could investigate it:** Extend the open-source Android Accessibility Service / `UIAutomator` + LLM inspection pipeline (`ScreenAudit` style) to detect mixed-script TTS language-tag mismatches, missing Bangla ARIA/content descriptions, and focus traps across 25–30 popular Bangladeshi Android apps; evaluate precision/recall against manual expert/TalkBack audits and test a real-time bilingual voice/label repair overlay with $N=12\text{--}15$ eyes-free/BLV or developer participants.

---

### 3.3 Domain 3: Bioinformatics & Computational Biology (Dry-Lab CSE Focus)

#### Landscape Overview
Computational biology between 2022 and 2026 has experienced two major shifts highly relevant to computer scientists:
1. **A rigor revolution against sequence/phylogenetic data leakage:** High-profile papers in *Nature Communications* (`DataSAIL`, Joeres et al., 2025), *NAR Genomics and Bioinformatics* (`GraphPart`, Teufel et al., 2023), *Briefings in Bioinformatics* (Bernett et al., 2024; Cheon et al., 2026), and *Bioinformatics* (`ALPAR`, Yurtseven et al., 2026) have exposed how shared evolutionary history invalidates standard random train/test splits in genomic and proteomic machine learning.
2. **Algorithmic compression for low-memory genomics & proteomics:** New statistical sketching algorithms (`sylph`, Shaw & Yu, *Nature Biotechnology* 2024) and Parameter-Efficient Fine-Tuning (PEFT/LoRA) of Protein Language Models (`ESM-2`, Lin et al., 2023; Schmirler et al., *Nature Communications* 2024; Sledzieski et al., *PNAS* 2024) now make state-of-the-art computational biology feasible on a **single 8–16 GB RAM laptop or single free-tier GPU** without wet-lab dependencies or supercomputers.

* **Established Field with Unresolved Questions:** Predicting Antimicrobial Resistance (AMR) from Whole-Genome Sequencing (`BV-BRC`, `CARD`) and sequence-based protein interaction/function prediction.
* **Genuinely Emerging Directions (2024–2026):** Similarity- and phylogeny-aware ML benchmarking (`DataSAIL`, `ALPAR`), zero-inflated Poisson $k$-mer sketching for low-memory metagenomics (`sylph`), and quantized/PEFT protein language models evaluated under strict homology splits.

#### Direction 3.1: Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in ML-Based Antimicrobial Resistance (AMR) Prediction
* **Why it matters now:** Antimicrobial resistance is a top global public health crisis (especially in South Asia). Machine learning on bacterial whole-genome sequences (WGS) promises rapid, automated prediction of drug resistance phenotypes.
* **What researchers have already achieved:** Public repositories like `BV-BRC` (Olson et al., NAR 2023) and `CARD 2023` (Alcock et al., NAR 2023) provide thousands of bacterial genomes paired with lab-verified antibiotic susceptibility phenotypes. Studies like Ren et al. (*Bioinformatics* 2022) trained CNNs, Random Forests, and SVMs on SNP/k-mer matrices, reporting $>0.90\text{--}0.96$ ROC-AUC under random 5-fold cross-validation. Recently, Yurtseven et al. (*BMC Microbiology* 2023; *Bioinformatics* 2026, `ALPAR`), Joeres et al. (*Nature Communications* 2025, `DataSAIL`), and Cheon et al. (*Briefings in Bioinformatics* 2026) introduced similarity-aware splitting and Phylogeny-Related Parallelism Scores (PRPS).
* **What remains unresolved:** In Gram-negative priority pathogens (*Klebsiella pneumoniae*, *Escherichia coli*, *Salmonella enterica*) that exchange genes via plasmids and horizontal gene transfer (HGT), models evaluated on random splits achieve artificially high accuracy by memorizing clonal lineage markers ("passenger mutations"). When tested on **unseen phylogenetic clades** or **isolates from underrepresented geographic regions (e.g., South Asia/Africa vs. North America/Europe)**, accuracy drops sharply and false-susceptible **Very Major Errors (VME)** spike.
* **Why the gap matters:** A clinical AMR model that fails on a new regional strain or hospital clade can lead to prescribing an ineffective antibiotic (a potentially fatal Very Major Error).
* **How an undergraduate researcher could investigate it:** Using 2,000–4,000 public assembled genomes from `BV-BRC` across 2–3 priority pathogens and 4 antibiotics, build a reproducible Python/Snakemake pipeline comparing four validation regimes: (1) Random CV, (2) `DataSAIL` sequence-similarity splits, (3) Core-genome phylogenetic clade-blocked splits, and (4) Cross-Geography holdout splits. Evaluate whether combining **PRPS convergent-evolution weighting** with **CARD regulatory/contextual features** (Cheon et al., 2026) or environment-invariant learning reduces VME rates and improves SHAP attribution precision on known `CARD` resistance genes. Runs 100% on a standard laptop/workstation.

#### Direction 3.2: Tiered Adaptive $k$-mer Sketching for Low-Memory ($\le 8\text{ GB}$ RAM) Joint Taxonomic and Resistome Profiling in Metagenomics
* **Why it matters now:** Shotgun metagenomic sequencing of clinical samples and wastewater enables real-time tracking of both infectious pathogens and mobile antimicrobial resistance genes (ARGs). However, public health and university labs in low-resource settings often only have standard laptops or desktops (8–16 GB RAM).
* **What researchers have already achieved:** Standard exact $k$-mer profilers like `Kraken2` require $>64\text{--}150\text{ GB}$ RAM for full microbial reference databases (Meyer et al., `CAMI II`, *Nature Methods* 2022). In late 2024, Shaw & Yu (*Nature Biotechnology* 2024) introduced `sylph`, which uses FracMinHash $k$-mer sketching (subsampling $1/c$ of $k$-mers, default $c=200$) and a zero-inflated Poisson model to profile whole bacterial genomes in ~15 GB RAM at $10\times$ the speed of Kraken2.
* **What remains unresolved:** While uniform FracMinHash subsampling ($c=200$) works brilliantly for whole bacterial chromosomes ($3\text{--}5\text{ million}$ base pairs, yielding $>15,000$ sketched $k$-mers), it breaks down mathematically on **short mobile genetic elements** like antimicrobial resistance genes in `CARD` ($800\text{--}1,500\text{ bp}$) and small plasmids, where $c=200$ retains only $4\text{--}7$ $k$-mers—causing severe variance and false negatives at low sequencing coverage.
* **Why the gap matters:** Epidemiologists need a unified, laptop-runnable ($\le 8\text{ GB}$ RAM) tool that profiles *both* who is there (host bacterial species) and *what resistance genes they carry* (the resistome) directly from raw FASTQ reads in minutes.
* **How an undergraduate researcher could investigate it:** Design and benchmark a **two-tier adaptive FracMinHash sketching pipeline** (extending `sylph` / `sourmash` in Rust/Python): Tier 1 uses sparse sketches ($c=200\text{--}400$) for chromosomal species (`GTDB` representatives, $<5\text{ GB}$ RAM), while Tier 2 uses dense sketches ($c=10\text{--}25$) with gene-length-adjusted Poisson containment confidence intervals for `CARD 2023` ARGs and plasmid markers ($<500\text{ MB}$ RAM). Benchmark precision, recall, F1, abundance L1 error, runtime, and peak RAM on `CAMI II` pathogen datasets and simulated ARG-spiked metagenomes.

#### Direction 3.3: Homology-Aware Evaluation of Quantized & Parameter-Efficient Protein Language Models (pLMs)
* **Why it matters now:** Protein Language Models (`ESM-2`, `ProtT5`, `SaProt`) are transforming protein engineering and variant effect prediction, but full fine-tuning of 650M–15B parameter models requires expensive multi-GPU clusters.
* **What researchers have already achieved:** Notin et al. (`ProteinGym`, NeurIPS 2023) established rigorous benchmarks for mutation fitness prediction across random, modulo, and contiguous sequence splits. In 2024, Schmirler et al. (*Nature Communications* 2024) and Sledzieski et al. (*PNAS* 2024) showed that Low-Rank Adaptation (LoRA/PEFT) of pLMs achieves up to $4.5\times$ training speedups and fits on a single GPU. Meanwhile, Bernett et al. (*Briefings in Bioinformatics* 2024) and Teufel et al. (`GraphPart`, 2023) proved that sequence similarity across splits drastically inflates protein ML metrics.
* **What remains unresolved:** Existing pLM PEFT benchmarks evaluate standard splits without systematically testing how **4-bit/8-bit quantization (QLoRA) and low-rank adapters** behave under **strict homology partitioning (`GraphPart` $<30\%$ identity) and contiguous positional holdouts (`ProteinGym` / `FLIP`)**, or whether augmenting a tiny pLM (`ESM-2 35M/150M`) with structural alphabet tokens (`Foldseek 3Di` / `SaProt`) beats a quantized `650M` sequence-only model under strict out-of-distribution splits.
* **Why the gap matters:** Researchers in compute-constrained labs need to know the exact Pareto frontier of VRAM/latency vs. out-of-family generalization so they do not waste compute on over-parameterized models that merely memorize homologous sequence families.
* **How an undergraduate researcher could investigate it:** Using the open-access Zenodo dataset/code from Schmirler et al. (2024) plus `FLIP` and `ProteinGym` clinical/DMS subsets, partition sequences via `GraphPart` and contiguous position splits; benchmark `ESM-2` (8M, 35M, 150M, 650M) and `SaProt-35M` across Frozen Probing, LoRA (FP16), and QLoRA (NF4/INT8) on a single 16 GB GPU (Colab T4 / Kaggle).

---

### 3.4 Domain 4: Artificial Intelligence & Machine Learning (Robustness, Efficiency & Evaluation Reliability)

#### Landscape Overview
In top AI/ML conferences (ICLR, ICML, NeurIPS, ACL/EMNLP 2023–2026), the highest-value contributions doable on **a single consumer/cloud GPU (16–24 GB VRAM)** are no longer "fine-tune model $X$ on dataset $Y$." Instead, they focus on **diagnostic auditing of foundation model failure modes under compression, uncertainty, and evaluation bias**, paired with lightweight inference-time or calibration-time fixes:
1. **Disproportionate degradation of quantized LLMs across non-Latin scripts and calibration metrics** (`Marchisio et al., EMNLP 2024`; `Li et al., ICML 2024`).
2. **Single-pass internal hidden-state probing for semantic uncertainty and hallucination detection** (`Farquhar et al., Nature 2024`; `Kossen et al., 2024`; `Geng et al., NAACL 2024`).
3. **Auditing biases and pretraining data contamination in LLM-as-a-Judge evaluators** (`Zheng et al., NeurIPS 2023`; `Hada et al., EACL 2024`; `Shi et al., ICLR 2024`; `Golchin & Surdeanu, ICLR 2024`).

* **Overcrowded / Saturated Tropes (Avoid):** Scraping a small Bangla/local dataset to fine-tune BERT/YOLO; building a standard LangChain RAG chatbot; applying off-the-shelf LoRA to summarize text.
* **Genuinely Emerging Directions (2024–2026):** Auditing and fixing calibration/hallucination-probe degradation in 4-bit quantized multilingual LLMs (`Marchisio et al., 2024` + `Kossen et al., 2024`), and debiasing open-weights LLM judges under code-mixing and benchmark contamination.

#### Direction 4.1: Calibration Degradation and Semantic Entropy Probe Transferability in Quantized Multilingual LLMs
* **Why it matters now:** Deploying 7B–8B open-weights LLMs (`Llama-3.1-8B`, `Qwen2.5-7B`, `Aya-Expanse-8B`) on consumer GPUs or edge servers requires 4-bit or 8-bit Post-Training Quantization (PTQ: `AWQ`, `GPTQ`, `BitsAndBytes NF4`).
* **What researchers have already achieved:** Li et al. (ICML 2024) showed that 4-bit quantization degrades self-calibration (Expected Calibration Error, ECE) in English even when perplexity remains stable. Marchisio et al. (EMNLP 2024) demonstrated that quantization disproportionately harms **non-Latin script languages** (e.g., Bangla, Hindi, Arabic, Japanese), and that automatic multiple-choice benchmarks hide severe generative drops. Separately, Farquhar et al. (*Nature* 2024) and Kossen et al. (2024) introduced *Semantic Entropy* and single-pass *Semantic Entropy Probes (SEPs)* (linear classifiers trained on hidden layers) to detect LLM hallucinations cheaply.
* **What remains unresolved:** Nobody has investigated what happens to **internal uncertainty representations (Semantic Entropy Probes and logit calibration)** when a multilingual LLM undergoes 4-bit quantization across Latin vs. non-Latin scripts, nor whether **script-balanced PTQ calibration datasets** (replacing default English-only `WikiText2`/`C4` calibration in `AWQ`/`GPTQ`) simultaneously restore generative quality, ECE calibration, and cross-lingual hallucination probe AUROC.
* **Why the gap matters:** If 4-bit quantization makes a model both *more likely to hallucinate in non-Latin scripts* and *less calibrated / harder to probe for uncertainty*, low-resource deployments become dangerously overconfident.
* **How an undergraduate researcher could investigate it:** Using 1 GPU (16–24 GB VRAM) and the open-source `llmc` / `AutoAWQ` / `semantic-entropy-probes` toolkits, evaluate 3 open 7B–8B models across FP16, INT8, NF4, English-calibrated AWQ/GPTQ-4bit, and **Script-Balanced AWQ/GPTQ-4bit** on `Global-MMLU`, `MKQA`, and `MGSM` (spanning English, Bangla, Hindi, Arabic, Spanish). Measure Accuracy, ECE, Brier Score, and cross-lingual SEP hallucination detection AUROC.

#### Direction 4.2: Auditing and Debiasing Open-Weights LLM-as-a-Judge Evaluators Under Code-Mixing, Verbosity Perturbations, and Contamination
* **Why it matters now:** Because human evaluation is expensive, researchers worldwide use "LLM-as-a-Judge" (e.g., `Prometheus-2-7B`, `Llama-3.1-8B`, `Qwen2.5-7B`) to grade open-ended generations across languages.
* **What researchers have already achieved:** Zheng et al. (NeurIPS 2023, `MT-Bench`) identified position bias, verbosity bias (favoring longer answers regardless of quality), and self-enhancement bias in English LLM judges. Hada et al. (EACL 2024) compared LLM evaluators against 20,000 human ratings across 8 languages, finding severe positivity bias and poor human alignment in low-resource languages. Shi et al. (ICLR 2024, `Min-K% Prob`) and Golchin & Surdeanu (ICLR 2024) proved that pretraining data contamination skews LLM log-probabilities.
* **What remains unresolved:** How reliable are open-weights 7B–8B LLM judges when evaluating **code-mixed (Banglish/Hinglish) vs. native-script responses**, **controlled verbosity inflation** (padding factually flawed answers with polite filler), and **contaminated vs. uncontaminated benchmark items** (`Min-K% Prob`)? And can lightweight inference-time interventions (rubric decomposition, length-orthogonalized scoring, or hidden-state activation calibration) align open judges with human raters?
* **Why the gap matters:** Uncalibrated LLM judges systematically reward verbose, hallucinated, or English-mixed outputs, corrupting leaderboard rankings for low-resource NLP.
* **How an undergraduate researcher could investigate it:** Construct a controlled perturbation suite on top of `Microsoft Multilingual-LLM-Eval` (Hada et al., 2024), `MT-Bench`, and a 300-item bilingual Bangla/Banglish instruction set; measure judge consistency (Cohen's $\kappa$, Kendall's $\tau$, position/length sensitivity) across 4 open 7B–8B judge models; correlate judge scores with `Min-K% Prob` memorization scores; and evaluate a debiased rubric + post-hoc score calibration pipeline.

---

### 3.5 Domain 5: Wider CSE — Software Engineering, Program Analysis & Code Security

#### Landscape Overview
Software Engineering and Systems Security venues (ICSE, FSE, ISSTA, MSR, RAID, IEEE S&P) between 2022 and 2025 have exposed two critical failures at the intersection of program analysis and machine learning:
1. **The collapse of Deep Learning Vulnerability Detectors (`LineVul`, `CodeBERT`, `Devign`) on realistic, de-duplicated, paired security commits** (`Croft et al., ICSE 2023`; `Steenhoek et al., ICSE 2023`; `Chen et al., RAID 2023 DiverseVul`; `Ding et al., ICSE 2025 PrimeVul`).
2. **The functionality-vs-security conflict in LLM code generation and Automated Program Repair (APR)** (`Pearce et al., IEEE S&P 2022`; `Siddiq & Santos, 2022 SecurityEval`; `Bhatt et al., 2023 CyberSecEval`; `Xia et al., ICSE 2023`; `Jimenez et al., ICLR 2024 SWE-bench`) alongside **massive false-positive noise in dependency vulnerability alerts** (`Wu et al., ICSE 2023`).

#### Direction 5.1: Neuro-Symbolic Paired Vulnerability Detection via Program Slicing and Contrastive Commit Learning (`PrimeVul`)
* **Why it matters now:** Automated source-code vulnerability detection is critical for securing open-source C/C++ and Python infrastructure before release.
* **What researchers have already achieved:** Early transformer models like `LineVul` (Fu & Tantithamthavorn, MSR 2022) reported $>90\%$ F1 on `Big-Vul`. However, Croft et al. (ICSE 2023) proved that $20\%\text{--}71\%$ of labels in `Big-Vul` and `Devign` are noisy/duplicated, and Steenhoek et al. (ICSE 2023) showed via Integrated Gradients that models trigger on spurious variable names and comments. In 2024/2025, Ding et al. (ICSE 2025) released **PrimeVul**, a rigorously de-duplicated dataset with a **Pair-wise Evaluation** metric testing whether a model can distinguish a vulnerable function $f_{\text{vuln}}$ from its exact patched version $f_{\text{patch}}$. On `PrimeVul-Paired`, SOTA models collapse to **$<3\%\text{--}10\%$ Pair-wise Correct (`P-C`)**!
* **What remains unresolved:** Standard code models ingest the entire 100–300 line function as a flat token sequence, so a 2-line security patch (e.g., adding a bounds check or integer overflow guard) changes $<2\%$ of the embedding, causing the model to predict both $f_{\text{vuln}}$ and $f_{\text{patch}}$ identically (`P-V` or `P-B`). Whether combining **static backward/forward program slicing (via `Joern` / `Tree-sitter` around CWE-specific sinks)** with **pair-wise contrastive LoRA fine-tuning** can break the $<10\%$ `P-C` ceiling on `PrimeVul` remains an urgent open question.
* **Why the gap matters:** A vulnerability detector that cannot tell if a developer's security patch actually fixed the vulnerability is unusable in CI/CD code review pipelines.
* **How an undergraduate researcher could investigate it:** Using the `PrimeVul-Paired` dataset (`columbia-sec/PrimeVul`) and `DiverseVul` project-disjoint splits, use `Joern` or `Tree-sitter` to extract compact data-/control-flow slices around pointer/array/API sinks; train a parameter-efficient contrastive classifier (`UniXcoder` / `StarCoder2-3B` / `Qwen2.5-Coder-1.5B/7B` with LoRA on 1 GPU) that explicitly contrasts $(f_{\text{vuln}}, f_{\text{patch}})$ slices; and evaluate `P-C`, `VD-S` ($\text{FNR}$ at $\text{FPR} \le 0.5\%$), and robustness under semantics-preserving identifier renaming.

#### Direction 5.2: Closing the Functionality–Security Loop in LLM Code Generation and Repair (`Secure-Pass@k`)
* **Why it matters now:** Developers use LLMs both to generate new code and to automatically repair failing bugs (`Automated Program Repair`, `SWE-bench`).
* **What researchers have already achieved:** Pearce et al. (IEEE S&P 2022), Siddiq & Santos (`SecurityEval`, 2022), and Bhatt et al. (`Purple Llama CyberSecEval`, 2023) proved that $30\%\text{--}40\%$ of LLM code completions introduce CWE security vulnerabilities, and larger models are no safer than smaller ones. Conversely, Xia et al. (ICSE 2023) and Jimenez et al. (ICLR 2024, `SWE-bench`) showed that optimizing purely for unit-test pass rates (`Pass@k`) produces "patch overfitting"—patches that pass functional tests by bypassing checks or introducing security flaws.
* **What remains unresolved:** Security benchmarks (`SecurityEval`, `CyberSecEval`) test static CWE rules *without* running functional unit tests, while functional benchmarks (`HumanEval+`, `MBPP+`, `SWE-bench Lite`) run unit tests *without* auditing whether the generated/repaired code introduces CWE vulnerabilities. Furthermore, naive multi-turn SAST feedback often breaks functional unit tests when attempting to silence security warnings.
* **Why the gap matters:** Deploying a code patch that passes unit tests while introducing a SQL injection, command injection, or path traversal vulnerability creates severe production liability.
* **How an undergraduate researcher could investigate it:** Construct a unified **Dual-Oracle Benchmark** (pairing `SecurityEval` and `CyberSecEval` Python/C prompts with executable functional unit tests, plus auditing `SWE-bench Lite` candidate patches with `CodeQL`/`Semgrep`/`Bandit`/`ICD`) and evaluate a **Data-Flow-Guided Iterative Self-Repair loop** that jointly optimizes **`Secure-Pass@k`** (passing all functional unit tests *and* triggering zero SAST CWE rules) using open-weights coders (`Qwen2.5-Coder-7B`, `DeepSeek-Coder-6.7B`) on 1 GPU + CPU.

#### Direction 5.3: Hybrid Static Call-Graph + LLM Test Generation for Dependency Vulnerability Reachability
* **Why it matters now:** Modern software projects depend on hundreds of transitive open-source packages (`pip`, `npm`, `Maven`). Tools like GitHub Dependabot and `pip-audit` flood developers with CVE alerts.
* **What researchers have already achieved:** Wu et al. (ICSE 2023) demonstrated in the Maven ecosystem that only a small fraction of downstream projects declaring a vulnerable dependency actually invoke the vulnerable upstream method along a static call graph.
* **What remains unresolved:** Pure static call-graph tools (`PyCG`, `Jarvis`, `WALA`) suffer from sound/unsoundness trade-offs on dynamic language features (Python duck typing, decorators, callbacks) and cannot determine **path feasibility** (whether client inputs can actually satisfy the branch conditions needed to reach the vulnerable sink).
* **Why the gap matters:** Developers suffer from severe alert fatigue and either ignore critical CVEs or waste days upgrading dependencies whose vulnerable functions are completely unreachable.
* **How an undergraduate researcher could investigate it:** Combine static call-graph slicing in Python/Java with an LLM-guided **reachability witness test generator** that attempts to synthesize a small unit test in the downstream project that triggers a call to the upstream vulnerable function (verified via coverage instrumentation), separating *statically unreachable*, *statically reachable*, and *dynamically confirmed reachable* CVEs across 50–100 real open-source CVE-project pairs.

---

## 4. Comprehensive Verified Source Log (69 Papers, 2022–2026)

### Summary Table of Cataloged Literature Across Domains

| Cluster / Domain | Paper Count | Publication Years | Primary Venues Represented |
|---|---:|---|---|
| **Domain 1: IoT, Edge Systems & Protocol Security** | 16 | 2022–2026 | USENIX Security, NDSS, ACM SenSys, NeurIPS, IEEE TNNLS, IEEE IoT Journal, IEEE CNS, IEEE Access, *Sensors* |
| **Domain 2: HCI, Usable Security & Accessibility** | 17 | 2023–2025 | ACM CHI, ACM CSCW, ACM CCS, ACM ASSETS, ACM FAccT, ACM COMPASS, W4A, ACL BLP |
| **Domain 3: Bioinformatics & Computational Biology** | 16 | 2022–2026 | *Nature*, *Science*, *Nature Methods*, *Nature Biotechnology*, *Nature Communications*, *PNAS*, *Genome Biology*, *NAR*, *Bioinformatics*, *Briefings in Bioinformatics* |
| **Domain 4: AI/ML Robustness, Efficiency & Evaluation** | 9 | 2023–2024 | *Nature*, ICML, ICLR, NeurIPS, NAACL, EMNLP Findings, EACL Findings |
| **Domain 5: Software Engineering & Code Security** | 11 | 2022–2025 | IEEE/ACM ICSE, IEEE S&P, ICLR, RAID, MSR |
| **Total Verified Sources** | **69** | **2022–2026** | **All citations, DOIs/URLs, and datasets verified below** |

---

### 4.1 Domain 1 Source Log: IoT, Edge Computing, TinyML & Protocol Security (Papers [1]–[16])

#### [1] Dos and Don'ts of Machine Learning in Computer Security
* **Authors:** Daniel Arp, Erwin Quiring, Feargus Pendlebury, Alexander Warnecke, Fabio Pierazzi, Christian Wressnegger, Lorenzo Cavallaro, Konrad Rieck
* **Year & Venue:** 2022, *31st USENIX Security Symposium (USENIX Security '22)*, pp. 3971–3988 (Distinguished Paper Award)
* **DOI / Verified URL:** [https://www.usenix.org/conference/usenixsecurity22/presentation/arp](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) | Companion Portal: [https://dodo-mlsec.org/](https://dodo-mlsec.org/)
* **Inspection Level:** Verified Abstract, Metadata & Open-Access Paper Summary
* **Research Question & Methodology:** Why do ML models in security achieve near-perfect benchmark scores yet fail in deployment? Identifies 10 systemic pitfalls (sampling bias, label inaccuracy, data snooping, spurious correlations, base-rate fallacy, lab-only evaluation) across 30 top-tier security papers and empirical case studies.
* **Dataset / Testbed:** Network intrusion detection, malware detection, and source-code vulnerability benchmarks.
* **Evaluation Method & Metrics:** Prevalence audit across 30 papers; ablation studies measuring performance drops when data snooping and shortcut features are removed.
* **Reported / Methodological Limitations:** High-level methodological framework; leaves protocol-specific sanitization of newer IoT benchmarks (like `CICIoT2023` or `Matter`) to follow-up studies.
* **Undergraduate Thesis Relevance:** Foundational framework for designing a leakage-free IoT IDS or vulnerability detection evaluation protocol.

#### [2] CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment
* **Authors:** Euclides Carlos Pinto Neto, Sajjad Dadkhah, Raphael Ferreira, Alireza Zohourian, Rongxing Lu, Ali A. Ghorbani
* **Year & Venue:** 2023, *Sensors* (MDPI), Vol. 23, Issue 13, Article 5941
* **DOI / Verified URL:** [https://doi.org/10.3390/s23135941](https://doi.org/10.3390/s23135941) | Official Dataset: [https://www.unb.ca/cic/datasets/iotdataset-2023.html](https://www.unb.ca/cic/datasets/iotdataset-2023.html)
* **Inspection Level:** Open-Access Full Text / Feature Specification & Benchmark Inspected
* **Research Question & Methodology:** Executes 33 attacks across 7 categories (DDoS, DoS, Recon, Web, Brute Force, Spoofing, Mirai) on a 105-device IoT testbed (67 physical + 38 simulated) and extracts 47 fixed-window packet features.
* **Dataset / Testbed:** `CICIoT2023` raw PCAPs and CSVs (Canadian Institute for Cybersecurity).
* **Evaluation Method & Metrics:** Random 80/20 train/test split using RF, DNN, Adaboost, Perceptron, and LR; Accuracy, Precision, Recall, F1 (~99% binary, ~98% 8-class).
* **Reported / Methodological Limitations:** (1) Fixed 100-packet vs. 10-packet window aggregation creates trivial window-size shortcuts; (2) Random 80/20 splitting mixes windows from the exact same continuous attack session into train and test sets (temporal data snooping); (3) Extreme class imbalance (>90% DDoS/DoS).
* **Undergraduate Thesis Relevance:** Primary dataset for demonstrating accuracy collapse under chronological/session-disjoint and cross-device splits.

#### [3] Towards a Standard Feature Set for Network Intrusion Detection System Datasets
* **Authors:** Mohanad Sarhan, Siamak Layeghy, Marius Portmann
* **Year & Venue:** 2022, *Mobile Networks and Applications* (Springer), Vol. 27, pp. 357–370
* **DOI / Verified URL:** [https://doi.org/10.1007/s11036-021-01843-0](https://doi.org/10.1007/s11036-021-01843-0) | Dataset Portal: [https://staff.itee.uq.edu.au/marius/NIDS_datasets/](https://staff.itee.uq.edu.au/marius/NIDS_datasets/)
* **Inspection Level:** Verified Abstract, Metadata & Open Dataset Schema
* **Research Question & Methodology:** Converts raw PCAPs from four major datasets (`UNSW-NB15`, `BoT-IoT`, `ToN-IoT`, `CSE-CIC-IDS2018`) into a unified NetFlow feature schema (`NF-UQ-NIDS`) to enable cross-dataset evaluation.
* **Dataset / Testbed:** `NF-ToN-IoT`, `NF-BoT-IoT`, `NF-UNSW-NB15`, `NF-UQ-NIDS`.
* **Evaluation Method & Metrics:** Extra Trees ensemble evaluated via Accuracy, F1-score, Detection Rate (DR), and False Alarm Rate (FAR).
* **Reported / Methodological Limitations:** Standardizing feature columns does not solve semantic/distributional shift across testbeds during zero-shot transfer.
* **Undergraduate Thesis Relevance:** Provides clean, schema-aligned IoT flow datasets ready for cross-network generalization experiments on a laptop.

#### [4] Machine Learning in Network Intrusion Detection: A Cross-Dataset Generalization Study
* **Authors:** Marco Cantone, Claudio Marrocco, Alessandro Bria
* **Year & Venue:** 2024, *IEEE Access*, Vol. 12, pp. 158101–158119
* **DOI / Verified URL:** [https://doi.org/10.1109/ACCESS.2024.3472907](https://doi.org/10.1109/ACCESS.2024.3472907)
* **Inspection Level:** Open-Access Abstract, Methodology & Experimental Findings Verified
* **Research Question & Methodology:** Tests 4 ML classifiers across 4 harmonized NIDS datasets under within-dataset vs. cross-dataset protocols, paired with latent feature manifold visualizations.
* **Dataset / Testbed:** `CIC-IDS-2017`, `CSE-CIC-IDS2018`, `LycoS-IDS2017`, `LycoS-Unicas-IDS2018`.
* **Evaluation Method & Metrics:** Within- vs. cross-dataset Accuracy, Precision, Recall, F1, ROC-AUC.
* **Reported / Methodological Limitations:** Shows cross-dataset accuracy collapses from $>99\%$ to $40\%\text{--}55\%$, but evaluates enterprise NIDS rather than resource-constrained IoT edge nodes.
* **Undergraduate Thesis Relevance:** Direct methodological blueprint for cross-dataset generalization audits in IoT security.

#### [5] SHAP-Guided Feature Selection for Cross-Dataset Generalization in Network Intrusion Detection Systems
* **Authors:** Can Kılıç, Gökhan Şengül
* **Year & Venue:** 2026, *IEEE Access*, Vol. 14, pp. 90926–90936
* **DOI / Verified URL:** [https://doi.org/10.1109/ACCESS.2026.3703481](https://doi.org/10.1109/ACCESS.2026.3703481)
* **Inspection Level:** Verified Abstract, Metadata & Experimental Scope
* **Research Question & Methodology:** Uses SHAP feature importance stability across datasets to prune dataset-specific shortcut features and improve zero-shot cross-dataset transfer.
* **Dataset / Testbed:** `CICIDS2017`, `CSE-CIC-IDS2018`, `CICIDS2019`, `CICIoT2023`.
* **Evaluation Method & Metrics:** Cross-dataset Accuracy, Macro-F1, and minority-class Recall before and after SHAP feature pruning.
* **Reported / Methodological Limitations:** Static feature pruning cannot handle dynamic temporal concept drift or measure on-device edge gateway inference/adaptation costs.
* **Undergraduate Thesis Relevance:** State-of-the-art 2026 baseline to benchmark against in an IoT IDS generalization thesis.

#### [6] On-Device Training Under 256KB Memory
* **Authors:** Ji Lin, Ligeng Zhu, Wei-Ming Chen, Wei-Chen Wang, Chuang Gan, Song Han
* **Year & Venue:** 2022, *Advances in Neural Information Processing Systems (NeurIPS 2022)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2206.15472](https://arxiv.org/abs/2206.15472) | Code: [https://github.com/mit-han-lab/tinyengine](https://github.com/mit-han-lab/tinyengine)
* **Inspection Level:** Open-Access Paper, Architecture & Code Repository Verified
* **Research Question & Methodology:** Enables CNN fine-tuning under 256 KB SRAM via Quantization-Aware Scaling (QAS), evolutionary sparse layer/tensor updates, and compile-time autodiff code generation (*Tiny Training Engine*).
* **Dataset / Testbed / Hardware:** Visual Wake Words, Speech Commands, CIFAR-10 on **STM32F746** MCU (320 KB SRAM, 1 MB Flash).
* **Evaluation Method & Metrics:** Peak SRAM (KB), Flash (KB), per-iteration training latency (ms), Top-1 accuracy.
* **Reported / Methodological Limitations:** Assumes clean, fully labeled batches are provided during on-device training; does not address label scarcity, concept drift detection, or catastrophic forgetting over continuous streams.
* **Undergraduate Thesis Relevance:** Benchmark systems reference for memory-constrained MCU learning.

#### [7] Tiny Machine Learning for Concept Drift
* **Authors:** Simone Disabato, Manuel Roveri
* **Year & Venue:** 2024 (Early Access Dec 2022), *IEEE Transactions on Neural Networks and Learning Systems (TNNLS)*, Vol. 35, Issue 6, pp. 8470–8481
* **DOI / Verified URL:** [https://doi.org/10.1109/TNNLS.2022.3229897](https://doi.org/10.1109/TNNLS.2022.3229897)
* **Inspection Level:** Verified Abstract, Metadata & Algorithmic Summary
* **Research Question & Methodology:** Combines a frozen deep CNN feature extractor with an adaptive $k$-NN classifier and a hybrid passive/active change-detection module (Page-Hinkley / CUSUM) to adapt to concept drift on MCUs without backpropagation.
* **Dataset / Testbed / Hardware:** Streaming image/audio drift benchmarks on **STM32F7** and **Raspberry Pi**.
* **Evaluation Method & Metrics:** Post-drift accuracy recovery, adaptation delay, SRAM/Flash footprint, per-sample latency.
* **Reported / Methodological Limitations:** Relies on delayed ground-truth labels for active drift adaptation and assumes the frozen feature backbone remains discriminative under severe input sensor noise.
* **Undergraduate Thesis Relevance:** Ideal, low-complexity C/C++ baseline for a TinyML continual drift adaptation thesis on ESP32/STM32.

#### [8] TinyFedTL: Federated Transfer Learning on Ubiquitous Tiny IoT Devices
* **Authors:** Kavya Kopparapu, Eric Lin, John G. Breslin, Bharath Sudharsan
* **Year & Venue:** 2022, *IEEE PerCom Workshops 2022*, pp. 79–81
* **DOI / Verified URL:** [https://doi.org/10.1109/PerComWorkshops53856.2022.9767250](https://doi.org/10.1109/PerComWorkshops53856.2022.9767250)
* **Inspection Level:** Verified Abstract, Metadata & Implementation Summary
* **Research Question & Methodology:** Implements federated last-layer transfer learning in C/C++ on an **Arduino Nano 33 BLE Sense (nRF52840, 256 KB SRAM)**.
* **Dataset / Testbed / Hardware:** CIFAR-10 / TinyML benchmarks on nRF52840 MCU.
* **Evaluation Method & Metrics:** SRAM/Flash consumption, local epoch latency, communication overhead, IID convergence accuracy.
* **Reported / Methodological Limitations:** Tested on IID data without addressing severe non-IID device heterogeneity, intermittent wireless drop-outs, energy per round, or poisoning attacks.
* **Undergraduate Thesis Relevance:** Proves last-layer updates run easily on $\$10\text{--}\$25$ MCUs.

#### [9] What changes after deployment? A survey on On-device Learning in TinyML
* **Authors:** Massimo Pavan, Luca Pezzarossa, Fabrizio Pittorino, Manuel Roveri, Xenofon Fafoutis
* **Year & Venue:** 2026, *arXiv Preprint / ACM Computing Surveys submission*
* **DOI / Verified URL:** [https://doi.org/10.48550/arXiv.2605.31226](https://doi.org/10.48550/arXiv.2605.31226)
* **Inspection Level:** Open-Access Preprint Abstract, Taxonomy & Gap Synthesis Verified
* **Research Question & Methodology:** Surveys ~70 TinyML On-Device Learning (ODL) papers categorized by post-deployment shift regime: (1) Single-change domain shift, (2) Continuous concept drift, and (3) Continual class/task learning.
* **Dataset / Testbed / Hardware:** Meta-analysis across STM32, ESP32, nRF52, and GAP8 deployments.
* **Evaluation Method & Metrics:** Taxonomy of SRAM/Flash limits, supervision assumptions, energy measurement, and hardware verification.
* **Reported / Methodological Limitations (Gap Identified by Authors):** Over $80\%$ of ODL papers evaluate in Python simulators assuming $100\%$ ground-truth labels arrive online, ignoring unsupervised/label-scarce adaptation, physical sensor noise, and real MCU energy measurement.
* **Undergraduate Thesis Relevance:** Directly validates the novelty of label-efficient continual learning measured on real MCU hardware.

#### [10] Protean: An Energy-Efficient and Heterogeneous Platform for Adaptive and Hardware-Accelerated Battery-Free Computing
* **Authors:** Abu Bakar, Rishabh Goel, Jasper de Winkel, Jason Huang, Saad Ahmed, Bashima Islam, Przemysław Pawełczak, Kasım Sinan Yıldırım
* **Year & Venue:** 2022, *Proceedings of the 20th ACM Conference on Embedded Networked Sensor Systems (SenSys '22)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3560905.3568561](https://doi.org/10.1145/3560905.3568561)
* **Inspection Level:** Verified Abstract, Metadata & Platform Summary
* **Research Question & Methodology:** Designs a heterogeneous energy-harvesting platform (MSP430FR5994 + Ambiq Apollo4) with adaptive task scheduling to survive frequent power brownouts during intermittent TinyML workloads.
* **Dataset / Testbed / Hardware:** Protean custom PCB evaluated under RF and solar energy-harvesting traces.
* **Evaluation Method & Metrics:** Throughput, $\mu\text{J}$ per inference, checkpoint overhead.
* **Reported / Methodological Limitations:** Requires custom multi-MCU hardware rather than commodity single-SoC boards (ESP32/RP2040).
* **Undergraduate Thesis Relevance:** Motivates software-based early-exit/energy-adaptive inference scheduling on commodity dual-core MCUs.

#### [11] Fast-Inf: Ultra-Fast Embedded Intelligence on the Batteryless Edge
* **Authors:** Leonardo Lucio Custode, Pietro Farina, Eren Yildiz, Renan Beran Kilic, Kasım Sinan Yıldırım, Giovanni Iacca
* **Year & Venue:** 2024, *Proceedings of the 22nd ACM Conference on Embedded Networked Sensor Systems (SenSys '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3666025.3699335](https://doi.org/10.1145/3666025.3699335)
* **Inspection Level:** Verified Abstract, Metadata & Core Results
* **Research Question & Methodology:** Replaces deep neural networks on batteryless MCUs with ultra-fast decision-tree/LUT models that complete inference within a single capacitor cycle without non-volatile checkpointing.
* **Dataset / Testbed / Hardware:** Tabular/sensor benchmarks on MSP430 / Cortex-M MCUs.
* **Evaluation Method & Metrics:** Clock cycles, energy per inference ($\mu\text{J}$), memory (KB), accuracy vs. quantized DNNs.
* **Reported / Methodological Limitations:** Evaluated on static sensor tasks without online concept drift adaptation.
* **Undergraduate Thesis Relevance:** Demonstrates that C-compiled tree ensembles (`emlearn`/`Fast-Inf`) are orders of magnitude faster and greener than CNNs on MCUs.

#### [12] Security Analysis of Trust on the Controller in the Matter Protocol Specification
* **Authors:** Kumar Shashwat, Francis Hahn, Xinming Ou, Anoop Singhal
* **Year & Venue:** 2023, *2023 IEEE Conference on Communications and Network Security (CNS)*
* **DOI / Verified URL:** [https://doi.org/10.1109/CNS59707.2023.10288747](https://doi.org/10.1109/CNS59707.2023.10288747)
* **Inspection Level:** Verified Abstract, Metadata & Vulnerability Summary
* **Research Question & Methodology:** Analyzes mutual authentication during Matter 1.0 commissioning, showing that while devices prove Device Attestation Certificates (DAC) to controllers, controllers are not required to prove certification to devices.
* **Dataset / Testbed / Hardware:** Open-source Matter SDK (`connectedhomeip`) and commercial Matter devices.
* **Evaluation Method & Metrics:** Proof-of-concept unauthorized commissioning and fabric manipulation.
* **Reported / Methodological Limitations:** Specification-level trust analysis without network-level anomaly detection or end-device defense overhead measurements.
* **Undergraduate Thesis Relevance:** Shows how accessible the open-source `connectedhomeip` SDK is for Matter security experiments.

#### [13] Hidden and Lost Control: on Security Design Risks in IoT User-Facing Matter Controller
* **Authors:** Haoqiang Wang, Yiwei Fang, Yichen Liu, Ze Jin, Emma Delph, Xiaojiang Du, Qixu Liu, Luyi Xing
* **Year & Venue:** 2025, *Network and Distributed System Security (NDSS) Symposium 2025*
* **DOI / Verified URL:** [https://dx.doi.org/10.14722/ndss.2025.240266](https://dx.doi.org/10.14722/ndss.2025.240266)
* **Inspection Level:** Open-Access NDSS Abstract, Metadata & Vulnerability Taxonomy Verified
* **Research Question & Methodology:** Audits how commercial Matter controllers (Apple Home, Google Home, Alexa, SmartThings) handle multi-admin fabric sharing and privilege revocation, uncovering flaws allowing persistent stealthy access ("hidden control") and unrevokable state ("lost control").
* **Dataset / Testbed / Hardware:** Commercial Matter controllers + Matter SDK testbed.
* **Evaluation Method & Metrics:** Discovery and PoC verification of multi-admin security flaws and vendor disclosures.
* **Reported / Methodological Limitations:** Lacks an automated border-router or end-device fabric access-control monitor.
* **Undergraduate Thesis Relevance:** Directly motivates building a lightweight Matter fabric monitor on an ESP32/Raspberry Pi Thread Border Router.

#### [14] Things that Matter -- Identifying Interactions and IoT Device Types in Encrypted Matter Traffic
* **Authors:** Kristopher Alex Schlett, Béla Genge, Ioan Padurean, Savio Sciancalepore
* **Year & Venue:** 2026, *arXiv Preprint* (Disclosed to Connectivity Standards Alliance)
* **DOI / Verified URL:** [https://doi.org/10.48550/arXiv.2602.01932](https://doi.org/10.48550/arXiv.2602.01932)
* **Inspection Level:** Open-Access Preprint Abstract, Methodology & Empirical Results Verified
* **Research Question & Methodology:** Trains ML classifiers on encrypted Matter-over-Wi-Fi/Thread packet length, direction, and inter-arrival timing metadata to infer device types and user interactions.
* **Dataset / Testbed / Hardware:** Matter testbed encrypted PCAP traces under varying packet loss and network delay.
* **Evaluation Method & Metrics:** Device classification accuracy ($\ge 88\%$) and interaction identification accuracy ($>95\%$).
* **Reported / Methodological Limitations:** Demonstrates the privacy attack without implementing or benchmarking energy-constrained traffic padding/shaping defenses on actual Matter MCUs (ESP32-C6/H2).
* **Undergraduate Thesis Relevance:** Direct springboard for an undergraduate thesis implementing and benchmarking energy-aware traffic padding in `connectedhomeip`.

#### [15] From Temporary Access to Persistent Surveillance: Why Matter Matters in Smart Homes
* **Authors:** Nicolas Nino, Timothy Minning, Le Guan
* **Year & Venue:** 2026, *arXiv Preprint*
* **DOI / Verified URL:** [https://doi.org/10.48550/arXiv.2610.04141](https://doi.org/10.48550/arXiv.2610.04141)
* **Inspection Level:** Open-Access Preprint Abstract & PoC Methodology Verified
* **Research Question & Methodology:** Demonstrates that temporary physical access to Matter devices allows flash extraction of operational credentials and fabric keys to inject cloned surveillance nodes into a Matter fabric.
* **Dataset / Testbed / Hardware:** Matter SDK (`connectedhomeip`) on MCU dev boards and commercial Matter devices.
* **Evaluation Method & Metrics:** PoC credential extraction and replica node injection; qualitative proposal of 4 mitigations.
* **Reported / Methodological Limitations:** Proposed mitigations (two-way periodic re-attestation and network clone scanning) are not empirically benchmarked for memory, latency, or battery overhead on MCUs.
* **Undergraduate Thesis Relevance:** Immediate thesis opportunity to implement and benchmark continuous session-counter/timing clone detection in Matter.

#### [16] AI-Enhanced Resource Allocation for LPWAN-Based LoRaWAN (16a) & Fuzzware: Precise MMIO Modeling for Firmware Fuzzing (16b)
* **Authors:** (16a) Muhammad Ali Lodhi et al. (2025, *IEEE IoT Journal*, Vol. 12, Issue 14, pp. 28950–28963, DOI: [https://doi.org/10.1109/JIOT.2025.3568445](https://doi.org/10.1109/JIOT.2025.3568445)); (16b) Tobias Scharnowski et al. (2022, *USENIX Security '22*, pp. 1239–1256, URL: [https://www.usenix.org/conference/usenixsecurity22/presentation/scharnowski](https://www.usenix.org/conference/usenixsecurity22/presentation/scharnowski), Code: `https://github.com/fuzzware-fuzzer/fuzzware`).
* **Inspection Level:** Verified Abstracts, Metadata & Open-Source Artifacts
* **Summary & Limitations:** (16a) Uses TinyML on LoRaWAN nodes to allocate spreading factors (SF7–SF12), but ignores adversarial RF jamming/spoofing that forces SF12 battery-depletion ("Denial-of-Sleep"); (16b) Models ARM Cortex-M MMIO via symbolic execution for hardware-less firmware fuzzing, but struggles with DMA and stateful wireless interrupts on RISC-V/dual-core MCUs.

---

### 4.2 Domain 2 Source Log: HCI, Usable Security, Accessibility & Global South Computing (Papers [17]–[33])

#### [17] Explanations Can Reduce Overreliance on AI Systems During Decision-Making
* **Authors:** Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg, Michael S. Bernstein, Ranjay Krishna
* **Year & Venue:** 2023, *Proceedings of the ACM on Human-Computer Interaction (PACM HCI)*, Vol. 7, No. CSCW1, Article 129
* **DOI / Verified URL:** [https://doi.org/10.1145/3579605](https://doi.org/10.1145/3579605)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Summary
* **Research Question & Methodology:** Formulates a cognitive cost-benefit framework across 5 controlled experiments ($N=731$ crowdworkers) showing users verify AI advice only when verification cognitive effort is lower than perceived utility.
* **Dataset / Study Design:** 5 between-/within-subjects behavioral experiments on parameterized visual maze tasks with a simulated AI advisor.
* **Evaluation Method & Metrics:** Over-reliance rate (accepting wrong AI advice), complementary team accuracy, decision time, NASA-TLX / effort discounting.
* **Reported / Methodological Limitations:** Gamified maze task lacks domain ecological validity; monolingual US crowdworkers; single-turn decisions.
* **Undergraduate Thesis Relevance:** Core theoretical framework for designing low-friction bilingual verification UIs in Bangladesh.

#### [18] "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust
* **Authors:** Sunnie S. Y. Kim, Q. Vera Liao, Mihaela Vorvoreanu, Stephanie Ballard, Jennifer Wortman Vaughan
* **Year & Venue:** 2024, *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3630106.3658941](https://doi.org/10.1145/3630106.3658941)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Summary
* **Research Question & Methodology:** Pre-registered between-subjects study ($N=404$) testing first-person (*"I'm not sure, but..."*) vs. general uncertainty hedging vs. confident baseline in an LLM-infused medical search UI.
* **Evaluation Method & Metrics:** Agreement/over-reliance rate, external search verification frequency, accuracy, subjective trust.
* **Reported / Methodological Limitations:** Tested only English prose hedging with US crowdworkers; did not test cross-lingual verification UI affordances.
* **Undergraduate Thesis Relevance:** Direct baseline condition for a bilingual (Bangla/Banglish/English) LLM reliance study.

#### [19] Is Stack Overflow Obsolete? An Empirical Study of the Characteristics of ChatGPT Answers to Stack Overflow Questions
* **Authors:** Samia Kabir, David N. Udo-Imeh, Bonan Kou, Tianyi Zhang
* **Year & Venue:** 2024, *Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems (CHI '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3613904.3642596](https://doi.org/10.1145/3613904.3642596)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Findings
* **Research Question & Methodology:** Audits ChatGPT answers to 517 Stack Overflow questions and conducts a lab user study ($N=12$ programmers). Finds $52\%$ of ChatGPT answers contain misinformation, yet programmers overlook errors $39\%$ of the time due to authoritative, polite phrasing.
* **Reported / Methodological Limitations:** Small user sample ($N=12$); did not test UI interventions to counter the authority/politeness halo effect.
* **Undergraduate Thesis Relevance:** Proves that a rigorous artifact audit + focused lab study ($N=12\text{--}36$) is publishable at CHI.

#### [20] Do Users Write More Insecure Code with AI Assistants?
* **Authors:** Neil Perry, Megha Srivastava, Deepak Kumar, Dan Boneh
* **Year & Venue:** 2023, *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS '23)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3576915.3623157](https://doi.org/10.1145/3576915.3623157)
* **Inspection Level:** Open-Access Paper, Methodology & Findings Verified
* **Research Question & Methodology:** Controlled study ($N=47$: 33 with Codex AI assistant, 14 control) across 5 security-sensitive coding tasks (SQLi, crypto, path traversal). Developers with AI wrote significantly more insecure code while rating their code as *more secure*.
* **Reported / Methodological Limitations:** Evaluated older completion model on standalone backend prompts; did not examine front-end accessibility or dark-pattern vulnerabilities.
* **Undergraduate Thesis Relevance:** Methodological blueprint for developer-in-the-loop coding experiments.

#### [21] ScreenAudit: Detecting Screen Reader Accessibility Errors in Mobile Apps Using Large Language Models
* **Authors:** Mingyuan Zhong, Ruolin Chen, Xia Chen, James Fogarty, Jacob O. Wobbrock
* **Year & Venue:** 2025, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3706598.3713797](https://doi.org/10.1145/3706598.3713797) | Preprint: [https://arxiv.org/abs/2504.02110](https://arxiv.org/abs/2504.02110)
* **Inspection Level:** Open-Access Preprint & Metadata Verified
* **Research Question & Methodology:** Uses LLMs over mobile screen traversal transcripts and view hierarchies to detect contextual screen-reader errors, achieving $69.2\%$ coverage vs. $31.3\%$ for Google Accessibility Scanner across 14 screens validated by 6 experts.
* **Reported / Methodological Limitations:** Tested on only 14 English Android screens; fails to address mixed-script (Bangla + English) TTS collisions or localized mobile banking/e-government apps.
* **Undergraduate Thesis Relevance:** Directly extensible to auditing mixed-script Bangladeshi mobile apps.

#### [22] The Sky is the Limit: Understanding How Generative AI can Enhance Screen Reader Users' Experience with Productivity Applications
* **Authors:** Minoli Perera, Swamy Ananthanarayan, Cagatay Goncu, Kim Marriott
* **Year & Venue:** 2025, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3706598.3713634](https://doi.org/10.1145/3706598.3713634)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Summary
* **Research Question & Methodology:** Mixed-methods survey ($N=99$) and interviews ($N=16$) with screen-reader users identifying where GenAI helps vs. the critical bottleneck of **non-visual verification** (blind users cannot verify if AI broke visual formatting or hallucinated).
* **Undergraduate Thesis Relevance:** Motivates designing non-visual verification/diffing cues for screen-reader users.

#### [23] Enabling Uniform Computer Interaction Experience for Blind Users through Large Language Models
* **Authors:** Satwik Ram Kodandaram, Utku Uckun, Xiaojun Bi, I. V. Ramakrishnan, Vikas Ashok
* **Year & Venue:** 2024, *Proceedings of the 26th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3663548.3675605](https://doi.org/10.1145/3663548.3675605)
* **Inspection Level:** Verified Abstract, Metadata & Study Summary
* **Research Question & Methodology:** Builds *Savant*, an LLM assistive layer allowing blind users ($N=11$) to issue natural-language commands across complex GUI trees, reducing task completion time and keystrokes compared to JAWS/NVDA.
* **Undergraduate Thesis Relevance:** Demonstrates that $N=10\text{--}14$ target users paired with a working assistive prototype is standard for ASSETS.

#### [24] AccessGuru: Leveraging LLMs to Detect and Correct Web Accessibility Violations in HTML Code
* **Authors:** Nadeen Fathallah, Daniel Hernández, Steffen Staab
* **Year & Venue:** 2025, *Proceedings of the 27th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '25)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3663547.3746360](https://doi.org/10.1145/3663547.3746360) | Preprint: [https://arxiv.org/abs/2507.19549](https://arxiv.org/abs/2507.19549) | Code: `https://github.com/nadeenfathallah/AccessGuru`
* **Inspection Level:** Open-Access Preprint, Dataset & GitHub Repository Verified
* **Research Question & Methodology:** Curates >3,500 real-world web accessibility violations across 448 websites and uses taxonomy-driven LLM prompting + Axe-Playwright to repair syntactic, semantic, and layout violations (up to $84\%$ violation score reduction).
* **Reported / Methodological Limitations:** Purely automated benchmark with no developer-in-the-loop user study and English-only semantic context.
* **Undergraduate Thesis Relevance:** Provides open-source code and benchmark methodology for a developer-in-the-loop accessibility & dark-pattern repair thesis.

#### [25] Does ChatGPT Generate Accessible Code? Investigating Accessibility Challenges in LLM-Generated Source Code
* **Authors:** Wajdi Aljedaani, Abdulrahman Habib, Ahmed Aljohani, Marcelo Eler, Yunhe Feng
* **Year & Venue:** 2024, *Proceedings of the 21st International Web for All Conference (W4A '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3677846.3677854](https://doi.org/10.1145/3677846.3677854)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Findings
* **Research Question & Methodology:** Analyzes websites generated by $N=88$ developers using ChatGPT via WAVE and AChecker; finds **$84\%$ of generated sites contain WCAG violations**, and prompted ChatGPT repair resolves $70\%\text{--}73\%$ of static errors.
* **Reported / Methodological Limitations:** Relied solely on static checkers without studying real-time IDE guardrails or co-occurring deceptive dark patterns.
* **Undergraduate Thesis Relevance:** Key motivating evidence for auditing LLM-generated front-end code.

#### [26] Dark Patterns Meet GUI Agents: LLM Agent Susceptibility to Manipulative Interfaces and the Role of Human Oversight
* **Authors:** Jingyu Tang, Chaoran Chen, Jiawen Li, Zhiping Zhang, Bingcan Guo, Ibrahim Khalilov, Simret Araya Gebreegziabher, Bingsheng Yao, Dakuo Wang, Yanfang Ye, Tianshi Li, Ziang Xiao, Yaxing Yao, Toby Jia-Jun Li
* **Year & Venue:** 2025, *arXiv Preprint [cs.HC]*
* **DOI / Verified URL:** [https://doi.org/10.48550/arXiv.2509.10723](https://doi.org/10.48550/arXiv.2509.10723)
* **Inspection Level:** Open-Access Preprint Abstract, Methodology & Findings Verified
* **Research Question & Methodology:** Introduces the **DECEPTICON** benchmark (16 dark pattern types) and evaluates autonomous LLM GUI agents, human users, and human-AI oversight teams. Shows both agents and human supervisors fall into manipulative traps due to procedural blind spots and attentional tunneling.
* **Undergraduate Thesis Relevance:** Provides a 16-type dark pattern taxonomy and sandbox design for usable security / dark-pattern defense studies.

#### [27] Hidden Darkness in LLM-Generated Designs: Exploring Dark Patterns in Ecommerce Web Components Generated by LLMs
* **Authors:** Ziwei Chen, Jiawen Shen, Luna, Kristen Vaccaro
* **Year & Venue:** 2025, *arXiv Preprint [cs.HC]*
* **DOI / Verified URL:** [https://doi.org/10.48550/arXiv.2502.13499](https://doi.org/10.48550/arXiv.2502.13499)
* **Inspection Level:** Open-Access Preprint Abstract, Experimental Design & Findings Verified
* **Research Question & Methodology:** Audits 312 e-commerce HTML/CSS UI components generated by 4 LLM families (Claude, GPT, Gemini, CodeLlama) across 13 component types and 3 prompt framings. Finds **$>33\%$ of generated components contain deceptive dark patterns** (even under neutral prompts).
* **Reported / Methodological Limitations:** Static component audit without a developer user study testing whether programmers recognize and remove these dark patterns.
* **Undergraduate Thesis Relevance:** Direct foundation for a developer-in-the-loop study on detecting and remediating LLM-injected dark patterns and accessibility flaws.

#### [28] User Perceptions and Experiences of Targeted Ads on Social Media Platforms: Learning from Bangladesh and India
* **Authors:** Tanusree Sharma, Smirity Kaushik, Yaman Yu, Syed Ishtiaque Ahmed, Yang Wang
* **Year & Venue:** 2023, *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3544548.3581498](https://doi.org/10.1145/3544548.3581498)
* **Inspection Level:** Verified Abstract, Metadata & Thematic Findings
* **Research Question & Methodology:** Cross-country interview and survey study in Bangladesh and India examining folk theories of ad tracking, privacy harms, and vulnerability to fraudulent social-media shopping ads.
* **Undergraduate Thesis Relevance:** Grounds deceptive design and social-commerce fraud defenses specifically in the Bangladeshi context.

#### [29] Communicating Consequences: Visual Narratives, Abstraction, and Polysemy in Rural Bangladesh
* **Authors:** Sharifa Sultana, Syed Ishtiaque Ahmed, Jeffrey M. Rzeszotarski
* **Year & Venue:** 2023, *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3544548.3581149](https://doi.org/10.1145/3544548.3581149)
* **Inspection Level:** Verified Abstract, Metadata & Ethnographic Findings
* **Research Question & Methodology:** 10-month study ($N=54$) in rural Bangladesh showing why Western abstract risk icons and charts fail, and how concrete visual narratives communicate risk effectively.
* **Undergraduate Thesis Relevance:** Essential design justification for culturally grounded security/uncertainty warnings in Bangladesh.

#### [30] In-Between Visuals and Visible: The Impacts of Text-to-Image Generative AI Tools on Digital Image-making Practices in the Global South
* **Authors:** Nusrat Jahan Mim, Dipannita Nandi, Sadaf Sumyia Khan, Arundhuti Dey, Syed Ishtiaque Ahmed
* **Year & Venue:** 2024, *Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems (CHI '24)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3613904.3641951](https://doi.org/10.1145/3613904.3641951)
* **Inspection Level:** Verified Abstract, Metadata & Findings
* **Research Question & Methodology:** Qualitative study with Bangladeshi creative practitioners documenting cultural stereotyping and Bangla-to-English prompt translation friction in generative AI.
* **Undergraduate Thesis Relevance:** Demonstrates top-tier CHI interest in bilingual prompting friction and AI alignment in Bangladesh.

#### [31] Understanding the Perceptions and Practices of the Machine Learning Professionals in Bangladesh
* **Authors:** Afroza Nowshin, Shammi Akhter Shiba, Pratyasha Saha, Farig Sadeque, S M Taiabul Haque
* **Year & Venue:** 2024, *CSCW '24 Companion*
* **DOI / Verified URL:** [https://doi.org/10.1145/3678884.3681920](https://doi.org/10.1145/3678884.3681920)
* **Inspection Level:** Verified Abstract, Metadata & Findings
* **Research Question & Methodology:** Interviews with $N=15$ ML practitioners in Bangladesh highlighting dataset scarcity, ad-hoc annotation, and absence of formal privacy/fairness/accessibility auditing tools in local industry.
* **Undergraduate Thesis Relevance:** Confirms local developer practices and feasibility of recruiting Bangladeshi tech practitioners/students.

#### [32] How Social Media and Websites Shape the Future of E-commerce in Bangladesh: A Qualitative Study From Buyers' and Sellers' Perspectives
* **Authors:** Md. Asib Rahman, Bijoy Ahmed Saiem, Md. Shariful Islam Khan, Ishika Tarin, Tamanna Haque Nipa, A. B. M. Alim Al Islam
* **Year & Venue:** 2025, *ACM COMPASS '25* ([https://doi.org/10.1145/3715335.3735495](https://doi.org/10.1145/3715335.3735495)) & *ACM CHI '25 Extended Abstracts* ([https://doi.org/10.1145/3706599.3721209](https://doi.org/10.1145/3706599.3721209))
* **Inspection Level:** Verified Abstracts & Metadata
* **Research Question & Methodology:** Quantitative survey and qualitative interviews examining why Bangladeshi users prefer Facebook commerce (F-commerce) over formal websites and the resulting trust, UI complexity, and scam vulnerabilities.
* **Undergraduate Thesis Relevance:** Direct local evidence from Bangladeshi CSE researchers (BUET/BRACU) on e-commerce UI and trust challenges.

#### [33] BanglaTalk: Towards Real-Time Speech Assistance for Bengali Regional Dialects
* **Authors:** Jakir Hasan, Shubhashis Roy Dipta
* **Year & Venue:** 2025, *Proceedings of the Second Workshop on Bangla Language Processing (BLP-2025)*, ACL Anthology
* **DOI / Verified URL:** [https://aclanthology.org/](https://aclanthology.org/) (BLP-2025 Proceedings)
* **Inspection Level:** Verified Abstract & Empirical Metrics
* **Research Question & Methodology:** Fine-tunes `IndicWav2Vec` (*BRDialect*) on the `Ben10` dialect dataset and evaluates on `RegSpeech12` with RNNoise/Silero VAD, improving WER/CER by $12.4\%\text{--}34.0\%$.
* **Reported / Methodological Limitations:** Purely automated ASR evaluation with zero human-subject interaction or error-repair usability study.
* **Undergraduate Thesis Relevance:** Shows how recent Bangla NLP models lack human-centered HCI evaluation.

---

### 4.3 Domain 3 Source Log: Bioinformatics & Computational Biology (Papers [34]–[49])

#### [34] Data splitting to avoid information leakage with DataSAIL
* **Authors:** Roman Joeres, David B. Blumenthal, Olga V. Kalinina
* **Year & Venue:** 2025, *Nature Communications*, Vol. 16, Article 3337
* **DOI / Verified URL:** [https://doi.org/10.1038/s41467-025-58606-8](https://doi.org/10.1038/s41467-025-58606-8) | Code: [https://github.com/kalininalab/DataSAIL](https://github.com/kalininalab/DataSAIL)
* **Inspection Level:** Open-Access Paper, Methodology & GitHub Repository Verified
* **Research Question & Methodology:** Formulates similarity-aware train/test splitting for 1D biological sequences and 2D interaction matrices as a Binary Linear Program solved via Disciplined Quasi-Convex Programming over MMseqs2/CD-HIT/Mash similarity graphs.
* **Dataset:** MoleculeNet, LP-PDBBind, UniProt.
* **Reported / Methodological Limitations:** ILP solver runtime and memory scale poorly on massive all-vs-all matrices ($>10^4$ genomes) without pre-clustering heuristics; multi-label class balance trade-offs.
* **Undergraduate Thesis Relevance:** Turnkey open-source Python tool (`datasail`) for auditing sequence/genomic leakage in an undergraduate thesis.

#### [35] GraphPart: homology partitioning for biological sequence analysis
* **Authors:** Felix Teufel, Magnús Halldór Gíslason, José Juan Almagro Armenteros, Alexander Rosenberg Johansen, Ole Winther, Henrik Nielsen
* **Year & Venue:** 2023, *NAR Genomics and Bioinformatics*, Vol. 5, Issue 4, lqad088
* **DOI / Verified URL:** [https://doi.org/10.1093/nargab/lqad088](https://doi.org/10.1093/nargab/lqad088) | Code: [https://github.com/graph-part/graph-part](https://github.com/graph-part/graph-part)
* **Inspection Level:** Open-Access Paper & GitHub Repository Verified
* **Research Question & Methodology:** Partitions protein, DNA, and RNA datasets into $k$ folds guaranteeing zero cross-fold sequence identity above a cutoff (e.g., $30\%$ protein identity) while preserving class balance via restricted agglomerative clustering.
* **Dataset:** UniProt, TargetP/SignalP, Rfam.
* **Reported / Methodological Limitations:** Enforces a single static identity threshold rather than continuous phylogenetic tree distances; slow on whole bacterial genomes.
* **Undergraduate Thesis Relevance:** Essential tool for constructing leakage-free protein language model and AMR gene benchmarks on CPU.

#### [36] ALPAR: automated learning pipeline for antimicrobial resistance
* **Authors:** Alper Yurtseven, Roman Joeres, Olga V. Kalinina
* **Year & Venue:** 2026, *Bioinformatics*, Vol. 42, Issue 8, btag545
* **DOI / Verified URL:** [https://doi.org/10.1093/bioinformatics/btag545](https://doi.org/10.1093/bioinformatics/btag545) | Code: [https://github.com/kalininalab/ALPAR](https://github.com/kalininalab/ALPAR)
* **Inspection Level:** Open-Access Paper & GitHub Repository Verified
* **Research Question & Methodology:** End-to-end pipeline integrating Bakta/Prokka genome annotation, Phylogeny-Related Parallelism Score (PRPS) filtering, `DataSAIL` similarity splitting, and interpretable ML (RF, XGBoost, SVM) across 1,000 *E. coli* genomes and 16 species from `BV-BRC` and `CAMDA`.
* **Reported / Methodological Limitations:** Requires slow whole-genome assembly/annotation; performance drops under strict cross-lineage/cross-clade generalization.
* **Undergraduate Thesis Relevance:** State-of-the-art 2026 open-source AMR baseline runnable on a standard Linux workstation.

#### [37] Uncovering species- and drug-class-specific antimicrobial resistance mechanisms from large-scale whole-genome sequencing data using discordance analysis and machine learning
* **Authors:** Nyeong-Jin Cheon, Xuan Cuong Nguyen, Tatsuya Unno
* **Year & Venue:** 2026, *Briefings in Bioinformatics*, Vol. 27, Issue 4, bbag451
* **DOI / Verified URL:** [https://doi.org/10.1093/bib/bbag451](https://doi.org/10.1093/bib/bbag451)
* **Inspection Level:** Open-Access Abstract, Methodology & Results Summary Verified
* **Research Question & Methodology:** Resolves genotype–phenotype discordance across 20,296 bacterial genomes (5 WHO priority pathogens from NCBI/BV-BRC) by integrating 16 regulatory/contextual genomic features (promoter strength, RBS efficiency, codon adaptation index, mobile genetic element proximity) evaluated under phylogeny-blocked cross-validation.
* **Reported / Methodological Limitations:** Requires contiguous assemblies for regulatory extraction; cross-geographic transferability across continents remains challenging due to accessory genome divergence.
* **Undergraduate Thesis Relevance:** Demonstrates how adding biological regulatory context (promoters/CAI) to tabular ML improves clinical Very Major Error (VME) rates.

#### [38] Machine learning and phylogenetic analysis allow for predicting antibiotic resistance in M. tuberculosis
* **Authors:** Alper Yurtseven, Sofia Buyanova, Amay Ajaykumar Agrawal, Olga O. Bochkareva, Olga V. Kalinina
* **Year & Venue:** 2023, *BMC Microbiology*, Vol. 23, Article 404
* **DOI / Verified URL:** [https://doi.org/10.1186/s12866-023-03147-7](https://doi.org/10.1186/s12866-023-03147-7)
* **Inspection Level:** Open-Access Paper Verified
* **Research Question & Methodology:** Introduces the Phylogeny-Related Parallelism Score (PRPS) using ancestral state reconstruction on phylogenetic trees to filter out clonal passenger mutations before training ML classifiers on `BV-BRC` *M. tuberculosis* isolates across 13 drugs.
* **Reported / Methodological Limitations:** Validated on strictly clonal *M. tuberculosis*; plasmid-mediated horizontal gene transfer (HGT) in Gram-negative bacteria (*K. pneumoniae*, *E. coli*) complicates single-tree assumptions.
* **Undergraduate Thesis Relevance:** Provides the mathematical formulation of PRPS to test and extend on plasmid-rich Gram-negative pathogens.

#### [39] Prediction of antimicrobial resistance based on whole-genome sequencing and machine learning
* **Authors:** Yunxiao Ren, Trinad Chakraborty, Swapnil Doijad, Linda Falgenhauer, Jane Falgenhauer, Alexander Goesmann, Anne-Christin Hauschild, Oliver Schwengers, Dominik Heider
* **Year & Venue:** 2022, *Bioinformatics*, Vol. 38, Issue 2, pp. 325–334
* **DOI / Verified URL:** [https://doi.org/10.1093/bioinformatics/btab681](https://doi.org/10.1093/bioinformatics/btab681)
* **Inspection Level:** Open-Access Paper Verified
* **Research Question & Methodology:** Benchmarks label encoding, one-hot encoding, and Frequency Chaos Game Representation (FCGR) of SNP matrices across LR, SVM, RF, and CNNs on *E. coli* WGS data for 4 antibiotics.
* **Reported / Methodological Limitations:** Uses standard random 5-fold CV without phylogenetic or similarity blocking, inflating ROC-AUC via clonal leakage.
* **Undergraduate Thesis Relevance:** Classic baseline for demonstrating the accuracy drop between random CV and phylogeny-blocked CV.

#### [40] CARD 2023: expanded curation, support for machine learning, and resistome prediction at the Comprehensive Antibiotic Resistance Database
* **Authors:** Brian P. Alcock et al., Andrew G. McArthur
* **Year & Venue:** 2023, *Nucleic Acids Research*, Vol. 51, Issue D1, pp. D690–D699
* **DOI / Verified URL:** [https://doi.org/10.1093/nar/gkac920](https://doi.org/10.1093/nar/gkac920) | Portal: [https://card.mcmaster.ca/](https://card.mcmaster.ca/)
* **Inspection Level:** Open-Access Paper & Database Portal Verified
* **Summary & Relevance:** Gold-standard curated ontology (ARO), reference sequences (~5,000+ determinants), and Resistance Gene Identifier (`RGI`) software for mechanistic AMR baselines and metagenomic sketching.

#### [41] Introducing the Bacterial and Viral Bioinformatics Resource Center (BV-BRC): a resource combining PATRIC, IRD and ViPR
* **Authors:** Robert D. Olson et al., Rick L. Stevens
* **Year & Venue:** 2023, *Nucleic Acids Research*, Vol. 51, Issue D1, pp. D678–D689
* **DOI / Verified URL:** [https://doi.org/10.1093/nar/gkac1003](https://doi.org/10.1093/nar/gkac1003) | Portal: [https://www.bv-brc.org/](https://www.bv-brc.org/)
* **Inspection Level:** Open-Access Paper & FTP Data Portal Verified
* **Summary & Relevance:** Primary open repository of $>100,000$ bacterial genomes paired with laboratory AST phenotypes (SIR/MIC), isolation country, and year metadata (`ftp://ftp.bvbrc.org/`).

#### [42] ProteinGym: Large-Scale Benchmarks for Protein Fitness Prediction and Design
* **Authors:** Pascal Notin, Aaron W. Kollasch, Daniel Ritter, Lood van Niekerk, Steffanie Paul, Han Spinner, Nathan Rollins, Ada Shaw, Rose Orenbuch, Ruben Weitzman, Jonathan Frazer, Mafalda Dias, Dinko Franceschi, Yarin Gal, Debora S. Marks
* **Year & Venue:** 2023, *Advances in Neural Information Processing Systems (NeurIPS 2023 Datasets and Benchmarks Track)*
* **DOI / Verified URL:** [https://doi.org/10.52202/075280-2810](https://doi.org/10.52202/075280-2810) | Portal: [https://proteingym.org/](https://proteingym.org/) | GitHub: `https://github.com/OATML-Markslab/ProteinGym`
* **Inspection Level:** Open-Access Paper, Portal & GitHub Verified
* **Summary & Limitations:** Benchmarks >40 protein models across >250 Deep Mutational Scanning (DMS) assays (~2.7M variants) and clinical benchmarks under random, modulo, and contiguous position splits. Shows supervised models degrade sharply on contiguous splits.

#### [43] Evolutionary-scale prediction of atomic-level protein structure with a language model (ESM-2)
* **Authors:** Zeming Lin et al., Alexander Rives
* **Year & Venue:** 2023, *Science*, Vol. 379, Issue 6637, pp. 1123–1130
* **DOI / Verified URL:** [https://doi.org/10.1126/science.ade2574](https://doi.org/10.1126/science.ade2574) | GitHub: `https://github.com/facebookresearch/esm`
* **Inspection Level:** Verified Abstract, Metadata & Model Checkpoints (`facebook/esm2_*`)
* **Summary & Relevance:** Provides open-weights protein language models from 8M, 35M, 150M, and 650M parameters (runnable on a single free Colab GPU) up to 15B parameters.

#### [44] Fine-tuning protein language models boosts predictions across diverse tasks
* **Authors:** Robert Schmirler, Michael Heinzinger, Burkhard Rost
* **Year & Venue:** 2024, *Nature Communications*, Vol. 15, Article 7407
* **DOI / Verified URL:** [https://doi.org/10.1038/s41467-024-51844-2](https://doi.org/10.1038/s41467-024-51844-2) | Zenodo Code/Data: [https://doi.org/10.5281/zenodo.18180700](https://doi.org/10.5281/zenodo.18180700)
* **Inspection Level:** Open-Access Paper & Zenodo Archive Verified
* **Summary & Limitations:** Benchmarks LoRA fine-tuning of `ESM-2`, `ProtT5`, and `Ankh` across 8 protein tasks (`FLIP`, `NetSurfP`, `DeepLoc`), achieving up to $4.5\times$ speedup; leaves open QLoRA (4-bit/8-bit) and strict `GraphPart` homology-split sensitivity analysis.

#### [45] Democratizing protein language models with parameter-efficient fine-tuning
* **Authors:** Samuel Sledzieski, Meghana Kshirsagar, Minkyung Baek, Rahul Dodhia, Juan Lavista Ferres, Bonnie Berger
* **Year & Venue:** 2024, *Proceedings of the National Academy of Sciences (PNAS)*, Vol. 121, Issue 26, e2405840121
* **DOI / Verified URL:** [https://doi.org/10.1073/pnas.2405840121](https://doi.org/10.1073/pnas.2405840121)
* **Inspection Level:** Open-Access Paper Verified
* **Summary & Relevance:** Demonstrates that single-GPU LoRA adaptation of `ESM-2` matches or beats full fine-tuning on protein–protein interaction (`D-SCRIPT`) and quaternary symmetry prediction.

#### [46] Cracking the black box of deep sequence-based protein–protein interaction prediction
* **Authors:** Judith Bernett, David B. Blumenthal, Markus List
* **Year & Venue:** 2024, *Briefings in Bioinformatics*, Vol. 25, Issue 2, bbae076
* **DOI / Verified URL:** [https://doi.org/10.1093/bib/bbae076](https://doi.org/10.1093/bib/bbae076) | GitHub: `https://github.com/daisybio/data-leakage-ppi-prediction`
* **Inspection Level:** Open-Access Paper & GitHub Dataset Verified
* **Summary & Relevance:** Audits 7 deep PPI predictors, proving their $>95\%$ accuracy collapses to near-random chance on strict homology-free splits due to node-degree shortcut learning and sequence overlap.

#### [47] Rapid species-level metagenome profiling and containment estimation with sylph
* **Authors:** Jim Shaw, Yun William Yu
* **Year & Venue:** 2024, *Nature Biotechnology*, Vol. 42, pp. 1848–1857
* **DOI / Verified URL:** [https://doi.org/10.1038/s41587-024-02412-y](https://doi.org/10.1038/s41587-024-02412-y) | GitHub: `https://github.com/bluenote-1577/sylph`
* **Inspection Level:** Open-Access Paper & Rust Repository Verified
* **Summary & Limitations:** Uses FracMinHash sketching ($c=200$) and a zero-inflated Poisson model to profile species against `GTDB` (>85,000 genomes) in ~15 GB RAM and $>10\times$ faster than Kraken2. Struggles on short sequences ($<2\text{ kb}$ like `CARD` AMR genes) at default $c=200$ subsampling.

#### [48] Critical Assessment of Metagenome Interpretation: the second round of challenges (CAMI II)
* **Authors:** Fernando Meyer et al., Alice C. McHardy
* **Year & Venue:** 2022, *Nature Methods*, Vol. 19, Issue 4, pp. 429–440
* **DOI / Verified URL:** [https://doi.org/10.1038/s41592-022-01431-4](https://doi.org/10.1038/s41592-022-01431-4) | Data Portal: [https://data.cami-challenge.org/](https://data.cami-challenge.org/)
* **Inspection Level:** Open-Access Paper & Benchmark Portal Verified
* **Summary & Relevance:** Gold-standard ground-truth metagenomic datasets (Marine, Strain Madness, Clinical Pathogen) and `OPAL` evaluation framework showing high RAM demands ($>64\text{--}256\text{ GB}$) of traditional $k$-mer profilers.

#### [49] Zero-shot evaluation reveals limitations of single-cell foundation models
* **Authors:** Kasia Z. Kedzierska, Lorin Crawford, Ava P. Amini, Alex X. Lu
* **Year & Venue:** 2025, *Genome Biology*, Vol. 26, Article 101
* **DOI / Verified URL:** [https://doi.org/10.1186/s13059-025-03574-x](https://doi.org/10.1186/s13059-025-03574-x) | GitHub: `https://github.com/microsoft/zero-shot-scfoundation`
* **Inspection Level:** Open-Access Paper & GitHub Repository Verified
* **Summary & Relevance:** Shows that hyped single-cell foundation models (`scGPT`, `Geneformer`) often underperform simple classical baselines (`HVG + PCA`, `scVI`) on zero-shot batch integration and cell-type clustering.

---

### 4.4 Domain 4 Source Log: AI/ML Robustness, Efficiency, Calibration & Evaluation Reliability (Papers [50]–[58])

#### [50] How Does Quantization Affect Multilingual LLMs?
* **Authors:** Kelly Marchisio, Saurabh Dash, Hongyu Chen, Dennis Aumiller, Ahmet Üstün, Sara Hooker, Sebastian Ruder
* **Year & Venue:** 2024, *Findings of the Association for Computational Linguistics: EMNLP 2024*
* **DOI / Verified URL:** [https://arxiv.org/abs/2407.03211](https://arxiv.org/abs/2407.03211) | [https://aclanthology.org/2024.findings-emnlp.798/](https://aclanthology.org/2024.findings-emnlp.798/)
* **Inspection Level:** Open-Access Full Paper & Metrics Verified
* **Summary & Limitations:** Evaluates weight/activation PTQ (`NF4`, `INT8`, `GPTQ`, `AWQ`, `SmoothQuant`) across 23 languages on `Global-MMLU`, `MGSM`, `FLORES-200`, and human evaluation. Proves non-Latin scripts suffer disproportionate degradation and automatic discriminative metrics underestimate generative collapse. Leaves open script-balanced PTQ calibration and uncertainty/calibration (ECE) analysis.

#### [51] Evaluating Quantized Large Language Models
* **Authors:** Shiyao Li, Xuefei Ning, Luning Wang, Tengxuan Liu, Xiangsheng Shi, Shengen Yan, Guohao Dai, Huazhong Yang, Yu Wang
* **Year & Venue:** 2024, *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2402.18158](https://arxiv.org/abs/2402.18158) | Code: [https://github.com/ModelTC/llmc](https://github.com/ModelTC/llmc)
* **Inspection Level:** Open-Access Paper & `llmc` Toolkit Verified
* **Summary & Limitations:** Benchmarks PTQ methods across 11 LLM families, demonstrating that 4-bit quantization degrades self-calibration (ECE) and long-context retrieval even when perplexity appears unaffected; evaluated only in English.

#### [52] Detecting Hallucinations in Large Language Models Using Semantic Entropy
* **Authors:** Sebastian Farquhar, Jannik Kossen, Lorenz Kuhn, Yarin Gal
* **Year & Venue:** 2024, *Nature*, Vol. 630, pp. 625–630
* **DOI / Verified URL:** [https://doi.org/10.1038/s41586-024-07421-0](https://doi.org/10.1038/s41586-024-07421-0)
* **Inspection Level:** Verified Abstract, Methodology & Summary
* **Summary & Limitations:** Detects confabulations in free-form generation by sampling $M$ responses and clustering them into semantic equivalence classes via bidirectional NLI entailment (`TriviaQA`, `SQuAD`, `BioASQ`, `NQ-Open`). Requires $5\times\text{--}10\times$ inference compute and an English-centric NLI model.

#### [53] Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs
* **Authors:** Jannik Kossen, Jiatong Han, Muhammed Razzak, Lisa Schut, Shreshth Malik, Yarin Gal
* **Year & Venue:** 2024, *arXiv Preprint (Oxford OATML)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2406.15927](https://arxiv.org/abs/2406.15927) | Code: [https://github.com/OATML/semantic-entropy-probes](https://github.com/OATML/semantic-entropy-probes)
* **Inspection Level:** Open-Access Preprint & Code Repository Verified
* **Summary & Limitations:** Trains lightweight linear probes on single-pass LLM hidden states to predict semantic entropy with zero test-time sampling overhead. Evaluated only on FP16 English QA models; stability under 4-bit quantization and cross-lingual transfer is untested.

#### [54] A Survey of Confidence Estimation and Calibration in Large Language Models
* **Authors:** Jiahui Geng, Fengyu Cai, Yuxia Wang, Heinz Koeppl, Preslav Nakov, Iryna Gurevych
* **Year & Venue:** 2024, *Proceedings of NAACL 2024*, pp. 6577–6595
* **DOI / Verified URL:** [https://aclanthology.org/2024.naacl-long.366/](https://aclanthology.org/2024.naacl-long.366/) | [https://arxiv.org/abs/2311.08298](https://arxiv.org/abs/2311.08298)
* **Inspection Level:** Open-Access Paper Verified
* **Summary & Relevance:** Comprehensive taxonomy of verbalized confidence, logit calibration, semantic consistency, and hidden-state probes, plus ECE/Brier/AUARC metrics.

#### [55] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena
* **Authors:** Lianmin Zheng et al., Ion Stoica
* **Year & Venue:** 2023, *NeurIPS 2023 Datasets and Benchmarks Track*
* **DOI / Verified URL:** [https://arxiv.org/abs/2306.05685](https://arxiv.org/abs/2306.05685) | Code: [https://github.com/lm-sys/FastChat](https://github.com/lm-sys/FastChat)
* **Inspection Level:** Open-Access Paper & Dataset (`lmsys/mt_bench_human_judgments`) Verified
* **Summary & Relevance:** Establishes standard methodology for auditing position bias, verbosity bias, and self-enhancement bias in LLM judges.

#### [56] Are Large Language Model-based Evaluators the Solution to Scaling Up Multilingual Evaluation?
* **Authors:** Rishav Hada, Varun Gumma, Adrian de Wynter, Harshita Diddee, Mohamed Ahmed, Monojit Choudhury, Kalika Bali, Sunayana Sitaram
* **Year & Venue:** 2024, *Findings of the Association for Computational Linguistics: EACL 2024*, pp. 1051–1070
* **DOI / Verified URL:** [https://aclanthology.org/2024.findings-eacl.71/](https://aclanthology.org/2024.findings-eacl.71/) | Data: [https://github.com/microsoft/Multilingual-LLM-Eval](https://github.com/microsoft/Multilingual-LLM-Eval)
* **Inspection Level:** Open-Access Paper & Dataset Repository Verified
* **Summary & Limitations:** Compares LLM judge scores against 20,000 human judgments across 8 languages; exposes severe positivity bias and low human alignment in non-Latin/low-resource languages.

#### [57] Detecting Pretraining Data from Large Language Models (Min-K% Prob)
* **Authors:** Weijia Shi, Anirudh Ajith, Mengzhou Xia, Yangsibo Huang, Daogao Liu, Terra Blevins, Danqi Chen, Luke Zettlemoyer
* **Year & Venue:** 2024, *Twelfth International Conference on Learning Representations (ICLR 2024)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2310.16789](https://arxiv.org/abs/2310.16789) | Code: [https://github.com/swj0419/detect-pretrain-code](https://github.com/swj0419/detect-pretrain-code)
* **Inspection Level:** Open-Access Paper & Code Verified
* **Summary & Limitations:** Introduces `Min-K% Prob` (averaging log-probabilities of the lowest-$k\%$ probability tokens in a single forward pass) to detect pretraining contamination on `WikiMIA` and `BookMIA`. Vulnerable to semantic paraphrasing/translation.

#### [58] Time Travel in LLMs: Tracing Data Contamination in Large Language Models
* **Authors:** Shahriar Golchin, Mihai Surdeanu
* **Year & Venue:** 2024, *Twelfth International Conference on Learning Representations (ICLR 2024 Spotlight)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2308.08493](https://arxiv.org/abs/2308.08493) | Code: [https://github.com/shahriargolchin/time-travel-in-llms](https://github.com/shahriargolchin/time-travel-in-llms)
* **Inspection Level:** Open-Access Paper & Code Verified
* **Summary & Relevance:** Detects benchmark contamination by comparing completion overlap under metadata-guided vs. unguided prompts.

---

### 4.5 Domain 5 Source Log: Software Engineering, Program Analysis & Code Security (Papers [59]–[69])

#### [59] Vulnerability Detection with Code Language Models: How Far Are We? (PrimeVul)
* **Authors:** Yangruibo Ding, Yanjun Fu, Omniyyah Ibrahim, Chawin Sitawarin, Xinyun Chen, Basel Alomair, David Wagner, Baishakhi Ray, Yizheng Chen
* **Year & Venue:** 2025 (Preprint 2024), *IEEE/ACM 47th International Conference on Software Engineering (ICSE 2025)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2403.18624](https://arxiv.org/abs/2403.18624) | Dataset & Code: [https://github.com/DLVulDet/PrimeVul](https://github.com/DLVulDet/PrimeVul) | HuggingFace: `columbia-sec/PrimeVul`
* **Inspection Level:** Open-Access Paper, Metrics & HuggingFace Dataset Verified
* **Summary & Limitations:** Releases `PrimeVul` (6,968 vulnerable and 228,800 benign C/C++ functions across 755 projects) and introduces **Pair-wise Evaluation (`P-C`, `P-V`, `P-B`, `P-R`)** on vulnerable/patched commit pairs plus **VD-S** ($\text{FNR}$ at $\text{FPR} \le 0.5\%$). Proves SOTA code models achieve $<3\%\text{--}10\%$ `P-C` because they feed whole functions without isolating the patched program slice.

#### [60] DiverseVul: A New Vulnerable Source Code Dataset for Deep Learning Based Vulnerability Detection
* **Authors:** Yizheng Chen, Zhoujie Ding, Lamya Alowain, Xinyun Chen, David A. Wagner
* **Year & Venue:** 2023, *Proceedings of the 26th International Symposium on Research in Attacks, Intrusions and Defenses (RAID 2023)*, pp. 654–668
* **DOI / Verified URL:** [https://doi.org/10.1145/3607199.3607242](https://doi.org/10.1145/3607199.3607242) | Preprint: [https://arxiv.org/abs/2304.00409](https://arxiv.org/abs/2304.00409) | Data: `https://github.com/wagner-group/diversevul`
* **Inspection Level:** Open-Access Paper & Repository Verified
* **Summary & Relevance:** Evaluates 11 deep learning architectures across 797 projects and 150 CWEs, demonstrating severe out-of-distribution generalization collapse when moving from random splits to **project-disjoint splits**.

#### [61] An Empirical Study of Deep Learning Models for Vulnerability Detection
* **Authors:** Benjamin Steenhoek, Md Mahbubur Rahman, Richard Jiles, Wei Le
* **Year & Venue:** 2023, *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE 2023)*
* **DOI / Verified URL:** [https://doi.org/10.1109/ICSE48619.2023.00188](https://doi.org/10.1109/ICSE48619.2023.00188) | Preprint: [https://arxiv.org/abs/2212.08109](https://arxiv.org/abs/2212.08109)
* **Inspection Level:** Open-Access Paper Verified
* **Summary & Relevance:** Audits 9 SOTA DL vulnerability detectors (`Devign`, `ReVeal`, `LineVul`, `VulDeePecker`, etc.) using Integrated Gradients token attribution, proving models rely on spurious variable names and logging statements rather than causal bug lines.

#### [62] Data Quality for Software Vulnerability Datasets
* **Authors:** Roland Croft, M. Ali Babar, M. Mehdi Kholoosi
* **Year & Venue:** 2023, *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE 2023)*
* **DOI / Verified URL:** [https://doi.org/10.1109/ICSE48619.2023.00022](https://doi.org/10.1109/ICSE48619.2023.00022) | Preprint: [https://arxiv.org/abs/2212.05725](https://arxiv.org/abs/2212.05725) | Artifact: `https://github.com/rolandcroft/data_quality_svp`
* **Inspection Level:** Open-Access Paper & Artifact Verified
* **Summary & Relevance:** Demonstrates that $20\%\text{--}71\%$ of vulnerability labels in `Big-Vul`, `Devign`, and `D2A` are inaccurate and $17\%\text{--}99\%$ of samples in some splits are duplicated clones.

#### [63] LineVul: A Transformer-based Line-Level Vulnerability Prediction
* **Authors:** Michael Fu, Chakkrit Tantithamthavorn
* **Year & Venue:** 2022, *Proceedings of the 19th International Conference on Mining Software Repositories (MSR 2022)*
* **DOI / Verified URL:** [https://doi.org/10.1145/3524842.3528452](https://doi.org/10.1145/3524842.3528452) | Code: [https://github.com/awsm-research/LineVul](https://github.com/awsm-research/LineVul)
* **Inspection Level:** Verified Abstract, Metadata & Open-Source Repository
* **Summary & Relevance:** Standard 125M-parameter CodeBERT baseline for function- and line-level vulnerability prediction; fast to train on 1 GPU and ideal for demonstrating paired-commit failure modes.

#### [64] Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions
* **Authors:** Hammond Pearce, Baleegh Ahmad, Benjamin Tan, Brendan Dolan-Gavitt, Ramesh Karri
* **Year & Venue:** 2022, *2022 IEEE Symposium on Security and Privacy (IEEE S&P 2022)*
* **DOI / Verified URL:** [https://doi.org/10.1109/SP46214.2022.9833571](https://doi.org/10.1109/SP46214.2022.9833571) | Preprint: [https://arxiv.org/abs/2108.09293](https://arxiv.org/abs/2108.09293) | Scenarios: `https://zenodo.org/records/5225650`
* **Inspection Level:** Open-Access Paper & Zenodo Artifact Verified
* **Summary & Relevance:** Evaluates 1,689 programs generated across 89 MITRE Top-25 CWE scenarios via GitHub CodeQL, finding ~40% contain security vulnerabilities.

#### [65] SecurityEval Dataset: Mining Vulnerability Examples to Evaluate Machine Learning-Based Code Generation Techniques
* **Authors:** Mohammed Latif Siddiq, Joanna Cecilia da Silva Santos
* **Year & Venue:** 2022, *MSR4P&S 2022*
* **DOI / Verified URL:** [https://doi.org/10.1145/3549035.3561184](https://doi.org/10.1145/3549035.3561184) | Preprint: [https://arxiv.org/abs/2209.09333](https://arxiv.org/abs/2209.09333) | Dataset: `https://github.com/s2e-lab/SecurityEval`
* **Inspection Level:** Open-Access Paper & GitHub Dataset Verified
* **Summary & Limitations:** Curates 130 Python code generation prompts covering 75 CWEs evaluated via `Bandit` and `CodeQL`, but lacks executable unit test suites to verify functional correctness (`Pass@k`) alongside security.

#### [66] Purple Llama CyberSecEval: A Secure Coding Benchmark for Language Models
* **Authors:** Manish Bhatt et al., Joshua Saxe (Meta AI)
* **Year & Venue:** 2023, *arXiv Technical Report*
* **DOI / Verified URL:** [https://arxiv.org/abs/2312.04724](https://arxiv.org/abs/2312.04724) | Code & Data: `https://github.com/meta-llama/PurpleLlama/tree/main/CybersecurityBenchmarks`
* **Inspection Level:** Open-Access Paper & `Insecure Code Detector` Repository Verified
* **Summary & Relevance:** Benchmarks insecure code generation across 8 languages and 50 CWEs in autocomplete and instruct modes using fast AST/Weggli rules (`ICD`). Shows stronger coding models generate insecure code as often as weaker models.

#### [67] Understanding the Threats of Upstream Vulnerabilities to Downstream Projects in the Maven Ecosystem
* **Authors:** Yulun Wu, Zeliang Yu, Ming Wen, Qiang Li, Deqing Zou, Hai Jin
* **Year & Venue:** 2023, *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE 2023)*
* **DOI / Verified URL:** [https://doi.org/10.1109/ICSE48619.2023.00095](https://doi.org/10.1109/ICSE48619.2023.00095)
* **Inspection Level:** Verified Abstract, Metadata & Empirical Findings
* **Summary & Limitations:** Demonstrates via static call-graph analysis that only a small fraction of downstream projects declaring a vulnerable dependency actually call the vulnerable upstream method; static graphs still miss dynamic dispatch and path feasibility.

#### [68] Automated Program Repair in the Era of Large Pre-trained Language Models
* **Authors:** Chunqiu Steven Xia, Yuxiang Wei, Lingming Zhang
* **Year & Venue:** 2023, *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE 2023)*
* **DOI / Verified URL:** [https://doi.org/10.1109/ICSE48619.2023.00129](https://doi.org/10.1109/ICSE48619.2023.00129) | Preprint: [https://arxiv.org/abs/2210.14179](https://arxiv.org/abs/2210.14179)
* **Inspection Level:** Open-Access Paper Verified
* **Summary & Limitations:** Evaluates 9 code LLMs on `Defects4J`, `QuixBugs`, and `ManyBugs`, highlighting the **Patch Overfitting Problem** (plausible patches that pass existing unit tests while breaking semantics or security).

#### [69] SWE-bench: Can Language Models Resolve Real-World GitHub Issues?
* **Authors:** Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, Karthik R. Narasimhan
* **Year & Venue:** 2024, *Twelfth International Conference on Learning Representations (ICLR 2024 Oral)*
* **DOI / Verified URL:** [https://arxiv.org/abs/2310.06770](https://arxiv.org/abs/2310.06770) | Portal: [https://www.swebench.com/](https://www.swebench.com/) | HuggingFace: `princeton-nlp/SWE-bench_Lite`
* **Inspection Level:** Open-Access Paper, Portal & `SWE-bench_Lite` Dataset Verified
* **Summary & Relevance:** Evaluates repository-level patch generation across 2,294 real GitHub issues (`SWE-bench_Lite`: 300 self-contained tasks). Provides public pre-generated patch trajectories (`github.com/SWE-bench/experiments`) that can be audited for security regressions or patch overfitting on a standard machine.

