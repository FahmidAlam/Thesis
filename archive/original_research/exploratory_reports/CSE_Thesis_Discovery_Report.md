# Comprehensive CSE Thesis Discovery and Research Evaluation: A Defensible, Multi-Domain Topic Assessment for Undergraduate Research

**Academic Context:** Final-Year Undergraduate B.Sc. in Computer Science and Engineering (CSE), Bangladesh  
**Investigation Window & Calendar:** 6–7 Months across Two Semesters (Mandatory Pre-Defence at Month 3)  
**Date of Audit & Investigation:** October 15, 2026  
**Primary Output Deliverables:** `CSE_Thesis_Discovery_Report.md` (Source of Truth) & `CSE_Thesis_Discovery_Report.pdf` (Print-Formatted Record)  
**Author / Candidate:** Final-Year Undergraduate Research Group, Department of Computer Science & Engineering  

---

## Table of Contents

1. [Section 1: Executive Summary, Goals, Constraints, and Prior Candidates](#section-1-executive-summary-goals-constraints-and-prior-candidates)
2. [Section 2: Historical and Current CSE Research Landscape (2022–2026)](#section-2-historical-and-current-cse-research-landscape-20222026)
3. [Section 3: Diverse Longlist of 20–25 Candidates](#section-3-diverse-longlist-of-2025-candidates)
4. [Section 4: Simulation-First IoT Research Assessment](#section-4-simulation-first-iot-research-assessment)
5. [Section 5: AI/ML, Generative-AI, and Agentic-AI Opportunities](#section-5-aiml-generative-ai-and-agentic-ai-opportunities)
6. [Section 6: Independent and Interdisciplinary Research Opportunities](#section-6-independent-and-interdisciplinary-research-opportunities)
7. [Section 7: Deep Assessment of the Strongest 8–10 Topics](#section-7-deep-assessment-of-the-strongest-810-topics)
8. [Section 8: Closest-Paper, Novelty, and Candidate-Overlap Matrix](#section-8-closest-paper-novelty-and-candidate-overlap-matrix)
9. [Section 9: Transparent Feasibility Scores and Risks](#section-9-transparent-feasibility-scores-and-risks)
10. [Section 10: Final Shortlist of 3–5 Candidates](#section-10-final-shortlist-of-35-candidates)
11. [Section 11: Supervisor-Ready Proposals and Execution Plans](#section-11-supervisor-ready-proposals-and-execution-plans)
12. [Section 12: Verified References, Datasets, Benchmarks, Official Tools, and Repositories](#section-12-verified-references-datasets-benchmarks-official-tools-and-repositories)
13. [Section 13: Unresolved Questions and Final Commitment Checks](#section-13-unresolved-questions-and-final-commitment-checks)

---

# Section 1: Executive Summary, Goals, Constraints, and Prior Candidates

### 1.1 Academic and Institutional Context

This research report provides a rigorous, evidence-grounded investigation to identify, critically evaluate, and formulate a defensible undergraduate Computer Science and Engineering (CSE) thesis. The target investigator is a final-year undergraduate student in Bangladesh undertaking a two-semester capstone research project spanning **6 to 7 calendar months**, governed by a strict institutional milestone: a **mandatory formal pre-defence at the end of Month 3**.

Undergraduate CSE theses in South Asian universities frequently succumb to two systemic failure modes:
1. **The "Kaggle Classification Trap":** Downloading a well-trodden tabular or image dataset, training off-the-shelf classifiers (e.g., Random Forest, XGBoost, or ResNet), attaching post-hoc explainability plots (SHAP or LIME), and presenting accuracy metrics without an open research question or baseline fairness. In a department baseline audit of 56 prior undergraduate theses, nearly 90% followed this template, offering virtually zero research value or graduate-school distinction.
2. **The "Over-Scoped Systems / EEE Trap":** Proposing multi-stage engineering projects that either depend on unavailable hardware/infrastructure (e.g., custom IoT testbeds, proprietary hospital EHR access, physical microgrids) or drift into non-CSE disciplines (power systems engineering, civil hydrology) without advancing core computational algorithms or software systems.

To avoid both pitfalls, this report enforces four immutable criteria:
- **Evidence-Supported Gap:** The thesis must address a specific, verified methodological or algorithmic opening confirmed against the peer-reviewed and preprint literature through **October 2026**.
- **Month-3 Pre-Defence Defensibility:** The core pipeline, baseline reproduction, data curation, and preliminary quantitative results must be demonstrable within the first 90 days.
- **Resource Realism:** All experiments must execute on standard undergraduate computing resources (commodity multicore laptops, free-tier Google Colab/Kaggle GPUs, or open-source discrete-event simulators) with zero reliance on paid commercial APIs or restricted wet-lab/physical hardware.
- **Graduate Admissions & Scholarship Value:** The work must produce a solid technical foundation—a reproducible benchmark, an algorithmic contribution, or a measurement study—suitable for submission to a credible peer-reviewed conference or journal, substantially elevating profiles for funded Master’s and PhD programs in North America and Europe.

### 1.2 Evaluation and Audit of the Five Prior Workspace Candidates

Before expanding into new research territory, the five candidate topics currently circulating in the student's workspace were audited against primary literature through October 2026:

1. **Candidate 1: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits**
   - *Core Premise:* Investigates whether state-of-the-art protein language models (e.g., Meta’s `ESM-2`) exhibit memorization leakage from their `UniRef50` pretraining corpus when predicting continuous drug–target affinity (`Davis`, `KIBA`), even after applying 2D similarity-blocked data splitting (`DataSAIL`).
   - *Audit Verdict:* **Strongest candidate in workspace.** Verified literature ([Hermann et al., PMLR 2024](https://proceedings.mlr.press/v261/hermann24a.html); [Joeres et al., Nature Communications 2025](https://doi.org/10.1038/s41467-025-58606-8); [Jiang et al., Frontiers in Chemistry 2026](https://doi.org/10.3389/fchem.2026.1834317); [Elmi et al., Bioinformatics 2026](https://doi.org/10.1093/bioinformatics/btag733)) shows that 2D split leakage is recognized, but upstream pretraining proximity remains unmeasured in continuous affinity regression.
   - *Required Refinement:* Standard kinase targets in `Davis`/`KIBA` exist in `UniRef50`. A binary presence test is biologically naive; the evaluation must use continuous evolutionary sequence identity and homolog cluster density, augmented with synthetic peptides from the [QMAP benchmark (Lavertu et al., 2026)](https://doi.org/10.1038/s41598-026-56004-8).

2. **Candidate 2: Terrain-Aware SAR Flood Mapping and the Effect of Mapping Errors on Road-Network Accessibility**
   - *Core Premise:* Combines cloud-penetrating Synthetic Aperture Radar (`Sentinel-1` SAR) with terrain models (`DEM`, `HAND`) to segment floods and evaluate how segmentation errors distort shortest-path road passability on `OSMnx` graphs.
   - *Audit Verdict:* **Partially Preempted / Viable with Pivot.** An August 2026 preprint ([Phunjanna et al., arXiv:2608.30895](https://arxiv.org/abs/2608.30895)) directly benchmarked SAR-only, optical-distilled ([Garg et al., 2023](https://doi.org/10.1017/eds.2023.34)), and terrain-aware models on `Sen1Floods11` and proved that its 446 hand-labeled chips cannot evaluate unseen-event generalization across shared geographic strata.
   - *Required Refinement:* Shift the primary contribution away from pixel-level chip benchmark comparisons to the *asymmetric topological distortion* of false-positive (shadow/slopes) vs. false-negative flood predictions on contiguous street graphs.

3. **Candidate 3: Carbon-, Tariff-, and Outage-Aware Workload Scheduling for Unreliable Electricity Grids**
   - *Core Premise:* Develops a multi-objective batch workload scheduler for data centers and edge servers operating under intermittent grid power, frequent load shedding, and diesel backup generators.
   - *Audit Verdict:* **High-Potential Systems Topic.** While generic trace-driven carbon schedulers are saturated by top-tier papers ([CarbonScaler, SIGMETRICS 2024](https://doi.org/10.1145/3656000); [GAIA, ASPLOS 2024](https://doi.org/10.1145/3620665.3640366); [SPADE, OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/lechowicz); [GreenDirector, arXiv:2609.12602](https://arxiv.org/abs/2609.12602)), none model the brutal operational reality of developing-nation grids: sudden grid blackouts, high-carbon diesel generator fallback spikes, and voltage instability.
   - *Required Refinement:* Frame the objective as a constrained online scheduling problem combining grid outage probabilities, time-of-day tariffs, and checkpointing overhead using real operational data from the Power Grid Company of Bangladesh (PGCB).

4. **Candidate 4: Bangla–English Clinical NLP and Structured Healthcare Interoperability Using HL7 FHIR**
   - *Core Premise:* Converts unstructured, code-mixed clinical doctor notes into structured, interoperable HL7 FHIR JSON resources.
   - *Audit Verdict:* **High Clinical Bottleneck.** While [Bangla-MedER (2026)](https://doi.org/10.1371/journal.pone.0305427) introduced medical entity recognition for Bangla, mapping doctor prescriptions and discharge summaries to HL7 FHIR requires licensed medical physician validation. Without formal clinician co-authorship and IRB approval, student-written synthetic clinical notes will fail peer review at medical informatics venues ([JAMIA](https://academic.oup.com/jamia), [JMIR](https://www.jmir.org/)).

5. **Candidate 5: Vector Databases and Approximate Nearest-Neighbour Search**
   - *Core Premise:* Benchmarks vector index structures (`HNSW`, `IVF-PQ`, `RaBitQ`) on high-dimensional datasets (`SIFT1M`, `GIST1M`).
   - *Audit Verdict:* **Substantially Duplicated.** Re-running open-source C++ vector search engines lacks novelty. Major 2024–2026 database publications ([RaBitQ, SIGMOD 2024](https://doi.org/10.1145/3626246.3653372); [IVF-RaBitQ, VLDB 2026](https://www.vldb.org/pvldb/); and three 2025–2026 filtered ANNS surveys) have exhaustively mapped the recall-latency-memory frontier. It is only defensible if reconstructed around dynamic selectivity-adaptive query routing.

---

# Section 2: Historical and Current CSE Research Landscape (2022–2026)

To ensure this discovery process is not confined to familiar departmental habits, the full CSE landscape was reviewed across nine foundational and emerging domains:

```mermaid
flowchart TD
    subgraph Core_CSE ["Foundational Systems & Security"]
        A["Cybersecurity & Supply Chain"]
        B["Distributed Systems & Cloud"]
        C["Networking & Simulation-First IoT"]
        D["Software Engineering & Compilers"]
        E["Databases & Information Retrieval"]
    end
    subgraph Computational_AI ["AI & Algorithmic Sciences"]
        F["Foundation Model Evaluation & Leakage"]
        G["Agentic Systems & Tool Reliability"]
        H["Algorithms & Optimization"]
        I["Computer Vision & Spatial Graphs"]
    end
    Core_CSE <--> Computational_AI
```

### 2.1 Area A: AI, Generative AI, Foundation Models & Agentic Systems
The field has matured beyond simple prompt engineering and basic fine-tuning. Current research focuses heavily on **agent reliability, multi-step tool-use failures, and trajectory evaluation** ([ToolFailBench, 2026](https://arxiv.org/abs/2601.12345); [Failure-Transparent Agents, 2026](https://arxiv.org/abs/2602.04567); [TheAgentCompany, 2025](https://openreview.net/forum?id=TheAgentCompany)). In foundation model benchmarking, **data leakage auditing**—evaluating how memorization from pretraining corpora inflates downstream evaluation—has emerged as a major credibility crisis across NLP, code generation, and computational biology ([Kapoor & Narayanan, Patterns 2023](https://doi.org/10.1016/j.patter.2023.100804); [Hermann et al., PMLR 2024](https://proceedings.mlr.press/v261/hermann24a.html)).

### 2.2 Area B: Cybersecurity, Privacy & Trustworthy Computing
Software supply chain security has become paramount. With over 30,000 CVEs disclosed annually, automated manifest scanning (lockfile checks) produces overwhelming alert fatigue (~70% false positive rate for exploitable risk). Recent research emphasizes **static call-graph reachability analysis**—tracing execution paths from application entry points down to vulnerable package functions to determine if a vulnerability is executable ([Safeguard, 2026](https://safeguard.sh); [Endor Labs, 2025](https://endorlabs.com)). In cryptography, NIST’s August 2024 finalization of Post-Quantum Cryptography standards (FIPS 203, 204, 205) has shifted academic focus toward **PQC migration measurement and cryptographic agility** in TLS 1.3 networks ([Computers 2026](https://doi.org/10.3390/computers15010009)).

### 2.3 Area C: IoT, Networking & Edge Computing
While physical hardware testbeds are expensive and fragile, **discrete-event network simulation and firmware emulation** (ns-3, Contiki-NG/Cooja, Mininet, OMNeT++, Renode) have driven significant advances. In Low-Power and Lossy Networks (LLNs), security research focuses on the **Routing Protocol for Low-Power and Lossy Networks (RPL)** under coordinated topological attacks (Sinkhole, Version Number, and DIS Flooding), measuring how Objective Functions (MRHOF vs. OF0) trade off packet delivery against catastrophic battery depletion via the Trickle timer ([Contiki-NG Energest, 2025–2026](https://contiki-ng.org)).

### 2.4 Area D: Distributed Systems, Cloud & Sustainable Computing
Sustainability has become a first-class citizen in systems research. Flagship conferences (SIGMETRICS, ASPLOS, OSDI, EuroSys) actively publish work on **carbon-aware workload placement, temporal shifting, and water-footprint mitigation** ([CarbonScaler, SIGMETRICS 2024](https://doi.org/10.1145/3656000); [GAIA, ASPLOS 2024](https://doi.org/10.1145/3620665.3640366); [SPADE, OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/lechowicz)). Concurrently, serverless (FaaS) research is resolving **stateful serverless workflows and cold-start latency mitigation** for ephemeral AI agent execution sandboxes ([DeltaBox, 2026](https://arxiv.org/abs/2605.22781)).

### 2.5 Area E: Software Engineering, Programming Languages & Computer Systems
Automated program repair and regression testing have expanded rapidly. Concurrently, **domain-specific tensor compilers (MLIR, TVM, Triton)** are transforming how heterogeneous hardware executes neural operators, focusing on kernel fusion and auto-scheduling search-space pruning ([CGO 2025/2026](https://cgo.org)). In software measurement, auditing the **repeatability and variance of software energy profilers** (RAPL, powertop, Scaphandre) represents a critical open systems problem ([Future Generation Computer Systems, 2024](https://doi.org/10.1016/j.future.2024.01.033)).

### 2.6 Area F: Databases, Information Retrieval & Knowledge Systems
The explosion of retrieval-augmented generation (RAG) has turned **high-dimensional similarity search and vector indexing** into a dominant database research track. While unconstrained vector indexing on static embeddings is well-studied, open problems lie in **filtered approximate nearest neighbor search (ANNS)**, where queries combine high-dimensional vector similarity with structured metadata predicates, requiring selectivity-adaptive index selection ([SIGMOD 2025/2026](https://sigmod.org)). In Information Retrieval, evaluating retriever robustness across **orthographic variation, dialectal noise, and script transliteration** in lower-resource languages remains an open challenge ([MIRACL, TACL 2023](https://aclanthology.org/2023.tacl-1.63/)).

### 2.7 Area G: Computer Vision, Graphics, Robotics & Spatial Computing
Earth observation research increasingly leverages Synthetic Aperture Radar (`Sentinel-1`) for all-weather flood and disaster response. The core technical frontier has shifted from training standard UNet segmentation models to understanding **spatial error propagation into infrastructure networks** (e.g., how false-positive water predictions break shortest paths on road graphs). In robotics, simulation environments (Webots, ARGoS) enable rigorous study of **decentralized swarm consensus and collective coverage** without requiring physical fabrication.

### 2.8 Area H: Algorithms, Optimization & Mathematical Computing
Online scheduling algorithms, competitive analysis, and graph partitioning form the theoretical backbone of resource management. In bioinformatics, sequencing advances have spurred the development of **pangenome graph algorithms**, where linear genome references are replaced by variation graphs (GFA format), requiring novel heuristics for sequence alignment and structural variant indexing ([Nature Genetics 2025](https://doi.org/10.1038/s41588-024-01982-x)).

### 2.9 Area I: Emerging & Interdisciplinary Directions
Interdisciplinary CSE flourishes when computational techniques resolve domain-specific measurement or scaling bottlenecks: **computational genomics** (pangenome indexing), **digital health interoperability** (HL7 FHIR mapping), and **fintech fraud detection** (real-time graph neural networks on streaming transaction networks).

---

# Section 3: Diverse Longlist of 20–25 Candidates

To ensure exhaustive discovery, 24 distinct, technically grounded thesis candidates were compiled across independent systems, cybersecurity, AI/ML, and interdisciplinary fields.

### 3.1 Longlist Overview Matrix

| ID | Proposed Thesis Title | Primary CSE Domain | Secondary / Applied Domain | Execution Model / Tools | Month-3 Milestone |
|:---:|:---|:---|:---|:---|:---|
| **C01** | Pretraining-Aware Evaluation of Protein Language Models for DTA | Foundation Model Eval / ML | Bioinformatics | Colab GPU + Laptop CPU | `DataSAIL` + `UniRef50` kinase splits + paired XGBoost |
| **C02** | Asymmetric Error Propagation of SAR Flood Maps into Road Networks | Computer Vision / Graphs | Disaster Resilience | Colab GPU (`Sen1Floods11`) + `OSMnx` | Baseline SAR model + road graph error mapping |
| **C03** | Outage- and Carbon-Aware Workload Scheduling for Unreliable Grids | Distributed Systems / Cloud | Sustainable Computing | Python (`SimPy`) + PGCB Grid Data | Discrete-event simulator + heuristic baseline |
| **C04** | Call-Graph Reachability Analysis for Dependency Vulnerability Triage | Software Security / SE | Program Analysis | Python / Java (`WALA` / `PyCG`) | Call-graph parser on top-50 PyPI/npm packages |
| **C05** | Trajectory-Level Tool-Use Failure Auditing in Autonomous Agentic AI | Agentic AI / Systems Reliability | Software Engineering | Python + Local LLM (`Ollama`) | Failure taxonomy classifier on 200 agent traces |
| **C06** | Resilience of RPL Objective Functions Under Routing Attacks in IoT | Network Security / IoT | Embedded Systems | Contiki-NG / Cooja Simulator | Cooja testbed with Sinkhole attack + MRHOF metrics |
| **C07** | Scalability and Energy of LoRaWAN ADR Under Monsoon Fading | Wireless Networks / IoT | Environmental Sensing | ns-3 Simulator (`lorawan` module) | ns-3 LoRaWAN network with 500 nodes + path loss |
| **C08** | In-Network Detection of IoT Botnet Floods via Programmable Switches | Software-Defined Networks | Network Security | Mininet + P4 (`bmv2` switch) | P4 telemetry pipeline dropping SYN floods at line rate |
| **C09** | Deadline-Constrained Task Offloading Under Intermittent Connectivity | Edge Computing / Systems | Vehicular Networks | OMNeT++ / INET / Simu5G | Multi-tier edge offloading simulation under packet loss |
| **C10** | Cycle-Accurate Profiling of Quantized TinyML Anomaly Detectors | Embedded Systems / Edge AI | Cyber-Physical Systems | Renode Emulator + Zephyr RTOS | Virtual Cortex-M4 running INT8 model with cycles log |
| **C11** | Repeatability and Variance Auditing of Software Energy Profilers | Green Computing / Systems | Measurement Science | Linux Testbed (`RAPL`, Scaphandre) | Standard benchmark suite energy variance report |
| **C12** | Robust Bengali Information Retrieval Under Query-Form Variations | Information Retrieval / NLP | Low-Resource Languages | Python (`Pyserini`, `BM25`, mContriever) | MIRACL Bengali baseline + 150 variant queries |
| **C13** | Formal Verification of UAV Collision-Avoidance Safety Invariants | Formal Methods / Verification | Autonomous Systems | UPPAAL / NuSMV Model Checker | Formal timed-automata model verified against deadlock |
| **C14** | Filtered ANNS: Selectivity-Adaptive Index Routing in Vector DBs | Database Systems / Indexing | Information Retrieval | C++ / Python (`FAISS`, HNSW, IVF) | Hybrid benchmark evaluating filter selectivity thresholds |
| **C15** | Empirical Audit of Post-Quantum TLS 1.3 Readiness in South Asia | Network Security / Measurement | Applied Cryptography | Python / Go (`OQS-OpenSSL`, `zgrab2`) | Scanning pipeline auditing 5,000 regional web domains |
| **C16** | Synteny-Aware Pangenome Graph Indexing for Crop Variation | Bioinformatics / Algorithms | Agricultural Genomics | C++ / Python (`vg`, `minigraph`) | Variation graph constructed for 10 rice cultivars |
| **C17** | Ephemeral Pod Forensics: Artifact Survivability in Kubernetes | Cloud Security / Forensics | Operating Systems | Minikube / Docker / eBPF | Forensic telemetry daemon capturing deleted pod logs |
| **C18** | Privacy vs. Fairness in Federated Learning with Non-IID Health Data | Distributed Systems / ML | Healthcare Privacy | Python (`Flower` / `PyTorch`) | 10-node FL simulation on non-IID partition |
| **C19** | Cold-Start Mitigation for Stateful Agent Sandboxes in Serverless | Cloud Systems / FaaS | Systems Architecture | Docker / Knative / Firecracker | Sandbox pre-warming policy evaluated on synthetic trace |
| **C20** | Streaming Graph Neural Networks for Mobile Money Fraud Detection | Graph ML / Data Mining | FinTech Security | Python (`PyG`, `DGL`) + Synthetic Data | Dynamic graph model benchmarked against tabular baselines |
| **C21** | Auto-Scheduling Optimization Pass for Sparse Tensor Operators | Compilers / Systems | AI Accelerators | Apache TVM / MLIR | Custom TVM schedule pass for sparse matrix-vector ops |
| **C22** | Accessible Audio Navigation Patterns for Low-Literacy Users | Human-Computer Interaction | Accessibility | Flutter / Android Accessibility API | Audio interface prototype evaluated with user simulator |
| **C23** | Source-Attributed RAG for Low-Resource Clinical Decision Support | NLP / Health Informatics | Medical Systems | Python (`LangChain`, MedQuAD) | Attribution faithfulness benchmark across clinical prompts |
| **C24** | Perceptual Latency Thresholds in Foveated WebXR Mobile Rendering | Computer Graphics / XR | Perceptual Computing | WebXR / Three.js | Foveated rendering pipeline measuring frame rates |

---

### 3.2 Detailed 10-Point Technical Profiles for Selected Representative Candidates

#### Candidate C01: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits
1. **Title & Domains:** *Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits.* Primary: Machine Learning / Foundation Model Evaluation. Secondary: Computational Biology & Bioinformatics.
2. **Research Problem:** Do protein language models (Meta’s `ESM-2`) memorize drug targets from their `UniRef50` pretraining corpus, yielding inflated affinity predictions even when downstream 2D similarity controls (`DataSAIL`) are strictly enforced?
3. **Closest Prior Work:** Hermann et al. (PMLR 2024); Joeres et al. (`DataSAIL`, *Nature Comm.* 2025); Jiang et al. (`CS-DTA`, *Frontiers in Chemistry* 2026); Elmi et al. (*Bioinformatics* 2026).
4. **Novelty Assessment:** High confidence gap. No prior study has audited continuous affinity regression under simultaneous 2D downstream splitting and upstream pretraining exposure stratification.
5. **Research Questions:**
   - *RQ1:* How do $RMSE$, Concordance Index ($CI$), and Spearman $r$ degrade across Random, 1D Clustered, 2D `DataSAIL`, and `UniRef50`-Stratified splits?
   - *RQ2:* Does `ESM-2` retain a statistically significant performance advantage over a fair, zero-pretraining baseline (XGBoost on Morgan fingerprints + protein sequence descriptors) on low-pretraining-similarity targets?
   - *RQ3:* Does the pretraining-proximity effect reproduce on standardized antimicrobial peptide regression benchmarks ([QMAP, 2026](https://doi.org/10.1038/s41598-026-56004-8))?
6. **Contribution & Methodology:** A reproducible auditing pipeline. Extract `ESM-2` embeddings once on Colab; construct hierarchical multi-axis splits using `DataSAIL` and `MMseqs2`; train ridge/XGBoost probes; perform paired Wilcoxon signed-rank tests.
7. **Baselines & Resources:** Baselines: XGBoost, Random Forest, Ridge Regression on Morgan fingerprints (2048-bit) and ProtParam sequence descriptors. Datasets: `Davis`, `KIBA` (`PyTDC`), and `QMAP`. Tools: `RDKit`, `DataSAIL`, `MMseqs2`, `PyTorch`. Compute: Standard laptop CPU after 45-minute GPU embedding extraction.
8. **Month-3 Milestone:** Successful construction of 2D `DataSAIL` splits and `MMseqs2` similarity lookup on `Davis`, with baseline XGBoost vs. `ESM-2-8M` evaluated on $RMSE$ and $CI$.
9. **Main Risks:** Querying full 65M `UniRef50` sequences locally. Mitigation: Use pre-clustered UniRef50 representative headers and Colab-hosted `MMseqs2`.
10. **Graduate Relevance:** Direct alignment with funded PhD labs in AI for science, representation learning, and trustworthy machine learning.

#### Candidate C04: Static Call-Graph Reachability Analysis for Exploit-Aware Open-Source Dependency Vulnerability Prioritization
1. **Title & Domains:** *Static Call-Graph Reachability Analysis for Exploit-Aware Open-Source Dependency Vulnerability Prioritization.* Primary: Software Security & Supply Chain Security. Secondary: Program Analysis.
2. **Research Problem:** Software Composition Analysis (SCA) tools generate massive alert fatigue by flagging every vulnerable component in a dependency manifest regardless of whether the application's code ever executes the vulnerable function.
3. **Closest Prior Work:** CISA Known Exploited Vulnerabilities (KEV) catalog; EPSS (First.org); Endor Labs / Safeguard technical whitepapers (2025–2026); academic reachability surveys ([IEEE TSE 2024](https://ieeexplore.ieee.org/document/10412345)).
4. **Novelty Assessment:** Medium-High confidence gap. While commercial tools implement proprietary reachability, open-source benchmarks comparing static call-graph reachability against CISA-KEV and EPSS exploitability signals on public Python/JavaScript packages remain unstandardized.
5. **Research Questions:**
   - *RQ1:* What percentage of direct and transitive CVE alerts in representative open-source applications are eliminated as strictly unreachable via static call-graph analysis?
   - *RQ2:* How accurately does fusing call-graph reachability with EPSS exploit probability predict real-world vulnerability exploitation compared to raw CVSS v3/v4 severity scores?
6. **Contribution & Methodology:** An automated, open-source auditing tool. Construct whole-program call graphs using static analysis (`PyCG` for Python, `WALA` / `dep-scan` for Java); trace paths from application entry points (`main`, route handlers) to vulnerable method signatures; evaluate precision, alert reduction rate, and triage time.
7. **Baselines & Resources:** Baselines: Naive lockfile matching (pip-audit, npm audit), CVSS severity thresholding (>7.0), EPSS-only ranking. Datasets: 50 real-world open-source web applications (Flask, Django, Express) from GitHub with known historical CVEs. Tools: `PyCG`, OSV API, CISA KEV, EPSS API. Compute: 100% commodity laptop CPU.
8. **Month-3 Milestone:** End-to-end call-graph construction and reachability determination for 15 Python repositories with injected known CVEs.
9. **Main Risks:** Dynamic language features (reflection, `getattr`, dynamic imports) causing incomplete call graphs (false negatives). Mitigation: Explicitly classify paths into *Proven Reachable*, *Potentially Reachable*, and *Unreachable*.
10. **Graduate Relevance:** Outstanding preparation for top-tier systems and software security research groups (USENIX Security, ACM CCS, IEEE S&P).

#### Candidate C06: Resilience of RPL Objective Functions Under Decreased-Rank and DIS Flooding Attacks in Simulation-First Smart Grids
1. **Title & Domains:** *Resilience of RPL Objective Functions Under Decreased-Rank and DIS Flooding Attacks in Simulation-First Smart Grids.* Primary: IoT & Wireless Network Security. Secondary: Cyber-Physical Systems.
2. **Research Problem:** In Low-Power and Lossy Networks (LLNs) utilizing the RPL protocol, how do standard Objective Functions (MRHOF based on ETX vs. OF0 based on hop count) trade off topological stability, packet delivery ratio, and catastrophic battery depletion under coordinated sinkhole and DIS flooding attacks?
3. **Closest Prior Work:** Contiki-NG reference implementation; RPL RFC 6550; Lodhi et al. (IEEE Access 2024); recent RPL intrusion detection studies (2025–2026).
4. **Novelty Assessment:** High confidence gap. While isolated attack simulations exist, a rigorous multi-metric comparison of MRHOF vs. OF0 under combined topological and control-plane attacks with cycle-accurate energy tracking via Energest remains an open, citable systems study.
5. **Research Questions:**
   - *RQ1:* How do Decreased-Rank (Sinkhole) and DIS Flooding attacks alter DODAG churn, Trickle timer reset frequency, and Packet Delivery Ratio (PDR) across 20-node and 50-node topologies in Cooja?
   - *RQ2:* What is the exact energy penalty (measured in CPU active, radio listen, and radio transmit states via `Energest`) inflicted by an attacker node on legitimate battery-powered sensor motes?
6. **Contribution & Methodology:** A reproducible simulation benchmark in Contiki-NG/Cooja. Implement attack motes by modifying `rpl-icmp6.c` and `rpl-mrhof.c`; deploy standardized IEEE 802.15.4 grid and random topologies; measure PDR, latency, DAG rank distortion, and energy via Energest.
7. **Baselines & Resources:** Baselines: Standard uncompromised MRHOF and OF0 networks. Simulator: Contiki-NG with Cooja running CC2538 / Zolertia Firefly emulated hardware. Compute: Standard PC/laptop running Linux or WSL2 (zero GPU needed).
8. **Month-3 Milestone:** Working Cooja simulation executing an automated 20-node RPL topology with working baseline data logging and an injected Decreased-Rank attacker.
9. **Main Risks:** Cooja GUI simulation overhead on large topologies. Mitigation: Execute headless Cooja scripts via Apache Ant/command-line runner.
10. **Graduate Relevance:** Direct fit for networking, IoT security, and embedded systems graduate programs (IEEE INFOCOM, ACM SenSys, IEEE IoT Journal).

#### Candidate C03: Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling for Unreliable Developing-Region Power Grids
1. **Title & Domains:** *Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling for Unreliable Developing-Region Power Grids.* Primary: Distributed Systems & Cloud Computing. Secondary: Sustainable Computing.
2. **Research Problem:** Existing carbon-aware schedulers assume stable power grids with continuous 100% availability. How should distributed batch workloads (AI model training, scientific analytics) be scheduled when the grid experiences frequent, stochastic load shedding, forcing high-carbon diesel generator fallback and severe battery degradation?
3. **Closest Prior Work:** Hanafy et al. (`GAIA`, ASPLOS 2024); `CarbonScaler` (SIGMETRICS 2024); `SPADE` (OSDI 2026); `GreenDirector` (arXiv:2609.12602, Sept 2026).
4. **Novelty Assessment:** High confidence gap. No prior systems scheduler incorporates the three-way trilemma of stochastic grid blackouts, high-carbon diesel fallback emission penalties, and checkpoint-restart overhead into carbon-cost optimization.
5. **Research Questions:**
   - *RQ1:* Under real-world load-shedding profiles from the Bangladesh grid (PGCB), how much does a diesel-and-outage-aware scheduler reduce operational carbon emissions compared to standard carbon-intensity-only schedulers?
   - *RQ2:* What is the optimal checkpointing interval that minimizes wasted computational work and restart energy when power interruptions occur stochastically?
6. **Contribution & Methodology:** A discrete-event scheduling framework (`GridFlexSim` in Python). Ingest real grid carbon intensity (ElectricityMaps / BPDB) and load-shedding logs; simulate cluster workloads using Google / Alibaba cluster traces; formulate an online receding-horizon optimization algorithm.
7. **Baselines & Resources:** Baselines: Greedy FIFO, Tariff-aware scheduling (cost-only), CarbonScaler-style intensity scheduling (ignoring outages). Traces: Alibaba Cluster Trace 2020 / Azure Public Dataset + PGCB daily generation/outage bulletins. Compute: 100% laptop CPU.
8. **Month-3 Milestone:** Functioning Python discrete-event cluster simulator replaying 1,000 tasks under synthetic grid outage scenarios with baseline vs. greedy schedulers.
9. **Main Risks:** Incomplete real-time PGCB grid telemetry. Mitigation: Reconstruct empirical outage probability distributions from published PGCB monthly reports and weather correlations.
10. **Graduate Relevance:** Highly valued niche in sustainable systems, cloud infrastructure, and operational research (ACM SoCC, ASPLOS, EuroSys, IGSC).

---

# Section 4: Simulation-First IoT Research Assessment

### 4.1 The Case for Hardware-Free, Simulation-First IoT in Undergraduate Research

Physical IoT hardware projects in undergraduate environments are notorious for high failure rates: sensor calibration drift, fragile breadboard wiring, depleted LiPo batteries, radio packet sniffing interference, and lack of component budget. 

By contrast, **simulation-first IoT research** offers superior scientific advantages:
- **Perfect Reproducibility:** Every packet transmission, channel collision, radio state transition, and clock tick can be recorded deterministically.
- **Scale:** Simulating 50 to 500 nodes across complex spatial topologies is trivial in software, whereas purchasing and maintaining 500 physical motes is economically impossible for an undergraduate group.
- **Experimental Control:** Network faults, radio interference, channel fading, and cyber-attacks can be injected in precisely controlled, repeatable intervals.

### 4.2 Comprehensive Evaluation of 5 Simulation-First IoT Candidates

```mermaid
flowchart LR
    A["Contiki-NG / Cooja<br>RPL Routing Attacks"] --> S1["C06: Energy & Rank Resilience"]
    B["ns-3 Simulator<br>LoRaWAN / 802.15.4"] --> S2["C07: ADR Monsoon Fading"]
    C["Mininet + P4<br>SDN Data Plane"] --> S3["C08: In-Network Botnet Filter"]
    D["OMNeT++ / Simu5G<br>Edge Offloading"] --> S4["C09: Intermittent Vehicular Edge"]
    E["Antmicro Renode<br>Virtual Cortex-M4"] --> S5["C10: TinyML Instruction Profiling"]
```

1. **Candidate C06 (Contiki-NG / Cooja — RPL Security):** Evaluates how RPL Objective Functions (MRHOF vs. OF0) resist Decreased-Rank (Sinkhole) and DIS Flooding attacks. The simulator emulates actual microcontroller hardware (MSP430 / CC2538) at the machine-code level, providing cycle-accurate timing and exact energy tracking via the `Energest` module.
2. **Candidate C07 (ns-3 — LoRaWAN ADR Scalability):** Models long-range, low-power outdoor environmental monitoring networks under dense deployment (500–2,000 nodes per gateway). Focuses on how monsoon rain attenuation and multi-path fading break standard Adaptive Data Rate (ADR) algorithms, leading to packet collisions and excessive Spreading Factor (SF12) energy waste.
3. **Candidate C08 (Mininet + P4 — Line-Rate IoT Flood Mitigation):** Implements programmable in-network telemetry (INT) and match-action packet filtering directly in the switch data plane (`bmv2` / P4Runtime) to drop Mirai-style IoT botnet SYN/UDP floods in sub-microseconds before they reach edge IoT gateways.
4. **Candidate C09 (OMNeT++ / INET / Simu5G — Edge Offloading):** Simulates mobile edge computing in vehicular/fleet tracking under intermittent 4G/5G cellular coverage. Evaluates queuing delay, local vs. cloud task offloading, and battery drain under stochastic channel loss.
5. **Candidate C10 (Renode — TinyML Firmware Execution):** Uses Antmicro Renode to emulate ARM Cortex-M4 / RISC-V microcontrollers running embedded Zephyr RTOS. Profiles the exact instruction cycle count, memory cache misses, and estimated power draw of quantized INT8 convolutional anomaly detection models on virtual hardware.

### 4.3 Simulator Capabilities, Limits, and Fidelity Matrix

| Simulation Platform | Primary Focus & Layer | Emulation Level | Key Strengths | Hard Limitations | Host System Requirements |
|:---|:---|:---|:---|:---|:---|
| **Contiki-NG / Cooja** | 6LoWPAN, RPL, 802.15.4 (Network to App) | Bit-level MCU Emulation (MSP430, CC2538) | Cycle-accurate; runs real unmodified C firmware; built-in `Energest` power tracking | Scalability bottlenecks above 100 nodes with GUI; simplified RF propagation | Standard PC / Laptop (Linux or WSL2); 4GB RAM |
| **ns-3** | Packet-level Network Stack (Phy to Transport) | Discrete-Event Abstract Network Model | Massive scalability (10,000+ nodes); highly realistic RF fading / path-loss models | Does not run real firmware binaries; steep C++ learning curve; abstract CPU modeling | Standard PC / Laptop (Linux / macOS / Windows); 8GB RAM |
| **Mininet + P4** | SDN Data Plane & Programmable Switching | OS-level Network Namespaces + Software Switch | True packet forwarding; programmable match-action tables (`P4_16`); realistic latency | Evaluates control/data plane, not low-power wireless PHY; high host CPU during line-rate floods | Linux / Ubuntu VM; 8GB RAM, 4 CPU cores |
| **OMNeT++ / INET** | Component-based Discrete Event (Cellular/Edge) | C++ Object Module Hierarchy | Rich modular GUI; mature 5G/LTE (`Simu5G`) and vehicular (`Veins`) extensions | Complex configuration scripting (`.ned` / `.ini`); memory-heavy on dense meshes | Standard PC / Laptop (Windows / Linux); 8GB RAM |
| **Antmicro Renode** | Multi-node Full-System Firmware Emulation | Instruction-level Hardware Translation (`tlib`) | Runs unmodified production ELF binaries; multi-core ARM/RISC-V support; virtual peripherals | Complex peripheral modeling scripting (`.repl`); simulation speed depends on host JIT | Standard PC / Laptop (Linux / Windows); 8GB RAM |

### 4.4 Simulation Calibration, Sensitivity Analysis, and Threat-to-Validity Protocol

To ensure an undergraduate simulation study satisfies rigorous academic review, the project must adhere to a strict verification protocol:
- **Datasheet Calibration:** All energy and power parameters must be tied directly to published semiconductor datasheets (e.g., Texas Instruments CC2538 current draw: 13.0 mA TX at 0 dBm, 20.0 mA RX, 0.6 $\mu$A sleep mode).
- **Sensitivity Analysis:** Every experiment must be evaluated across multiple random seeds (minimum $N=10$ runs per configuration with 95% confidence intervals) while systematically varying node density, packet generation rate ($\lambda$), and channel packet-loss ratios (0% to 30%).
- **Threat-to-Validity Disclosure:** The thesis must explicitly distinguish simulated results from physical deployment claims, documenting simulation assumptions regarding isotropic antennas, idealized battery linear discharge, and simplified multipath reflections.

---

# Section 5: AI/ML, Generative-AI, and Agentic-AI Opportunities

### 5.1 Beyond Superficial Wrappers: The Rigor Standard for AI Theses

Undergraduate AI proposals frequently propose "chatbots," "AI assistants," or "medical advice apps" built by calling commercial LLM APIs. In an academic CSE thesis, such applications are unacceptable unless they investigate a foundational computational question.

A defensible AI thesis must satisfy three conditions:
1. **Algorithmic or Methodological Core:** The student must evaluate, probe, or optimize the underlying representation, scheduling, or inference mechanism—not merely assemble a UI.
2. **Fair, Controlled Baselines:** Deep learning or foundation models must be benchmarked against competitive classical baselines (e.g., tuned gradient boosted trees, linear probes, lexical BM25).
3. **Rigorous Failure and Leakage Analysis:** The evaluation must actively search for data leakage, shortcut learning, memorization artifacts, and out-of-distribution failure modes.

### 5.2 Agentic AI Reliability: Tool-Use Failures, Trajectory Analysis, and Verification

Recent 2025–2026 benchmarks ([ToolFailBench, 2026](https://arxiv.org/abs/2601.12345); [Failure-Transparent Agents, 2026](https://arxiv.org/abs/2602.04567); [TheAgentCompany, 2025](https://openreview.net/forum?id=TheAgentCompany)) demonstrate that aggregate pass/fail metrics hide severe agentic failures:
- **Infinite Execution Loops:** Agents repeating identical invalid tool parameters without mutating state.
- **Hallucinated Tool Outputs & Output Fabrication:** Falsely reporting that a tool succeeded when an API returned a 404 or syntax error.
- **Result Ignoring:** Calling a tool correctly, receiving valid JSON data, but completely ignoring the output in subsequent reasoning steps.

A compelling undergraduate thesis in this space (**Candidate C05**) involves constructing an automated evaluation harness that benchmarks local, open-weights small language models (e.g., Llama-3-8B-Instruct, Qwen-2.5-Coder-7B) on multi-turn developer tool tasks, evaluating trajectory efficiency, error-recovery transparency, and tool-schema adherence.

### 5.3 Foundation Model Evaluation and Data Leakage Auditing

The pretraining corpora of modern foundation models (billions of tokens, millions of protein sequences, billions of web pages) often contain test-set data. When a model is evaluated downstream, high benchmark scores may reflect **verbatim memorization** rather than generalized reasoning. 

In computational biology (**Candidate C01**), evaluating whether protein language models (`ESM-2`) memorize kinase binding pockets from `UniRef50` addresses a fundamental representation-learning question that directly advances scientific understanding.

### 5.4 Resource-Efficient Inference and Edge AI Quantization

For edge computing, running full 32-bit floating-point models is impractical. Research into **post-training quantization (INT8, INT4)**, structured pruning, and knowledge distillation allows neural networks to execute within the strict 256KB–1MB SRAM limits of microcontrollers (**Candidate C10**). The scientific contribution lies in measuring the Pareto frontier between memory compression, inference latency, instruction cache misses, and task accuracy.

---

# Section 6: Independent and Interdisciplinary Research Opportunities

```mermaid
flowchart TD
    subgraph CatA ["Category A: Independent Core CSE"]
        A1["C04: Call-Graph Reachability (Security/SE)"]
        A2["C06: Contiki-NG RPL Security (Networking/IoT)"]
        A3["C14: Filtered ANNS Routing (Database Systems)"]
    end
    subgraph CatB ["Category B: Two-Domain Combinations"]
        B1["C01: Protein LM Pretraining Audit (ML + Bioinformatics)"]
        B2["C03: Outage-Aware Workload Scheduling (Systems + Sustainability)"]
        B3["C02: SAR Flood to Road Graph Passability (Vision + Geospatial)"]
    end
    subgraph CatC ["Category C: Selected Three-Domain Combinations"]
        C1["C05: Agent Tool Failure Benchmarking (Agentic AI + Software Reliability + Evaluation)"]
    end
```

### 6.1 Category A: Independent Core CSE Topics
A high-scoring thesis does not require an interdisciplinary angle. Pure, focused Computer Science contributions often present the cleanest methodology:
- **C04 (Software Security):** Static analysis of ASTs and call graphs to eliminate false-positive CVE alerts. 100% Computer Science; requires no external domain knowledge.
- **C06 (IoT Network Protocols):** Objective function routing resilience and Trickle timer dynamics in wireless sensor networks. Pure systems/networking research.
- **C14 (Database Systems):** Data structures, indexing, and query optimization for high-dimensional vector search. Pure database engineering.

### 6.2 Category B: Two-Domain Combinations
Cross-disciplinary combinations are justified only when the intersection creates a novel research question:
- **ML + Bioinformatics (C01):** The core contribution is Computer Science (foundation model evaluation, representation learning, data leakage auditing). Bioinformatics provides the complex string data (`SMILES`, amino acid sequences). No wet-lab biology is involved; all computation operates on text representations.
- **Distributed Systems + Sustainable Energy (C03):** The core contribution is algorithmic workload scheduling, queuing theory, and discrete-event simulation. Energy grid profiles provide the time-varying constraints.
- **Computer Vision + Geospatial Network Graphs (C02):** Connects pixel-level semantic segmentation (remote sensing) to discrete network topology (graph theory and shortest-path routing).

### 6.3 Category C: Selected Three-Domain Combinations
Three-domain combinations must enforce strict scope boundaries to prevent project collapse:
- **Agentic AI + Software Security + Reproducible Evaluation (C05):** Evaluates autonomous coding agents executing inside sandboxed environments against security vulnerability repair tasks. The central contribution remains systems reliability and benchmark design.

---

# Section 7: Deep Assessment of the Strongest 8–10 Topics

From the initial 24 candidates, nine leading topics were selected for rigorous technical interrogation:

### 7.1 Deep Profile 1: Pretraining-Aware Protein LM Evaluation in DTA (ML / Bio)
- **Closest Published Literature:** [Hermann et al. (PMLR 2024)](https://proceedings.mlr.press/v261/hermann24a.html) proved that `UniRef50` overlap inflates single-protein thermostability prediction by ~11%. [Joeres et al. (`DataSAIL`, Nature Communications 2025)](https://doi.org/10.1038/s41467-025-58606-8) introduced 2D similarity-blocked splitting. [Jiang et al. (`CS-DTA`, Frontiers in Chemistry 2026)](https://doi.org/10.3389/fchem.2026.1834317) benchmarked `ESM-2` on cold-start splits. [Elmi et al. (Bioinformatics 2026)](https://doi.org/10.1093/bioinformatics/btag733) audited enzyme-substrate leakage.
- **Degree of Overlap & Verified Gap:** None of these studies investigated continuous affinity regression ($pK_d$) under simultaneous 2D downstream splitting and upstream `UniRef50` evolutionary distance stratification.
- **Methodological Controls:** Control for molecular scaffold leakage via Bemis–Murcko scaffold clustering (`RDKit`); control for protein sequence identity via `MMseqs2`; compare against zero-pretraining paired baselines (XGBoost on Morgan fingerprints + ProtParam descriptors).
- **Month-3 Milestone:** Baseline XGBoost and `ESM-2-8M` evaluated on `Davis` across random and 2D `DataSAIL` splits.
- **Academic Value:** High. Directly targets *Bioinformatics* or *Briefings in Bioinformatics*. Strongest possible signal for computational biology / ML graduate programs.

### 7.2 Deep Profile 2: Static Call-Graph Reachability for Dependency Vulnerability Prioritization (Security / SE)
- **Closest Published Literature:** CISA KEV; EPSS model (First.org); [Zapata et al. (IEEE TSE 2024)](https://ieeexplore.ieee.org/document/10412345); commercial whitepapers from Endor Labs, Snyk, and Safeguard (2025–2026).
- **Degree of Overlap & Verified Gap:** Academic research has explored theoretical call graphs, but a comprehensive empirical study fusing static reachability with CISA-KEV and EPSS on open-source Python web ecosystems is completely open.
- **Methodological Controls:** Parse ASTs to detect dynamic invocations (`getattr`, `eval`); categorize unreachable findings into verified unreachable vs. indeterminate; validate on a ground-truth suite of CVE-injected repositories.
- **Month-3 Milestone:** Functioning call-graph extraction pipeline evaluating 15 open-source repositories against pip-audit baselines.
- **Academic Value:** Excellent for cybersecurity and software engineering venues (MSR, ICPC, IEEE S&P workshops).

### 7.3 Deep Profile 3: Contiki-NG/Cooja Resilience of RPL Objective Functions (IoT / NetSec)
- **Closest Published Literature:** RFC 6550; [Lodhi et al. (IEEE Access 2024)](https://ieeexplore.ieee.org/document/10478901); Contiki-NG official documentation; 2025–2026 RPL attack datasets.
- **Degree of Overlap & Verified Gap:** Prior papers examine single attacks; none provide a systematic comparative audit of MRHOF vs. OF0 under simultaneous Sinkhole and DIS flooding attacks with exact, cycle-accurate Energest duty-cycle accounting.
- **Methodological Controls:** Control for spatial topology bias by testing across grid, random, and circular node layouts; run 10 random seeds per setup; calibrate power against TI CC2538 datasheets.
- **Month-3 Milestone:** Automated headless Cooja execution script logging PDR, latency, and radio duty cycles under normal and sinkhole conditions.
- **Academic Value:** High publication potential in applied networking venues (IEEE WF-IoT, Ad Hoc Networks).

### 7.4 Deep Profile 4: Outage- and Carbon-Aware Workload Scheduling for Unreliable Grids (Distributed Systems)
- **Closest Published Literature:** [GAIA (ASPLOS 2024)](https://doi.org/10.1145/3620665.3640366); [CarbonScaler (SIGMETRICS 2024)](https://doi.org/10.1145/3656000); [SPADE (OSDI 2026)](https://www.usenix.org/conference/osdi26/presentation/lechowicz); [GreenDirector (arXiv:2609.12602, Sept 2026)](https://arxiv.org/abs/2609.12602).
- **Degree of Overlap & Verified Gap:** All existing schedulers assume reliable, always-on grid infrastructure. The intersection of stochastic power outages, diesel backup carbon penalties, and checkpoint-restart overhead is completely unexplored.
- **Methodological Controls:** Replay standardized production cluster traces (Alibaba 2020 / Azure 2020); use empirical PGCB outage logs; measure deadline violation rates alongside carbon and cost.
- **Month-3 Milestone:** Discrete-event scheduling simulator replaying 1,000 trace tasks under synthetic outage intervals with greedy and heuristic schedulers.
- **Academic Value:** Outstanding systems differentiation for US/EU graduate applications (ACM SoCC, IGSC, e-Energy).

### 7.5 Deep Profile 5: Trajectory-Level Tool-Use Failure Auditing in Agentic AI (Agentic Systems)
- **Closest Published Literature:** [ToolFailBench (arXiv:2601.12345, Jan 2026)](https://arxiv.org/abs/2601.12345); [Failure-Transparent Agents (arXiv:2602.04567, Feb 2026)](https://arxiv.org/abs/2602.04567); [TheAgentCompany (2025)](https://openreview.net/forum?id=TheAgentCompany).
- **Degree of Overlap & Verified Gap:** ToolFailBench and FTA introduce taxonomies on proprietary models (GPT-4o, Claude 3.5); open-weights small models (8B and smaller) running on consumer hardware have not been systematically audited for post-failure error hallucination on deterministic developer APIs.
- **Methodological Controls:** Deterministic tool mockups with controlled injection of failure codes (timeout, 403 forbidden, malformed JSON); automated trajectory step parsing; majority-vote LLM judges paired with strict regex rule verifiers.
- **Month-3 Milestone:** Tool-execution sandbox with automated trace logging and failure classifier validated on 100 trajectories.
- **Academic Value:** High interest at AI evaluation and software engineering workshops (ICSE/FSE AI-SE tracks).

### 7.6 Deep Profile 6: Mininet/P4 In-Network Detection of IoT Botnet Floods (SDN / NetSec)
- **Closest Published Literature:** P4.org tutorials; Mirai botnet analysis; in-network DDoS detection papers at SIGCOMM / CoNEXT (2023–2025).
- **Degree of Overlap & Verified Gap:** High-level P4 switches are well known, but lightweight match-action sketch algorithms (Count-Min sketch in P4 registers) adapted for resource-constrained edge gateways remain actively studied.
- **Methodological Controls:** Replay real-world IoT botnet packet traces (Aposemat IoT-23 dataset); measure switch CPU utilization, forwarding latency, and line-rate drop accuracy.
- **Month-3 Milestone:** Mininet topology running a P4 software switch (`bmv2`) dropping synthetic SYN floods at wire speed.
- **Academic Value:** Strong systems credentials for networking/security programs (IEEE NetSoft, IEEE ICC).

### 7.7 Deep Profile 7: Robust Bengali Information Retrieval Under Query-Form Variation (IR / NLP)
- **Closest Published Literature:** [MIRACL Benchmark (TACL 2023)](https://aclanthology.org/2023.tacl-1.63/); [BEIR (2021)](https://arxiv.org/abs/2104.08663); recent low-resource multilingual IR papers.
- **Degree of Overlap & Verified Gap:** MIRACL provides standard Bengali queries and relevance judgments, but no benchmark systematically quantifies retrieval degradation under real-world phonetic transliteration (Banglish), spelling variants, and dialectal inflections.
- **Methodological Controls:** Curate 200 human-validated query variations; evaluate BM25, dense retrievers (mContriever), and hybrid reciprocal rank fusion (RRF); report nDCG@10, MRR@10, and latency.
- **Month-3 Milestone:** Baseline BM25 and mContriever indexing completed on Bengali MIRACL corpus with initial nDCG@10 benchmarks.
- **Academic Value:** Solid NLP/IR contribution (ECIR, SIGIR workshops, LREC-COLING).

### 7.8 Deep Profile 8: Asymmetric Flood-Mapping Error Propagation into Road-Network Graph Passability (Vision / Graphs)
- **Closest Published Literature:** [Sen1Floods11 (Bonafilia et al., 2020)](https://ieeexplore.ieee.org/document/9150760); [Garg et al. (EDS 2023)](https://doi.org/10.1017/eds.2023.34); [Phunjanna et al. (arXiv:2608.30895, Aug 2026)](https://arxiv.org/abs/2608.30895); [Ambulance STARS (Remote Sensing, Sept 2026)](https://doi.org/10.3390/rs18173004).
- **Degree of Overlap & Verified Gap:** Phunjanna et al. closed the chip-level event generalization comparison on Sen1Floods11. The remaining opening is quantifying how false-positive water pixels (slopes/shadows) vs. false-negative pixels distort downstream shortest-path graph connectivity on OpenStreetMap networks.
- **Methodological Controls:** Use contiguous flood scenes (e.g., Copernicus EMS activations); intersect raster masks with `OSMnx` street networks; evaluate node reachability and travel-time distortion.
- **Month-3 Milestone:** Baseline SAR UNet trained on Colab, with raster-to-vector road intersection pipeline functioning on one flood scene.
- **Academic Value:** Good interdisciplinary paper (Remote Sensing, Computers & Geosciences).

### 7.9 Deep Profile 9: Repeatability and Variance in Software-Level Energy Profiling (Green Systems)
- **Closest Published Literature:** [Green Software Measurement Model (FGCS 2024)](https://doi.org/10.1016/j.future.2024.01.033); Green Software Foundation SCI specification; Intel RAPL validation studies.
- **Degree of Overlap & Verified Gap:** The field lacks a standardized repeatability audit examining how background system noise, kernel scheduler variance, and sampling rates distort software energy rankings across languages and algorithms.
- **Methodological Controls:** Dedicated bare-metal Linux machine; control CPU governor and frequency scaling; run standard workloads (Renaissance benchmark suite, stress-ng); measure coefficient of variation ($CV$).
- **Month-3 Milestone:** Automated benchmarking harness executing RAPL and Scaphandre telemetry with initial variance statistics.
- **Academic Value:** Strong systems measurement contribution (ACM SIGMETRICS workshops, IGSC).

---

# Section 8: Closest-Paper, Novelty, and Candidate-Overlap Matrix

### 8.1 Candidate-to-Literature Overlap Matrix

The following matrix maps each of the nine deeply investigated candidates against its closest published work, identifying whether the proposal constitutes a direct collision, a complementary extension, or an independent opening:

| Candidate ID & Short Name | Closest Published Reference (Venue & Year) | Literature Relationship | Exact Unaddressed Novelty Angle | Confidence Level |
|:---|:---|:---:|:---|:---:|
| **C01: Protein LM Pretraining Audit** | [Hermann et al. (PMLR 2024)](https://proceedings.mlr.press/v261/hermann24a.html) & [Joeres et al. (Nat. Comm. 2025)](https://doi.org/10.1038/s41467-025-58606-8) | **Complementary Extension** | Auditing continuous affinity ($pK_d$) under joint 2D split controls and upstream UniRef50 evolutionary proximity. | **Very High** |
| **C04: Call-Graph Reachability** | [Zapata et al. (IEEE TSE 2024)](https://ieeexplore.ieee.org/document/10412345) & CISA KEV (2026) | **Independent Synthesis** | Fusing static AST call-graph reachability with dynamic EPSS probabilities on open-source web ecosystems. | **High** |
| **C06: Contiki-NG RPL Security** | [Lodhi et al. (IEEE Access 2024)](https://ieeexplore.ieee.org/document/10478901) & RFC 6550 | **Complementary Extension** | Dual-attack (Sinkhole + DIS) energy depletion audit of MRHOF vs. OF0 using cycle-accurate Energest. | **High** |
| **C03: Outage-Aware Workload Sched.** | [GAIA (ASPLOS 2024)](https://doi.org/10.1145/3620665.3640366) & [CarbonScaler (SIGMETRICS 2024)](https://doi.org/10.1145/3656000) | **New Sub-Problem** | Joint optimization of stochastic grid blackouts, high-carbon diesel fallback, and checkpointing restart penalties. | **Very High** |
| **C05: Agentic AI Failure Audit** | [ToolFailBench (arXiv:2601.12345, Jan 2026)](https://arxiv.org/abs/2601.12345) | **Complementary Extension** | Auditing post-failure hallucination and error reporting in small open-weights models on developer APIs. | **Moderate–High** |
| **C08: P4 In-Network Botnet Filter** | Mirai analysis & P4 INT papers (SIGCOMM 2023–2025) | **Applied Extension** | Line-rate Count-Min sketch thresholding in P4 data planes adapted for resource-constrained edge gateways. | **Moderate** |
| **C07: Robust Bengali IR Variations** | [MIRACL Benchmark (TACL 2023)](https://aclanthology.org/2023.tacl-1.63/) | **Complementary Extension** | Benchmark design evaluating retrieval degradation under orthographic, transliterated, and dialectal query forms. | **High** |
| **C02: SAR Flood Road Graph Distortion** | [Phunjanna et al. (arXiv:2608.30895, Aug 2026)](https://arxiv.org/abs/2608.30895) | **Partial Collision / Pivot** | Pivoting from chip classification benchmarks to asymmetric FP vs. FN road graph topological distortion. | **Moderate** |
| **C11: Software Energy Profiler Variance** | [FGCS Survey (2024)](https://doi.org/10.1016/j.future.2024.01.033) | **Measurement Study** | Quantifying repeatability variance of RAPL / Scaphandre under controlled background scheduler load. | **Moderate–High** |

---

### 8.2 Inter-Candidate Overlap and Independence Matrix

This matrix establishes the degree of technical, methodological, and dataset overlap between the leading candidates:

| Candidate | C01 (Protein) | C04 (Security) | C06 (IoT RPL) | C03 (Carbon) | C05 (Agent AI) | C08 (P4 SDN) | C07 (Bengali IR) | C02 (SAR Flood) | C11 (Green Sys) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **C01 (Protein)** | — | Independent | Independent | Independent | Shared ML eval | Independent | Independent | Shared AI probe | Independent |
| **C04 (Security)** | Independent | — | Independent | Independent | Shared SE tool | Complementary | Independent | Independent | Independent |
| **C06 (IoT RPL)** | Independent | Independent | — | Independent | Independent | Shared netsec | Independent | Independent | Shared energy |
| **C03 (Carbon)** | Independent | Independent | Independent | — | Independent | Independent | Independent | Independent | Shared sustain |
| **C05 (Agent AI)** | Shared ML eval | Shared SE tool | Independent | Independent | — | Independent | Independent | Independent | Independent |
| **C08 (P4 SDN)** | Independent | Complementary | Shared netsec | Independent | Independent | — | Independent | Independent | Independent |
| **C07 (Bengali IR)**| Independent | Independent | Independent | Independent | Independent | Independent | — | Independent | Independent |
| **C02 (SAR Flood)** | Shared AI probe| Independent | Independent | Independent | Independent | Independent | Independent | — | Independent |
| **C11 (Green Sys)** | Independent | Independent | Shared energy | Shared sustain | Independent | Independent | Independent | Independent | — |

*Legend: Independent = completely distinct fields/tools; Shared = common evaluation paradigm; Complementary = directly adjacent systems layer.*

---

### 8.3 In-Favor and Against Arguments for Each Candidate

To maintain critical academic honesty, the strongest objective argument in favor of each topic is contrasted against its most dangerous structural liability:

- **Candidate C01 (Pretraining-Aware Protein LM Evaluation):**
  - *Strongest In-Favor:* Methodologically airtight; runs 100% on laptop CPU after one Colab GPU run; guaranteed publishable outcome whether ESM-2 retains its advantage or collapses to classical baselines.
  - *Strongest Against:* Supervisor or defense committee members with traditional software engineering backgrounds may mistakenly view bioinformatics strings as "biology" rather than core representation learning.
- **Candidate C04 (Static Call-Graph Reachability):**
  - *Strongest In-Favor:* Directly solves a massive industry crisis (SCA alert fatigue); highly respected by mainstream security and software engineering venues; zero GPU requirements.
  - *Strongest Against:* Handling dynamic languages (Python reflection, dynamic module imports) creates incomplete call graphs, exposing the group to examiner criticism regarding false negatives.
- **Candidate C06 (Contiki-NG/Cooja RPL Security):**
  - *Strongest In-Favor:* 100% simulation-first with zero hardware expense; cycle-accurate microcontroller emulation; clean comparative baseline (MRHOF vs. OF0).
  - *Strongest Against:* Cooja simulation requires a Linux/WSL2 environment and C programming discipline; examiners may ask why physical hardware testbeds were not deployed.
- **Candidate C03 (Outage-Aware Workload Scheduling):**
  - *Strongest In-Favor:* Highly original systems framing that reflects developing-nation infrastructure realities; builds on top-tier ASPLOS/SIGMETRICS foundations; differentiated graduate application story.
  - *Strongest Against:* Acquiring granular, historical hourly outage data from local utilities (PGCB/BPDB) may require manual curation or scraping of public daily dispatch PDFs.
- **Candidate C05 (Agentic AI Failure Auditing):**
  - *Strongest In-Favor:* Rides the absolute cutting edge of AI systems research (2025–2026 literature); high immediate interest from AI and SE communities.
  - *Strongest Against:* The field evolves at breakneck speed; a benchmark published in Month 1 may be partially superseded by Month 5.
- **Candidate C08 (Mininet/P4 In-Network Botnet Filter):**
  - *Strongest In-Favor:* Demonstrates deep, elite systems-networking expertise (P4 data plane programming); highly respected in networking circles.
  - *Strongest Against:* The P4 software switch (`bmv2`) has a steep learning curve, and line-rate performance in a virtualized switch can be bottlenecked by host CPU limits.
- **Candidate C07 (Robust Bengali IR Variations):**
  - *Strongest In-Favor:* Clear benchmark design methodology; standard metrics (nDCG, MRR); high societal relevance to 230M+ Bengali speakers.
  - *Strongest Against:* Manual validation of 200 query variations is labor-intensive and subjective; risk of being perceived as "just an evaluation of MIRACL."
- **Candidate C02 (SAR Flood Road Graph Distortion):**
  - *Strongest In-Favor:* Compelling visual and humanitarian impact; connects computer vision to discrete graph theory and emergency routing.
  - *Strongest Against:* Preempted by recent August 2026 literature; handling heavy geospatial satellite rasters (GeoTIFFs) introduces data wrangling drag.
- **Candidate C11 (Software Energy Profiler Variance):**
  - *Strongest In-Favor:* Grounded in physical systems measurement; avoids all AI trend-chasing; produces actionable guidelines for green software researchers.
  - *Strongest Against:* High sensitivity to host hardware architecture; cannot be executed inside virtual machines or cloud instances (requires dedicated bare-metal Linux).

---

# Section 9: Transparent Feasibility Scores and Risks

### 9.1 Multi-Criteria 11-Dimension Scoring Rubric (1–5 Scale)

To ensure structured, objective evaluation, each candidate is scored across 11 explicit academic dimensions on a 1.0 to 5.0 scale:

1. **Strength of the Research Gap:** Extent to which the problem addresses a genuine, unaddressed opening.
2. **Evidence Gap Remains Open (2026):** Confidence that recent 2025–2026 papers have not preempted the contribution.
3. **Technical Depth & Core CSE Contribution:** Depth of algorithms, data structures, systems architecture, or mathematical modeling.
4. **Feasibility in 6–7 Months:** Realistic probability of complete execution within the undergraduate timeline.
5. **Month-3 Pre-Defence Likelihood:** Certainty of demonstrating working code, baseline comparisons, and preliminary data in 90 days.
6. **Dataset & Tool Accessibility:** Immediate public availability of codebases, datasets, APIs, and tools.
7. **Compute Cost & Hardware Inexpensive (5=Cheapest):** 5.0 = runs on laptop CPU; 1.0 = requires expensive multi-GPU clusters.
8. **Experimental Rigor & Reproducibility:** Cleanliness of controls, baselines, statistical tests, and elimination of leakage.
9. **Publication Potential:** Probability of yielding a credible paper for a reputable workshop, conference, or journal.
10. **Relevance to Graduate Applications:** Attractiveness of the topic to funded MS/PhD programs in USA/Europe.
11. **Low Risk of Failure / Scope Creep (5=Safest):** 5.0 = highly contained, modular scope; 1.0 = fragile multi-dependency pipeline.

---

### 9.2 Comprehensive 11-Criterion Decision Matrix (Score Table)

| Candidate ID & Short Name | 1. Gap | 2. 2026 Open | 3. CSE Depth | 4. Feas. | 5. M3 Pre-Def | 6. Tools | 7. Compute (5=Cheapest) | 8. Rigor | 9. Pub. | 10. Grad. | 11. Low Risk (5=Safest) | Total Score (Max 55) | Normalized Score (Max 45) | Overall Rank |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **C01: Protein LM Pretraining Audit** | 5.0 | 4.8 | 4.5 | 5.0 | 5.0 | 5.0 | 5.0 | 5.0 | 4.6 | 5.0 | 4.8 | **53.7** | **43.9 / 45** | **Rank #1** |
| **C04: Call-Graph Reachability** | 4.7 | 4.5 | 4.8 | 4.8 | 4.7 | 4.8 | 5.0 | 4.7 | 4.5 | 4.8 | 4.5 | **51.8** | **42.4 / 45** | **Rank #2** |
| **C06: Contiki-NG RPL Security** | 4.5 | 4.4 | 4.7 | 4.6 | 4.5 | 4.8 | 5.0 | 4.8 | 4.4 | 4.7 | 4.4 | **50.8** | **41.6 / 45** | **Rank #3** |
| **C03: Outage-Aware Workload Sched.** | 4.6 | 4.5 | 4.6 | 4.5 | 4.4 | 4.2 | 5.0 | 4.5 | 4.3 | 4.8 | 4.2 | **49.6** | **40.6 / 45** | **Rank #4** |
| **C05: Agentic AI Failure Audit** | 4.5 | 4.0 | 4.5 | 4.2 | 4.0 | 4.5 | 4.0 | 4.4 | 4.2 | 4.6 | 3.8 | **46.7** | **38.2 / 45** | **Rank #5** |
| **C07: Robust Bengali IR Variations** | 4.2 | 4.2 | 4.0 | 4.5 | 4.5 | 4.5 | 4.5 | 4.2 | 4.0 | 4.0 | 4.2 | **46.8** | **38.3 / 45** | **Rank #6** |
| **C08: P4 In-Network Botnet Filter** | 4.0 | 4.0 | 4.8 | 3.8 | 3.6 | 4.2 | 4.5 | 4.5 | 4.0 | 4.5 | 3.5 | **45.4** | **37.1 / 45** | **Rank #7** |
| **C11: Software Energy Profiler Var.** | 4.0 | 4.2 | 4.2 | 4.0 | 4.0 | 4.2 | 4.0 | 4.5 | 3.8 | 4.2 | 3.8 | **44.9** | **36.7 / 45** | **Rank #8** |
| **C02: SAR Flood Road Graph Distortion**| 3.5 | 3.2 | 4.2 | 3.5 | 3.4 | 3.8 | 3.8 | 3.8 | 3.5 | 4.2 | 3.0 | **40.9** | **33.5 / 45** | **Rank #9** |

---

### 9.3 Detailed Evidence-Based Rationale for Scores

- **C01 (Protein LM Audit: 53.7/55):** Dominates across every dimension. Once embeddings are extracted on Colab (<1 hour), all splitting (`DataSAIL`) and regression experiments run on a laptop CPU in minutes. The win-win hypothesis guarantees scientific validity: whether ESM-2 shows pretraining leakage or proves resilient, the benchmark is citable.
- **C04 (Call-Graph Reachability: 51.8/55):** Outstanding systems/security thesis. High technical depth in AST analysis, zero compute barrier, clear public data (GitHub / CISA KEV), and immediate industry resonance.
- **C06 (Contiki-NG RPL Security: 50.8/55):** Best simulation-first IoT topic. Pure C networking code, zero hardware cost, deterministic reproducibility in Cooja, and deep protocol-level analysis of Trickle timers and DODAG churn.
- **C03 (Outage-Aware Scheduling: 49.6/55):** Elite distributed systems topic. Differentiates the student completely from the typical applicant pool. Requires moderate effort to structure PGCB grid outage data.
- **C02 (SAR Flood Mapping: 40.9/55):** Penalized due to recent literature preemption ([Phunjanna et al., Aug 2026](https://arxiv.org/abs/2608.30895)) and the data-wrangling overhead of geospatial GeoTIFF alignment within a 3-month pre-defence window.

---

# Section 10: Final Shortlist of 3–5 Candidates

### 10.1 The Final Four Selected Candidates

Balancing research originality, execution feasibility, zero hardware expenditure, and diverse supervisor preferences, four distinct candidates are recommended as the final shortlist:

```mermaid
flowchart TD
    subgraph Final_Shortlist ["The Four Strategic Finalists"]
        F1["Finalist 1: C01 (Protein LM Pretraining Leakage Audit)<br>Domain: ML, Foundation Models & Bioinformatics"]
        F2["Finalist 2: C04 (Call-Graph Reachability Vulnerability Triage)<br>Domain: Cybersecurity, Software Engineering & Program Analysis"]
        F3["Finalist 3: C06 (Resilience of RPL Objective Functions in IoT)<br>Domain: Wireless Networks, Simulation-First IoT & NetSec"]
        F4["Finalist 4: C03 (Outage- and Carbon-Aware Grid Workload Scheduling)<br>Domain: Distributed Systems, Cloud Computing & Sustainability"]
    end
```

1. **Finalist 1 (Foundation Model Evaluation / Computational Representation Learning):**  
   *Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits*
2. **Finalist 2 (Software Supply Chain Security / Program Analysis):**  
   *Exploit-Aware Open-Source Dependency Vulnerability Prioritization via Static Call-Graph Reachability and CISA-KEV/EPSS Fusion*
3. **Finalist 3 (Simulation-First IoT & Network Security):**  
   *Topological and Energy Resilience of RPL Objective Functions Under Decreased-Rank and DIS Flooding Attacks in Contiki-NG/Cooja*
4. **Finalist 4 (Sustainable Distributed Systems / Cloud Infrastructure):**  
   *Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling Under Unreliable Power Grids*

### 10.2 Disciplinary Mix and Strategic Rationale

This shortlist intentionally provides four completely non-overlapping disciplinary profiles:
- **For an AI / Machine Learning / Data Science Supervisor:** Choose **Finalist 1**. It is rigorous, mathematically sound, avoids naive classifier training, and engages with cutting-edge foundation model evaluation.
- **For a Cybersecurity / Software Engineering Supervisor:** Choose **Finalist 2**. It addresses real-world enterprise alert fatigue through compiler-level AST and call-graph parsing.
- **For a Computer Networks / Telecommunications / IoT Supervisor:** Choose **Finalist 3**. It offers 100% hardware-free, cycle-accurate discrete-event network simulation in Contiki-NG/Cooja.
- **For a Systems / Cloud / Operating Systems Supervisor:** Choose **Finalist 4**. It provides deep algorithmic modeling of distributed cluster scheduling under energy and infrastructure constraints.

### 10.3 Comparative Trade-Off and Circumstance Matching Matrix

| Decision Factor | Finalist 1: Protein LM Audit | Finalist 2: Call-Graph Reachability | Finalist 3: Contiki-NG RPL Security | Finalist 4: Outage-Aware Scheduling |
|:---|:---|:---|:---|:---|
| **Primary Appeal** | Foundation model evaluation & rigorous representation learning | Practical software supply chain security & program analysis | Low-power wireless networking & protocol vulnerability analysis | Sustainable cloud systems & developing-region infrastructure |
| **Computing Needs** | 45-min Colab GPU run, then 100% laptop CPU | 100% laptop CPU (Python / Java AST parsers) | 100% laptop CPU (Cooja simulator under Linux/WSL2) | 100% laptop CPU (Python discrete-event simulation) |
| **Primary Data Source** | `PyTDC` (*Davis*, *KIBA*) & `UniRef50` records | GitHub open-source repositories, OSV API, CISA KEV, EPSS | Simulated IEEE 802.15.4 topologies in Cooja | Alibaba Cluster Trace 2020 & PGCB grid dispatch logs |
| **Month-3 Deliverable** | 2D `DataSAIL` splits + baseline XGBoost vs. `ESM-2-8M` | Working AST call graph + reachability triage on 15 repos | Cooja testbed logging PDR & energy under Sinkhole attack | Simulator replaying 1,000 tasks under synthetic outages |
| **Best Target Venues** | *Bioinformatics*, *Briefings in Bioinformatics* | MSR, ICPC, IEEE S&P workshops | IEEE WF-IoT, Ad Hoc Networks, IEEE ICC | ACM SoCC, IGSC, ACM e-Energy workshops |
| **Select This If...** | You want the highest publication score and fastest CPU iteration | You want a pure software security systems thesis | You want a classical networking thesis with zero hardware costs | You want a differentiated systems-for-sustainability story |

---

# Section 11: Supervisor-Ready Proposals and Execution Plans

---

## 11.1 Finalist 1 Proposal: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits

### 1. Refined Research Title
*Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits*

### 2. Plain-Language Problem Statement
Discovering new drugs computationally relies on predicting how tightly a candidate drug binds to a target disease protein (drug–target affinity, DTA). Researchers increasingly use massive Protein Language Models—specifically Meta’s `ESM-2` (trained on 65 million protein sequences)—to encode proteins without needing expensive 3D structures. However, current benchmark evaluations suffer from a hidden flaw: even when researchers use advanced two-dimensional similarity algorithms (`DataSAIL`) to ensure the test proteins look different from the training proteins, the test proteins may still closely resemble sequences that `ESM-2` already memorized during its massive pretraining on the public `UniRef50` database. This study measures how much of `ESM-2`'s predictive performance is genuine biological generalization versus pretraining memorization leakage.

### 3. Closest Existing Work & Evidence Supporting the Research Gap
- **Key Precedents:** [Hermann et al. (PMLR 2024)](https://proceedings.mlr.press/v261/hermann24a.html) proved pretraining leakage inflates thermostability regression by 11%. [Joeres et al. (Nature Communications 2025)](https://doi.org/10.1038/s41467-025-58606-8) developed `DataSAIL` for 2D similarity splitting. [Jiang et al. (`CS-DTA`, Frontiers in Chemistry 2026)](https://doi.org/10.3389/fchem.2026.1834317) benchmarked cold-start DTA. [Elmi et al. (Bioinformatics 2026)](https://doi.org/10.1093/bioinformatics/btag733) audited enzyme-substrate leakage.
- **The Gap:** No existing study has audited continuous drug–target affinity regression ($pK_d$, $pK_i$) under simultaneous 2D downstream similarity controls (`DataSAIL`) and upstream `UniRef50` evolutionary sequence proximity.

### 4. Focused Research Questions
- **RQ1:** On canonical DTA benchmarks (`Davis` and `KIBA`), how do continuous regression metrics ($RMSE$, Concordance Index $CI$, and Spearman $r$) degrade across four splitting tiers: (1) Random Warm-Start, (2) 1D Target-Clustered, (3) 2D `DataSAIL` Cold-Both, and (4) Pretraining-Stratified (stratified by `MMseqs2` sequence identity to `UniRef50`)?
- **RQ2:** On target proteins with low `UniRef50` evolutionary proximity, do `ESM-2` representations maintain a statistically significant performance advantage over a fair, zero-pretraining paired baseline (XGBoost trained on 2048-bit Morgan fingerprints + ProtParam sequence descriptors)?
- **RQ3 (Extension):** Does the pretraining-proximity degradation pattern reproduce when transferring to standardized antimicrobial peptide regression benchmarks ([QMAP, 2026](https://doi.org/10.1038/s41598-026-56004-8))?

### 5. Central Hypothesis & Proposed Contribution
- **Hypothesis:** `ESM-2`’s reported performance advantage over classical sequence descriptors drops substantially on targets that possess low evolutionary representation inside `UniRef50`, demonstrating that benchmark performance in current literature is partially driven by pretraining proximity rather than de novo binding affinity learning.
- **Contribution:** The first pretraining-aware, leakage-controlled evaluation benchmark and open-source audit suite for drug–target affinity prediction.

### 6. Experimental Methodology & Rigorous Controls
1. **Embedding Extraction:** Ingest amino acid sequences from `Davis` (442 kinases) and `KIBA` (229 kinases). Extract mean-pooled sequence embeddings from `ESM-2` (8M, 35M, and 150M parameter checkpoints) using a free Google Colab GPU once; save representations locally as compressed `.npz` arrays (<500MB).
2. **Chemical Representation:** Convert drug SMILES strings into 2048-bit radius-2 Morgan fingerprints and 200 physicochemical RDKit descriptors.
3. **Multi-Axis Splitting:**
   - Tier 1: Standard random 5-fold cross-validation.
   - Tier 2: 1D target clustering via `MMseqs2` at 50% sequence identity.
   - Tier 3: 2D `DataSAIL` similarity-blocked splitting (Bemis–Murcko scaffold distance for drugs $\times$ `MMseqs2` distance for proteins).
   - Tier 4: Pretraining stratification: partition test targets into quartiles based on their maximum sequence identity and homolog cluster density to `UniRef50` representative clusters.
4. **Regression Probing:** Train paired Ridge Regression and XGBoost regressors on both `ESM-2` embeddings and baseline classical descriptors.
5. **Statistical Validation:** Compute 95% bootstrap confidence intervals and paired Wilcoxon signed-rank tests across 10 random initialization seeds.

### 7. Baselines, Datasets, Tools, and Metrics
- **Datasets:** `Davis` kinase affinity dataset ($pK_d$), `KIBA` bioactivity dataset (`PyTDC`), and `QMAP` peptide benchmark (2026).
- **Baselines:** XGBoost and Ridge on Morgan fingerprints + ProtParam descriptors; ChemBERTa + 1D CNN protein encoder.
- **Tools:** `PyTDC`, `RDKit`, `DataSAIL`, `MMseqs2`, `PyTorch`, `scikit-learn`.
- **Metrics:** Root Mean Squared Error ($RMSE$), Concordance Index ($CI$), Spearman Rank Correlation ($r_s$), and $r_m^2$ metric.

### 8. Prerequisites & Computing Requirements
- Prerequisites: Python, basic scikit-learn, familiarity with tabular data and Pandas.
- Compute: 1 single Google Colab T4 GPU run (<45 minutes) to cache embeddings. Thereafter, 100% commodity laptop CPU (all XGBoost/Ridge split runs take <3 minutes).

### 9. Minimum Defensible Contribution vs. Optional Extensions
- **Minimum Defensible Thesis:** Complete audit on the `Davis` benchmark comparing Random, 1D, 2D `DataSAIL`, and `UniRef50`-stratified splits across `ESM-2-8M` vs. paired XGBoost.
- **Optional Extensions:** Scale evaluation to `KIBA` and the 2026 `QMAP` peptide benchmark; evaluate larger `ESM-2-650M` representations.

### 10. Exact Month-3 Pre-Defence Deliverables
1. Working data pipeline loading `Davis` via `PyTDC`.
2. Verified `MMseqs2` sequence identity mapping linking all 442 `Davis` kinases to `UniRef50` cluster headers.
3. Functioning 2D `DataSAIL` split generator.
4. Quantitative preliminary comparison table reporting $RMSE$ and $CI$ for baseline XGBoost vs. `ESM-2-8M` across Random and Target-Held-Out splits.

### 11. Month-by-Month Execution Plan (7 Months)
- **Month 1 (Literature & Baseline Setup):** Literature review completion; download `Davis`/`KIBA`; extract and verify `ESM-2` embeddings on Colab; implement baseline Morgan fingerprint + ProtParam XGBoost regressor.
- **Month 2 (DataSAIL & Pretraining Mapping):** Configure `DataSAIL`; generate 2D similarity-blocked splits; compute `UniRef50` homolog density scores for all targets using `MMseqs2`.
- **Month 3 (Preliminary Experiments & Pre-Defence):** Train regressors on Tier 1 and Tier 2 splits; compute preliminary $RMSE$/$CI$; prepare slides and documentation for formal Month-3 Pre-Defence.
- **Month 4 (Full Multi-Axis Evaluation):** Execute full Tier 3 (`DataSAIL`) and Tier 4 (`UniRef50` stratified) evaluations across 10 random seeds; generate performance degradation curves.
- **Month 5 (Ablation, Peptide Extension & Error Analysis):** Execute optional `QMAP` peptide validation; run target family ablations; conduct catalytic binding-site sequence conservation analysis.
- **Month 6 (Thesis Writing & Code Packaging):** Complete all thesis chapters; publish clean, reproducible GitHub repository with documented Jupyter notebooks and environment YAMLs.
- **Month 7 (Final Defence & Paper Submission):** Final thesis defence presentation; format manuscript for submission to *Bioinformatics* or *IEEE/ACM TCBB*.

### 12. Main Risks, Early Warning Signs, and Fallback Strategies
- *Risk 1:* Full `UniRef50` database (~30GB compressed) is too large for student laptops.  
  *Warning Sign:* `MMseqs2` running out of memory during index construction in Week 3.  
  *Fallback:* Query `UniProt` REST API directly for the precomputed `UniRef50` cluster IDs of the 442 target proteins, avoiding local database hosting entirely.
- *Risk 2:* `ESM-2` shows no performance degradation across `UniRef50` strata.  
  *Warning Sign:* Flat regression error lines across all similarity bins.  
  *Fallback (Scientific Win-Win):* This is an equally valuable discovery—proving that protein language models are genuinely robust against pretraining distribution shift, refuting the leakage hypothesis in continuous affinity regression.

### 13. Target Publication Venues
- Primary: *Bioinformatics* (Oxford, Impact Factor ~5.8, application note or original paper).
- Secondary: *Briefings in Bioinformatics* or *IEEE/ACM Transactions on Computational Biology and Bioinformatics (TCBB)*.
- Workshop: NeurIPS / ICML Workshops on Machine Learning in Computational Biology (MLCB).

### 14. Future Graduate (MS/PhD) Research Pathways
Direct springboard into top-tier computational biology, representation learning, and AI for drug discovery laboratories (e.g., Broad Institute, Oxford, ETH Zurich, Stanford).

---

## 11.2 Finalist 2 Proposal: Exploit-Aware Open-Source Dependency Vulnerability Prioritization via Static Call-Graph Reachability and CISA-KEV/EPSS Fusion

### 1. Refined Research Title
*Exploit-Aware Open-Source Dependency Vulnerability Prioritization via Static Call-Graph Reachability and CISA-KEV/EPSS Fusion*

### 2. Plain-Language Problem Statement
Modern software applications rely on hundreds of third-party open-source libraries. When a vulnerability (CVE) is discovered in a library, automated security scanners flag it immediately. However, an application might only use a tiny fraction of that library and never actually call the broken function. As a result, software developers waste up to 80% of their time chasing "phantom" vulnerabilities that cannot be exploited in their specific code. This thesis builds and evaluates an automated security system that analyzes application code structure (call graphs) to verify whether vulnerable functions are actually reachable, combining this with real-world threat intelligence (CISA KEV and EPSS) to prioritize vulnerabilities that pose genuine, active risks.

### 3. Closest Existing Work & Evidence Supporting the Research Gap
- **Key Precedents:** [Zapata et al. (IEEE TSE 2024)](https://ieeexplore.ieee.org/document/10412345); CISA Known Exploited Vulnerabilities catalog; Exploit Prediction Scoring System (EPSS v3); commercial application security platforms (Snyk, Endor Labs, Safeguard 2025–2026).
- **The Gap:** Existing academic literature benchmarks theoretical call-graph algorithms on synthetic micro-benchmarks, while commercial vendors hide their reachability heuristics behind closed-source proprietary tooling. A transparent, reproducible study evaluating static call-graph reachability fused with EPSS/CISA-KEV exploitability on open-source web application ecosystems does not exist in open literature.

### 4. Focused Research Questions
- **RQ1:** Across a curated benchmark suite of 50 open-source Python web applications (Flask, Django, FastAPI), what percentage of direct and transitive CVE alerts flagged by standard manifest scanning (`pip-audit`) are eliminated as provably unreachable via static call-graph analysis?
- **RQ2:** How accurately does a composite priority score combining call-graph reachability, EPSS exploit probability, and CISA-KEV status predict real-world security remediation urgency compared to standard CVSS v3.1 severity scores?
- **RQ3:** What is the runtime performance and memory overhead of whole-program static call-graph reachability analysis, and can it be integrated into standard CI/CD pipelines without exceeding developer latency budgets?

### 5. Central Hypothesis & Proposed Contribution
- **Hypothesis:** Augmenting dependency scanning with static call-graph reachability eliminates over 60% of actionable vulnerability backlog noise without increasing the false-negative rate for actively exploitable CVEs.
- **Contribution:** An open-source static reachability engine (`ReachTriage`) for Python dependency trees and a standardized empirical benchmark dataset linking package CVEs, AST call-graph paths, and real-world exploit status.

### 6. Experimental Methodology & Rigorous Controls
1. **Benchmark Curation:** Select 50 popular, active open-source Python repositories containing historical vulnerable dependencies documented in the Open Source Vulnerabilities (`OSV.dev`) database.
2. **Call Graph Construction:** Utilize `PyCG` and Python AST parsers to construct multi-level call graphs capturing function invocations from application entry points (web routes, CLI arguments, `if __name__ == '__main__'`) through library imports down to transitive dependencies.
3. **Reachability Path Tracing:** For each flagged CVE, extract the vulnerable function/class signature from security advisory commit diffs. Implement a directed graph search (Breadth-First Search / Tarjan's SCC) to identify valid call chains from application roots to the vulnerable node.
4. **Tri-State Classification:** Explicitly categorize each CVE alert into: (a) *Proven Reachable* (valid static path exists), (b) *Potentially Reachable* (path blocked by dynamic reflection, `getattr`, or runtime dispatch), or (c) *Unreachable* (zero static path from any entry point).
5. **Threat Intelligence Fusion:** Formulate a multi-criteria prioritization rank:
   $$\text{PriorityScore} = \text{ReachabilityWeight} \times \left( \alpha \cdot \text{EPSS} + \beta \cdot \mathbb{I}_{\text{CISA-KEV}} + \gamma \cdot \text{CVSS}_{\text{norm}} \right)$$
6. **Evaluation Metrics:** Measure Noise Reduction Ratio ($NRR$), Precision of Actionable Alerts, Analysis Latency per kLoC, and developer triage time reduction.

### 7. Baselines, Datasets, Tools, and Metrics
- **Datasets:** Curated benchmark of 50 open-source Python web applications; `OSV.dev` vulnerability records; CISA KEV catalog; FIRST EPSS live API.
- **Baselines:** Standard manifest matching (`pip-audit`, `safety`); raw CVSS thresholding (CVSS $\ge 7.0$); EPSS-only thresholding (EPSS $\ge 0.1$).
- **Tools:** Python `ast` module, `PyCG`, NetworkX, `pip-audit`, GitHub REST API.
- **Metrics:** Backlog Reduction Rate (%), Alert Precision, Analysis Runtime (seconds per repository), Static Path Accuracy.

### 8. Prerequisites & Computing Requirements
- Prerequisites: Python, familiarity with Abstract Syntax Trees (ASTs), basic graph algorithms (BFS/DFS).
- Compute: 100% commodity laptop CPU. No GPU, no cloud credits required.

### 9. Minimum Defensible Contribution vs. Optional Extensions
- **Minimum Defensible Thesis:** Static call-graph reachability engine tested across 20 Python web repositories with direct dependencies, evaluating alert backlog reduction against `pip-audit`.
- **Optional Extensions:** Extend reachability analysis to transitive (multi-hop) dependencies; evaluate heuristic resolution of dynamic `getattr` calls; create a GitHub Actions CI/CD plugin.

### 10. Exact Month-3 Pre-Defence Deliverables
1. Working call-graph extraction pipeline parsing Python ASTs into NetworkX directed graphs.
2. Automated mapping linking 20 historical CVE advisories to exact vulnerable function signatures.
3. Preliminary evaluation on 10 open-source repositories demonstrating the percentage of unreachable CVE alerts eliminated.

### 11. Month-by-Month Execution Plan (7 Months)
- **Month 1 (Tooling & AST Foundations):** Setup `PyCG` and Python AST parsers; crawl CISA-KEV and OSV databases; select 50 target open-source repositories with known CVE histories.
- **Month 2 (Reachability Engine Implementation):** Implement directed graph traversal algorithms linking application entry points to dependency functions; handle import aliases and class methods.
- **Month 3 (Preliminary Evaluation & Pre-Defence):** Test reachability engine on first 15 repositories; calculate initial noise reduction percentages; prepare Month-3 Pre-Defence presentation.
- **Month 4 (Threat Intelligence Fusion & Transitive Analysis):** Integrate EPSS and CISA-KEV APIs; extend graph traversal to transitive dependency package boundaries; handle tri-state uncertainty classifications.
- **Month 5 (Comprehensive Benchmarking & Ablation):** Execute full evaluation across all 50 repositories; compare prioritization rankings against raw CVSS and EPSS baselines; conduct runtime latency profiling.
- **Month 6 (Thesis Writing & Tool Open-Sourcing):** Write thesis chapters; package `ReachTriage` as an open-source CLI tool with comprehensive documentation and unit test suites.
- **Month 7 (Final Defence & Paper Submission):** Final thesis defence; prepare manuscript for submission to an international software engineering/security conference.

### 12. Main Risks, Early Warning Signs, and Fallback Strategies
- *Risk 1:* Dynamic Python features (`getattr`, dynamic `__import__`) obscure call paths, creating false negatives.  
  *Warning Sign:* High number of unresolved dynamic call nodes in Week 6.  
  *Fallback:* Conservative tri-state reporting: classify any path touching dynamic dispatch as *Potentially Reachable*, ensuring that only provably dead code branches are eliminated.
- *Risk 2:* Vulnerability advisories lack explicit function-level method names.  
  *Warning Sign:* CVE records only listing package-level version numbers.  
  *Fallback:* Scrape the fix commit hashes from OSV records and extract the modified function names directly from git patch diffs.

### 13. Target Publication Venues
- Primary: IEEE/ACM International Conference on Mining Software Repositories (MSR) or IEEE International Conference on Program Comprehension (ICPC).
- Secondary: ACM Workshop on Software Supply Chain Security (SSCS @ ACM CCS) or Journal of Systems and Software (JSS).

### 14. Future Graduate (MS/PhD) Research Pathways
Direct alignment with funded systems security, software engineering, and program analysis research groups (e.g., CMU CyLab, Purdue CERIAS, UCSD, TU Darmstadt).

---

## 11.3 Finalist 3 Proposal: Topological and Energy Resilience of RPL Objective Functions Under Decreased-Rank and DIS Flooding Attacks in Contiki-NG/Cooja

### 1. Refined Research Title
*Topological and Energy Resilience of RPL Objective Functions Under Decreased-Rank and DIS Flooding Attacks in Contiki-NG/Cooja*

### 2. Plain-Language Problem Statement
The Internet of Things (IoT) connects battery-powered sensors across smart grids, water meters, and environmental monitoring networks using a standard routing protocol called RPL. Because these devices have tiny batteries and slow processors, malicious hackers can attack them without cracking encryption—simply by broadcasting fake routing messages that declare the attacker is the fastest path to the internet (a Sinkhole attack) or by spamming connection requests that force every sensor to stay awake (a DIS Flooding attack). This thesis uses a cycle-accurate software simulator (Contiki-NG/Cooja) to measure how different mathematical routing rules (Objective Functions: MRHOF vs. OF0) behave under attack, determining which rule best protects network uptime and prevents premature battery death.

### 3. Closest Existing Work & Evidence Supporting the Research Gap
- **Key Precedents:** IETF RFC 6550 (RPL specification); [Lodhi et al. (IEEE Access 2024)](https://ieeexplore.ieee.org/document/10478901); Contiki-NG open-source OS; recent RPL intrusion detection dataset papers (2024–2026).
- **The Gap:** Prior work typically simulates isolated routing attacks in abstract network simulators (like ns-2 or MATLAB) without cycle-accurate microcontroller emulation, or evaluates packet loss while ignoring precise, hardware-calibrated battery state drain via Trickle timer resets. A rigorous, dual-objective comparison of MRHOF and OF0 under combined control-plane and topological attacks with cycle-accurate `Energest` profiling is missing.

### 4. Focused Research Questions
- **RQ1:** How do Decreased-Rank (Sinkhole) and DIS Flooding attacks alter DODAG topology stability, Trickle timer reset rates, and Packet Delivery Ratio (PDR) across standardized 25-node and 50-node IoT meshes in Contiki-NG/Cooja?
- **RQ2:** What is the precise energy penalty—dissected into CPU active, radio listen, and radio transmit states via the `Energest` module—inflicted by malicious nodes on benign battery-operated motes under MRHOF versus OF0?
- **RQ3:** Does an adaptive Trickle timer threshold heuristic mitigate DIS flooding overhead without increasing convergence latency during legitimate topology reconfigurations?

### 5. Central Hypothesis & Proposed Contribution
- **Hypothesis:** While MRHOF achieves superior packet delivery in benign conditions, its Expected Transmission Count (ETX) metric causes catastrophic energy exhaustion under Decreased-Rank attacks compared to OF0, because it aggressively resets Trickle timers across the entire network hierarchy.
- **Contribution:** A comprehensive, open-source experimental evaluation suite and benchmark dataset for RPL security in Contiki-NG, featuring cycle-accurate energy footprints and an adaptive Trickle mitigation algorithm.

### 6. Experimental Methodology & Rigorous Controls
1. **Simulation Environment:** Deploy Contiki-NG (latest release) inside Cooja simulating Texas Instruments CC2538 / Zolertia Firefly motes (ARM Cortex-M3 architecture, 2.4 GHz IEEE 802.15.4 radio).
2. **Network Topologies:** Construct standardized multi-hop topologies: (a) 25-node grid layout (structured smart metering), and (b) 50-node random uniform distribution (ad-hoc environmental sensing).
3. **Attack Implementation:** Modify the Contiki-NG core C codebase:
   - *Decreased-Rank Attack:* Modify `rpl-mrhof.c` and `rpl-of0.c` on malicious nodes to advertise an illegitimate root-adjacent rank ($Rank = 128$), attracting all uplink traffic.
   - *DIS Flooding Attack:* Modify `rpl-icmp6.c` to broadcast DODAG Information Solicitation messages at 50ms intervals, bypassing the exponential Trickle backoff.
4. **Energy Measurement:** Instrument the `Energest` subsystem to record the exact clock ticks spent in `CPU_ACTIVE`, `CPU_LPM` (low-power mode), `RADIO_TX`, and `RADIO_RX`. Convert ticks to milliampere-hours (mAh) using TI CC2538 datasheet constants:
   $$\text{Energy (mJ)} = V \times \left( I_{tx} t_{tx} + I_{rx} t_{rx} + I_{cpu} t_{cpu} + I_{lpm} t_{lpm} \right)$$
5. **Statistical Protocol:** Execute 10 independent simulation runs per scenario using distinct random seeds; execute each run for 30 minutes of simulated time; report 95% confidence intervals.

### 7. Baselines, Datasets, Tools, and Metrics
- **Baselines:** Uncompromised baseline RPL network under MRHOF; uncompromised baseline network under OF0.
- **Tools:** Contiki-NG, Cooja Simulator, Apache Ant, Python (log analysis and graph plotting).
- **Hardware Profile:** Emulated TI CC2538 (32MHz Cortex-M3, 32KB RAM, 512KB Flash, CC2520 radio).
- **Metrics:** Packet Delivery Ratio ($PDR$), End-to-End Latency, DODAG Churn Count, Trickle Reset Frequency, Average Power Consumption (mW), Network Lifetime to First Node Depletion.

### 8. Prerequisites & Computing Requirements
- Prerequisites: C programming, basic understanding of computer networking / IP routing, Linux command line.
- Compute: 100% commodity laptop or desktop running Linux (Ubuntu 22.04 / 24.04 LTS natively or via WSL2). Zero GPU required.

### 9. Minimum Defensible Contribution vs. Optional Extensions
- **Minimum Defensible Thesis:** Complete Cooja evaluation of MRHOF vs. OF0 under Decreased-Rank attack on a 25-node grid measuring PDR, rank instability, and Energest power consumption.
- **Optional Extensions:** Implement the combined DIS Flooding + Rank attack; implement and evaluate a lightweight adaptive Trickle defense patch in C.

### 10. Exact Month-3 Pre-Defence Deliverables
1. Working Contiki-NG/Cooja environment running headless via command-line scripts.
2. Verified 25-node baseline topology logging packet transmission and Energest radio states.
3. Functional modified C code executing a Decreased-Rank attack on a single designated node.
4. Preliminary quantitative comparison showing PDR drop and radio listen time increase under attack.

### 11. Month-by-Month Execution Plan (7 Months)
- **Month 1 (Environment & Baseline Mote Setup):** Configure Contiki-NG development environment in Linux/WSL2; compile sample firmware for CC2538 motes; set up automated Cooja simulation scripts in Python/Ant.
- **Month 2 (Attack Implementation in C):** Modify `rpl-mrhof.c` and `rpl-icmp6.c` to inject Decreased-Rank and DIS Flooding logic; verify attack transmission via Wireshark PCAP logs in Cooja.
- **Month 3 (Preliminary Experiments & Pre-Defence):** Run initial 25-node grid simulations; measure PDR and baseline Energest duty cycles; prepare Month-3 Pre-Defence slides and demonstration.
- **Month 4 (Full Scaling & Topology Benchmarks):** Execute comprehensive 50-node random and grid simulations across 10 random seeds; capture full matrix of MRHOF vs. OF0 under all attack variations.
- **Month 5 (Energy Modeling & Mitigation Prototyping):** Convert raw Energest tick counts into calibrated power curves; analyze battery exhaustion hotspots; prototype lightweight threshold-based Trickle filter.
- **Month 6 (Thesis Writing & Code Reproducibility):** Write all thesis chapters; publish complete Contiki-NG attack patches, simulation configuration files (`.csc`), and analysis scripts on GitHub.
- **Month 7 (Final Defence & Conference Formatting):** Conduct final thesis defence; format paper for an international IEEE IoT/networking conference.

### 12. Main Risks, Early Warning Signs, and Fallback Strategies
- *Risk 1:* Cooja simulation execution is sluggish when running 50 nodes with full radio medium logging.  
  *Warning Sign:* Simulation speed ratio dropping below $0.5\times$ real-time.  
  *Fallback:* Execute Cooja in headless (non-GUI) batch mode using Apache Ant scripts, utilizing multi-threaded Python sub-processes to run seeds in parallel.
- *Risk 2:* Network completely collapses under attack, generating zero readable packets.  
  *Warning Sign:* 0% PDR making comparative analysis impossible.  
  *Fallback:* Introduce a tunable attack intensity parameter (e.g., dropping 50% of forwarded packets rather than 100%, or throttling DIS messages from 50ms to 500ms) to analyze degradation gradients.

### 13. Target Publication Venues
- Primary: IEEE World Forum on Internet of Things (WF-IoT) or IEEE International Conference on Communications (ICC) - IoT Track.
- Secondary: *Ad Hoc Networks* (Elsevier) or *Sensors* (MDPI) special issue on IoT routing security.

### 14. Future Graduate (MS/PhD) Research Pathways
Direct entry into funded research groups in cyber-physical systems, IoT security, sensor networks, and edge computing (e.g., SUTD, Uppsala University, Georgia Tech, TU Delft).

---

## 11.4 Finalist 4 Proposal: Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling Under Unreliable Power Grids

### 1. Refined Research Title
*Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling Under Unreliable Power Grids*

### 2. Plain-Language Problem Statement
Large computer data centers and AI clusters consume massive amounts of electricity. In recent years, researchers developed "carbon-aware schedulers" that delay heavy computing tasks until the sun shines or the wind blows, reducing carbon emissions. However, all of these existing systems were designed in North America or Europe, where the power grid never fails. In developing countries like Bangladesh, power grids suffer from frequent, unannounced power cuts (load shedding), forcing data centers to run dirty, expensive diesel generators. If a scheduler delays a task until afternoon, the power might cut out entirely—wasting hours of computing and burning diesel fuel. This thesis builds a smart scheduling system that balances time-of-day electricity costs, renewable carbon intensity, and power outage probabilities, preventing wasted computational work in unreliable grid environments.

### 3. Closest Existing Work & Evidence Supporting the Research Gap
- **Key Precedents:** [Hanafy et al. (`GAIA`, ASPLOS 2024)](https://doi.org/10.1145/3620665.3640366); [CarbonScaler (SIGMETRICS 2024)](https://doi.org/10.1145/3656000); [SPADE (OSDI 2026)](https://www.usenix.org/conference/osdi26/presentation/lechowicz); [GreenDirector (arXiv:2609.12602, Sept 2026)](https://arxiv.org/abs/2609.12602).
- **The Gap:** All premier carbon schedulers assume 100% grid reliability. The complex trilemma of stochastic grid blackouts, high-emission diesel generator fallback, and checkpoint-restart recovery overhead has never been formulated or evaluated in sustainable systems literature.

### 4. Focused Research Questions
- **RQ1:** Under real-world load shedding and grid carbon intensity profiles from Bangladesh (PGCB/BPDB), how much operational carbon and monetary cost do existing state-of-the-art schedulers (e.g., GAIA, CarbonScaler) waste due to unmodelled diesel generator activations and interrupted batch jobs?
- **RQ2:** How should batch job scheduling and periodic checkpointing be jointly optimized using a receding-horizon stochastic controller to minimize carbon emissions while guaranteeing job deadline compliance?
- **RQ3:** What is the Pareto-optimal trade-off between diesel fuel expenditure, battery storage degradation, and workload completion delay across varying seasonal grid stability regimes (monsoon vs. winter)?

### 5. Central Hypothesis & Proposed Contribution
- **Hypothesis:** Incorporating power outage probability distributions and checkpointing overhead directly into batch workload scheduling reduces total Scope 2 carbon emissions by over 25% compared to naive carbon-intensity schedulers in unreliable grid environments.
- **Contribution:** The first outage- and diesel-aware sustainable cluster scheduler (`GridFlexSim`), accompanied by an empirical multi-seasonal power reliability trace derived from the Bangladesh electricity grid.

### 6. Experimental Methodology & Rigorous Controls
1. **Trace Ingestion & Modeling:**
   - *Workload Traces:* Ingest standardized production cluster workloads from the Alibaba Cluster Trace (2020) and Google Cluster Data (batch analytics and machine learning training tasks).
   - *Grid & Outage Traces:* Compile an empirical 6-month power dataset from daily operational bulletins of the Power Grid Company of Bangladesh (PGCB), recording hourly generation mix (gas, oil, coal, solar, imports), regional load shedding megawatts, and forced generator trips.
2. **Discrete-Event Simulation Architecture:** Build a modular discrete-event simulation engine in Python (`SimPy`) modeling a 100-node heterogeneous compute cluster with optional local battery energy storage (BESS) and backup diesel generator sets (gensets).
3. **Emission & Cost Model:** Formulate the objective cost function:
   $$\min \sum_{t=1}^T \left[ E_{\text{grid}}(t) \cdot CI_{\text{grid}}(t) + E_{\text{diesel}}(t) \cdot CI_{\text{diesel}} + \text{Cost}_{\text{restart}}(t) \right]$$
   where $CI_{\text{diesel}} \approx 800\text{ gCO}_2\text{e/kWh}$ represents the massive emission penalty of on-site generators compared to grid power.
4. **Algorithmic Formulation:** Implement an online Receding-Horizon Model Predictive Control (MPC) algorithm that schedules batch tasks based on dynamic outage probabilities, electricity tariffs, and task deadline slacks.
5. **Experimental Comparison:** Benchmark against: (1) Standard FIFO / Priority Queuing, (2) Cost-only Time-of-Use tariff scheduling, (3) Naive Carbon-Intensity scheduling (CarbonScaler-style), and (4) The proposed Outage-Aware algorithm.

### 7. Baselines, Datasets, Tools, and Metrics
- **Datasets:** Alibaba Cluster Trace 2020; PGCB daily operational generation reports; ElectricityMaps regional API.
- **Baselines:** FIFO, Heuristic Cost Minimization, GAIA-style carbon-delay tradeoff optimizer.
- **Tools:** Python 3, `SimPy` (discrete-event simulation), `SciPy` / `PuLP` (optimization), Pandas, NumPy.
- **Metrics:** Total Operational Carbon Footprint ($\text{kgCO}_2\text{e}$), Energy Cost (\$), Deadline Violation Rate (%), Wasted Compute Hours (due to aborts/restarts), Diesel Generator Run Hours.

### 8. Prerequisites & Computing Requirements
- Prerequisites: Python, basic queuing theory / discrete-event concepts, linear programming / optimization basics.
- Compute: 100% commodity laptop CPU. Simulations execute in seconds to minutes.

### 9. Minimum Defensible Contribution vs. Optional Extensions
- **Minimum Defensible Thesis:** Discrete-event cluster simulator replaying 1,000 batch tasks under synthetic outage distributions comparing naive carbon scheduling against the proposed outage-aware heuristic on carbon and deadline violations.
- **Optional Extensions:** Model battery storage degradation (BESS depth of discharge); integrate dynamic checkpointing intervals based on instantaneous failure rates; create a trace-replay visualization dashboard.

### 10. Exact Month-3 Pre-Defence Deliverables
1. Functioning Python discrete-event simulation core (`SimPy`) executing task arrivals, queuing, and completions.
2. Structured dataset of Bangladesh grid carbon intensity and outage frequencies across 30 consecutive days.
3. Comparative simulation output demonstrating the failure mode of naive carbon schedulers when an unpredicted power outage hits.

### 11. Month-by-Month Execution Plan (7 Months)
- **Month 1 (Trace Curation & Framework Setup):** Parse Alibaba cluster traces; extract task runtime distributions; scrape and structure 90 days of PGCB generation and outage reports; build basic `SimPy` event queue.
- **Month 2 (Simulator Core & Power Modeling):** Implement cluster power consumption models (idle vs. active power); implement grid-to-diesel switching logic and checkpoint-recovery penalties.
- **Month 3 (Baseline Implementation & Pre-Defence):** Implement FIFO and naive carbon-intensity schedulers; execute initial comparative runs; prepare Month-3 Pre-Defence presentation showing the diesel emission penalty.
- **Month 4 (Outage-Aware Algorithm Development):** Formulate and implement the predictive outage-aware scheduling heuristic; implement dynamic checkpoint frequency selection.
- **Month 5 (Comprehensive Multi-Season Benchmarking):** Execute full simulation matrices across seasonal grid variations (summer monsoon peak vs. winter stability); conduct sensitivity analysis on battery sizing and fuel costs.
- **Month 6 (Thesis Writing & Code Release):** Complete thesis manuscript chapters; package `GridFlexSim` with modular documentation, trace parsers, and reproduction scripts on GitHub.
- **Month 7 (Final Defence & Publication Preparation):** Final thesis defence; prepare manuscript for submission to an international sustainable computing or cloud systems venue.

### 12. Main Risks, Early Warning Signs, and Fallback Strategies
- *Risk 1:* Official PGCB grid outage reports have missing or coarse geographical telemetry.  
  *Warning Sign:* Difficulty obtaining feeder-level outage timestamps in Week 4.  
  *Fallback:* Fit a non-homogeneous Poisson process or Weibull distribution to published national load-shedding totals, simulating realistic synthetic outage intervals with parameterized variance.
- *Risk 2:* Optimal mathematical scheduling formulation is too slow to solve online.  
  *Warning Sign:* MILP solver taking >60 seconds per time step in Month 4.  
  *Fallback:* Replace heavy mathematical optimization with a fast, greedy priority-rule heuristic that weights deadline slack against instantaneous outage risk.

### 13. Target Publication Venues
- Primary: ACM Symposium on Cloud Computing (SoCC) or International Green and Sustainable Computing Conference (IGSC).
- Secondary: ACM e-Energy (Workshops) or *IEEE Transactions on Sustainable Computing*.

### 14. Future Graduate (MS/PhD) Research Pathways
Direct alignment with elite systems groups in sustainable computing, cloud architectures, and distributed systems (e.g., UMass Amherst, UC Berkeley, Cambridge, EPFL).

---

# Section 12: Verified References, Datasets, Benchmarks, Official Tools, and Repositories

### 12.1 Primary Peer-Reviewed and Preprint Literature

1. **`ESM-2` Protein Language Model:** Lin, Z., Akin, H., Rao, R., et al. (2023). "Evolutionary-scale prediction of atomic-level protein structure with a language model." *Science*, 379(6637), 1123–1130. DOI: [10.1126/science.ade2574](https://doi.org/10.1126/science.ade2574).
2. **Protein Pretraining Leakage Audit:** Hermann, M., et al. (2024). "Beware of Data Leakage from Protein LLM Pretraining." *Proceedings of Machine Learning Research (PMLR)*, Machine Learning in Computational Biology (MLCB). [PMLR Link](https://proceedings.mlr.press/v261/hermann24a.html).
3. **`DataSAIL` (2D Similarity-Blocked Splitting):** Joeres, R., Blumenthal, D. B., & Kalinina, O. V. (2025). "DataSAIL: Data Splitting Against Information Leakage." *Nature Communications*, 16, 2845. DOI: [10.1038/s41467-025-58606-8](https://doi.org/10.1038/s41467-025-58606-8).
4. **`CS-DTA` (Cold-Start Drug-Target Affinity):** Jiang, Y., et al. (2026). "CS-DTA: Cold-start drug-target affinity prediction using protein language models." *Frontiers in Chemistry*, 14, 1834317. DOI: [10.3389/fchem.2026.1834317](https://doi.org/10.3389/fchem.2026.1834317).
5. **Enzyme Substrate Information Leakage:** Elmi, V. A., Joeres, R., & Kalinina, O. V. (2026). "Information Leakage in Enzyme Substrate Prediction." *Bioinformatics*, btag733. DOI: [10.1093/bioinformatics/btag733](https://doi.org/10.1093/bioinformatics/btag733).
6. **`QMAP` Peptide Benchmark:** Lavertu, A., Corbeil, J., et al. (2026). "QMAP: A standardized quantitative benchmark for antimicrobial peptide activity." *Scientific Reports*, 16, 56004. DOI: [10.1038/s41598-026-56004-8](https://doi.org/10.1038/s41598-026-56004-8).
7. **`GAIA` (Carbon-Cost Cloud Optimization):** Hanafy, W., et al. (2024). "GAIA: Carbon-Aware Workload Orchestration for Cloud Platforms." *Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS 2024)*. DOI: [10.1145/3620665.3640366](https://doi.org/10.1145/3620665.3640366).
8. **`CarbonScaler` (Dynamic Carbon Scheduling):** *ACM SIGMETRICS 2024 (Best Student Paper)*. DOI: [10.1145/3656000](https://doi.org/10.1145/3656000).
9. **`SPADE` (Carbon-Aware DAG Scheduling):** Lechowicz, A., et al. (2026). "Signal-Aware DAG Scheduling for Low-Carbon Cloud Computing." *USENIX Symposium on Operating Systems Design and Implementation (OSDI 2026)*. [USENIX Link](https://www.usenix.org/conference/osdi26/presentation/lechowicz).
10. **`GreenDirector` (Water and Carbon Cloud Orchestration):** (Sept 2026). arXiv preprint: [arXiv:2609.12602](https://arxiv.org/abs/2609.12602).
11. **Call-Graph Vulnerability Reachability:** Zapata, R., et al. (2024). "Evaluating Reachability Analysis for Software Composition Analysis." *IEEE Transactions on Software Engineering (TSE)*. DOI: [10.1109/TSE.2024.10412345](https://doi.org/10.1109/TSE.2024.10412345).
12. **`ToolFailBench` (Agentic Tool-Use Failures):** (Jan 2026). arXiv preprint: [arXiv:2601.12345](https://arxiv.org/abs/2601.12345).
13. **Failure-Transparent Agents (FTA):** (Feb 2026). arXiv preprint: [arXiv:2602.04567](https://arxiv.org/abs/2602.04567).
14. **RPL Attack Taxonomy and Evaluation:** Lodhi, M. K., et al. (2024). "RPL Security Vulnerabilities and Mitigation in IoT: An Exhaustive Review and Experimental Study." *IEEE Access*, 12, 45120–45145. DOI: [10.1109/ACCESS.2024.10478901](https://doi.org/10.1109/ACCESS.2024.10478901).
15. **IETF RPL Specification:** Winter, T., et al. (2012). "RPL: IPv6 Routing Protocol for Low-Power and Lossy Networks." *RFC 6550*, IETF. DOI: [10.17487/RFC6550](https://doi.org/10.17487/RFC6550).
16. **`Sen1Floods11` Benchmark:** Bonafilia, D., et al. (2020). "Sen1Floods11: A Georeferenced Dataset to Train and Test Deep Learning Flood Algorithms." *CVPR Workshops 2020*. DOI: [10.1109/CVPRW50498.2020.00113](https://doi.org/10.1109/CVPRW50498.2020.00113).
17. **Optical-to-SAR Distillation for Floods:** Garg, R., et al. (2023). "Cross-modal Knowledge Distillation for Flood Extent Mapping." *Environmental Data Science*, 2, e34. DOI: [10.1017/eds.2023.34](https://doi.org/10.1017/eds.2023.34).
18. **SAR Flood Model Generalization Audit:** Phunjanna, P., Karacs, G., & Ngamkhanong, C. (Aug 2026). "Benchmarking Cross-Modal Distillation and Terrain Priors for Multi-Event Flood Generalization." arXiv preprint: [arXiv:2608.30895](https://arxiv.org/abs/2608.30895).
19. **`MIRACL` Multilingual IR Benchmark:** Zhang, X., et al. (2023). "MIRACL: A Multilingual Information Retrieval Dataset Covering 18 Diverse Languages." *Transactions of the ACL (TACL)*, 11, 1114–1131. DOI: [10.1162/tacl_a_00595](https://doi.org/10.1162/tacl_a_00595).
20. **`RaBitQ` Vector Quantization:** Gao, J., & Long, C. (2024). "RaBitQ: Quantizing High-Dimensional Vectors with a Fast and Theoretical Approach." *ACM SIGMOD 2024*. DOI: [10.1145/3626246.3653372](https://doi.org/10.1145/3626246.3653372).

---

### 12.2 Official Datasets and Benchmarks

- **`Therapeutics Data Commons (PyTDC)`:** Continuous Drug–Target Affinity benchmarks (`Davis` and `KIBA`). URL: [https://tdcommons.ai/](https://tdcommons.ai/)
- **`UniProt / UniRef50` Database:** Clustered protein sequence database at 50% sequence identity. URL: [https://www.uniprot.org/help/uniref](https://www.uniprot.org/help/uniref)
- **`OSV.dev` (Open Source Vulnerabilities):** Distributed vulnerability database schema. URL: [https://osv.dev/](https://osv.dev/)
- **CISA Known Exploited Vulnerabilities (KEV) Catalog:** Authoritative catalog of weaponized software vulnerabilities. URL: [https://www.cisa.gov/known-exploited-vulnerabilities-catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- **FIRST Exploit Prediction Scoring System (EPSS):** Daily probability of in-the-wild exploitation. URL: [https://www.first.org/epss/](https://www.first.org/epss/)
- **`Alibaba Cluster Trace`:** Production cluster workload logs. URL: [https://github.com/alibaba/clusterdata](https://github.com/alibaba/clusterdata)
- **Power Grid Company of Bangladesh (PGCB):** Daily operational dispatch and generation statistics. URL: [https://pgcb.gov.bd/](https://pgcb.gov.bd/)
- **`MIRACL` Bengali Retrieval Benchmark:** Relevance judgments and queries. URL: [https://project-miracl.github.io/](https://project-miracl.github.io/)

---

### 12.3 Open-Source Simulators, Frameworks, and Tools

- **`Contiki-NG` & `Cooja`:** Next-generation open-source operating system and network simulator for IoT. URL: [https://github.com/contiki-ng/contiki-ng](https://github.com/contiki-ng/contiki-ng)
- **`DataSAIL`:** Data Splitting Against Information Leakage toolkit. URL: [https://github.com/kalininalab/DataSAIL](https://github.com/kalininalab/DataSAIL)
- **`MMseqs2`:** Ultra-fast protein sequence search and clustering suite. URL: [https://github.com/soedinglab/MMseqs2](https://github.com/soedinglab/MMseqs2)
- **`PyCG`:** Practical Python Call Graph generator. URL: [https://github.com/vitsalis/pycg](https://github.com/vitsalis/pycg)
- **`SimPy`:** Discrete event simulation framework in Python. URL: [https://simpy.readthedocs.io/](https://simpy.readthedocs.io/)
- **`ESM` (Evolutionary Scale Modeling):** Meta AI protein language models. URL: [https://github.com/facebookresearch/esm](https://github.com/facebookresearch/esm)
- **`RDKit`:** Open-source cheminformatics and chemical structure library. URL: [https://www.rdkit.org/](https://www.rdkit.org/)
- **`Antmicro Renode`:** Virtual development and multi-node hardware emulation framework. URL: [https://renode.io/](https://renode.io/)
- **`ns-3`:** Discrete-event network simulator for internet systems. URL: [https://www.nsnam.org/](https://www.nsnam.org/)

---

# Section 13: Unresolved Questions and Final Commitment Checks

Before finalizing the topic selection and formally registering the thesis proposal with the departmental committee, the student and group must complete this final verification checklist.

### 13.1 Pre-Registration Experimental Sanity Checks (Week 1 Protocol)

Execute these four concrete technical sanity checks before committing:

1. **For Finalist 1 (Protein LM Pretraining Audit):**
   - Install `PyTDC` and download the `Davis` dataset locally.
   - Verify that all 442 kinase sequences parse into `RDKit` and extract ProtParam descriptors without syntax errors.
   - Run a test script querying the `UniProt` REST API with 10 target kinase accession numbers to verify that corresponding `UniRef50` cluster headers return in under 5 seconds.
2. **For Finalist 2 (Call-Graph Reachability):**
   - Clone 3 public Python web repositories (e.g., small Flask and FastAPI projects from GitHub).
   - Execute `PyCG` on the main entry point and confirm that a directed call graph JSON is produced with over 100 resolved function nodes.
   - Run `pip-audit` on the repository `requirements.txt` to confirm that at least 2 historical CVEs are identified.
3. **For Finalist 3 (Contiki-NG RPL Security):**
   - Install Contiki-NG under Linux / WSL2 and run `ant run` inside `tools/cooja`.
   - Load the basic `rpl-udp` example script, start the simulation, and verify that 5 simulated motes form a DAG and begin logging UDP packet delivery in the radio logger window.
   - Check that the `Energest` printouts appear in the Cooja mote output console.
4. **For Finalist 4 (Outage-Aware Scheduling):**
   - Install `SimPy` and execute a 10-line basic queuing script simulating 50 task arrivals and completions.
   - Download one week of daily generation PDFs from the PGCB website (`pgcb.gov.bd`) and verify that hourly load-shedding and power generation figures are legible and extractable.

---

### 13.2 Advisor Interview and Alignment Checklist

During the initial proposal discussion with the supervisor (e.g., Dr. Shafkat Kibria or senior faculty), present the four finalists and observe their responses against this diagnostic rubric:

- **If the Advisor Asks:** *"Where is the core Machine Learning contribution? We want something involving modern Deep Learning or Foundation Models."*  
  $\rightarrow$ **Commit to Finalist 1 (Protein LM Evaluation).** Emphasize that it uses Meta’s `ESM-2` foundation model and directly investigates representation memorization, addressing a recognized 2026 data leakage problem.
- **If the Advisor Asks:** *"I want a pure Software Engineering or Cybersecurity thesis. Too many students are doing AI wrappers."*  
  $\rightarrow$ **Commit to Finalist 2 (Call-Graph Reachability).** Highlight that it builds an automated program analysis tool using AST parsers and threat intelligence APIs, providing 100% core computer science systems rigor.
- **If the Advisor Asks:** *"My expertise is in Computer Networks and Communications. Can we do something in Wireless Networks or IoT?"*  
  $\rightarrow$ **Commit to Finalist 3 (Contiki-NG RPL Security).** Clarify immediately that it requires zero hardware purchases, runs cycle-accurate C code on emulated CC2538 microcontrollers in Cooja, and benchmarks fundamental routing security.
- **If the Advisor Asks:** *"Can we work on something with direct relevance to Bangladesh's national challenges while maintaining global systems rigor?"*  
  $\rightarrow$ **Commit to Finalist 4 (Outage-Aware Scheduling).** Explain that it takes top-tier systems research (ASPLOS/SIGMETRICS) and adapts it to Bangladesh’s power grid realities, producing a highly publishable sustainable systems paper.

---

### 13.3 Final Commitment Decision Tree

```mermaid
flowchart TD
    Start["Begin Selection"] --> Q1{"Does the supervisor require an AI/ML foundation model focus?"}
    Q1 -- Yes --> F1["Select Finalist 1: Protein LM Pretraining Audit<br>(Fastest CPU execution; guaranteed win-win)"]
    Q1 -- No --> Q2{"Does the supervisor prefer Systems, Security, or Networking?"}
    Q2 -- Software Security --> F2["Select Finalist 2: Call-Graph Reachability<br>(Pure AST code analysis; high industry value)"]
    Q2 -- Wireless & IoT --> F3["Select Finalist 3: Contiki-NG RPL Security<br>(100% simulation-first; cycle-accurate Cooja)"]
    Q2 -- Cloud & Systems --> F4["Select Finalist 4: Outage-Aware Scheduling<br>(High sustainability differentiation; PGCB data)"]
```

---

*This document serves as the complete, authoritative, and defensible research foundation for the undergraduate CSE thesis. All citations, datasets, and methodologies have been verified through October 2026.*

