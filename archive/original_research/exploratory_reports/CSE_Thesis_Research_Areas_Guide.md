# Choosing a Final-Year CSE Thesis Topic: A Research-Grounded Guide

*Prepared for a final-year undergraduate CSE student aiming for a globally relevant, publishable thesis and strong Master's/PhD applications. Based on a review of recent (2024–2026) papers, conference proceedings, and survey literature across 18 specific research directions, deliberately avoiding generic "AI," "ML," "Cybersecurity," or "Blockchain" framings in favor of concrete subfields.*

---

## How to read this document

Each of the 18 areas below follows the same 14-point structure you requested. After the areas, you'll find a **comparative trade-off table**, and finally **5–8 top picks** with reasoning. Conference acceptance rates and venue names are given where I found reliable current figures; where a figure wasn't available, I say so rather than inventing one. Sources are linked inline.

---

## 1. Post-Quantum Cryptography (PQC) Migration & Cryptographic Agility

**Research problem.** Nearly all current internet security (TLS, SSH, VPNs, digital signatures) relies on RSA/ECC, which a sufficiently powerful quantum computer could break using Shor's algorithm. NIST finalized its first PQC standards in August 2024, but migrating the world's software, protocols, certificates, and hardware to quantum-resistant algorithms is an enormous, unsolved *systems and engineering* problem, not just a cryptography problem.

**Why it matters now.** NIST has finalized initial post-quantum standards and is actively supporting migration through implementation guidance, and the U.S. National Cyber Strategy and Executive Order 14306 explicitly direct federal systems to prepare for the quantum transition, with parallel initiatives in Canada, the EU, Singapore, India, Korea, and China ([R Street Institute](https://www.rstreet.org/research/post-quantum-cryptography-migration-in-the-united-states-managing-risk-and-advancing-cyber-readiness-in-critical-infrastructure/); [Global Readiness paper](https://arxiv.org/pdf/2609.18477)). Recent modeling suggests large enterprises may need 12–15+ years for full migration, while some estimates place a cryptographically relevant quantum computer as early as 2028–2030 — a real "harvest now, decrypt later" risk window ([Enterprise Migration Timeline study, Computers 2026](https://doi.org/10.3390/computers15010009)).

**Why it will stay important.** Migration is a multi-decade, multi-layered undertaking (protocols → libraries → hardware → certificates → key management), so there will be years of unresolved sub-problems: hybrid schemes, performance overhead on constrained devices, agility frameworks, and re-certification of safety-critical systems.

**Current activity and maturity.** Very active but still early-stage in deployment; strong in surveys/frameworks, weaker in large-scale empirical measurement (e.g., "Mind the Gap: Policy vs Reality in Post-Quantum TLS Deployment," 2025, [arXiv:2607.29005](https://arxiv.org/pdf/2607.29005)).

**Influential recent work.** NIST FIPS 203/204/205 standards; SoK-style implementation surveys (e.g., "SoK: Post-Quantum Cryptography Implementation in Software," [arXiv:2606.04669](https://arxiv.org/pdf/2606.04669)); Cloudflare's "State of the Post-Quantum Internet 2025" measurement; sector-specific studies (PQC for IoT, PQC for 6G authentication, PQC for blockchain).

**Venues.** IEEE S&P, USENIX Security, ACM CCS, NDSS (top security venues, historically ~15–19% acceptance); IEEE Access, Computers (MDPI), Cryptology ePrint Archive (fast dissemination, not peer-reviewed); SIGCSE for PQC-education angles.

**Competitiveness.** High at top venues (S&P/CCS/USENIX Security are highly selective, typically well under 20% acceptance); moderate-to-accessible at applied/measurement/survey level suitable for undergraduates, and in specialized workshops (e.g., MAgiCS — Migration and Agility in Cryptographic Systems).

**Undergraduate thesis potential.** Strong — a measurement study (e.g., "how many top-N websites/servers in Bangladesh or South Asia support hybrid PQC TLS today?") is original, feasible, and genuinely useful, since almost no such regional measurement studies exist yet.

**Grad-school/scholarship value.** High — PQC sits at the intersection of theory and systems, is a named US/EU strategic priority, and shows you can engage with both cryptographic rigor and real deployment/systems thinking.

**Bangladesh relevance.** Direct: assessing PQC readiness of Bangladeshi banks, government portals, and telecom infrastructure would be a novel, policy-relevant, and completely unstudied empirical contribution.

**Possible thesis directions.**
- Empirical PQC-TLS adoption scan of a national or regional web/DNS/e-government surface.
- Performance/energy benchmarking of PQC algorithms (Kyber/Dilithium/SPHINCS+) on constrained IoT hardware.
- A cryptographic agility framework/library for legacy embedded systems.
- Hybrid classical+PQC handshake latency analysis for mobile networks.

**Skills/resources/difficulty.** Applied cryptography, C/Rust/Go, networking (TLS internals), basic number theory/lattices for theory-leaning versions; a laptop + cloud VM suffices for measurement work. Difficulty: Medium (measurement/benchmarking) to Hard (new protocol design).

**Limitations/risks.** Deep protocol-design contributions require strong math background you may not have time to build in one semester; the "easy" measurement-style thesis is valuable but less theoretically novel, so pair it with a clear methodological contribution to stand out.

---

## 2. Digital Forensics for Cloud-Native, Containerized & IoT Systems

**Research problem.** Traditional digital forensics assumes a persistent disk you can image. Modern systems — Kubernetes pods, serverless functions, ephemeral containers, and resource-constrained IoT devices — often leave no persistent forensic trace after termination, and evidence is scattered across multiple cloud tenants/jurisdictions. How do you reconstruct "what happened" when the artifact disappears in seconds and logs are the *only* trace?

**Why it matters now.** Ransomware, supply-chain attacks, and cloud misconfigurations increasingly target ephemeral and ephemeral-adjacent infrastructure; incident responders report that standard forensic tooling (built for static disks) fails against container/serverless workloads. Consumer and industrial IoT deployment continues to expand the attack surface with devices that have no forensic logging by design.

**Why it will remain important.** As long as compute keeps moving toward ephemeral, distributed, and edge-deployed forms (a structural trend, not a fad), "forensic-readiness by design" will remain an open systems problem — this is infrastructural, not trend-driven.

**Current activity and maturity.** Active but comparatively under-served relative to cloud security broadly; still forming standard methodologies (NIST has cloud forensics guidance drafts but no finalized universal standard for container/serverless forensics).

**Influential/representative work.** DFRWS (Digital Forensics Research Workshop) proceedings on container and cloud forensics; NIST IR 8006 (Cloud Computing Forensic Science Challenges); IoT forensic frameworks published in *Forensic Science International: Digital Investigation*.

**Venues.** DFRWS (US/EU), IEEE S&P and USENIX Security (forensics-adjacent papers), *Digital Investigation* / *Forensic Science International: Digital Investigation* journal, ACM CCS workshops (e.g., CCSW – Cloud Computing Security Workshop).

**Competitiveness.** Moderate — DFRWS and specialized forensics venues are less oversubscribed than mainstream security (CCS/S&P), making this a comparatively realistic path to a first publication as an undergraduate, while still being taken seriously by grad admissions committees.

**Undergraduate thesis potential.** Strong — you can build a working forensic-artifact-collection tool for a specific ephemeral platform (e.g., Docker/Kubernetes/AWS Lambda) and empirically evaluate what evidence survives termination under different configurations; this is concrete, buildable, and demonstrably novel in scope.

**Grad-school/scholarship value.** Good — shows systems-building plus security reasoning; less "hyped" than mainstream ML security but valued by systems/security faculty since it fills a real methodological gap.

**Bangladesh relevance.** High: Bangladesh's growing fintech, mobile banking (bKash/Nagad-style systems), and government cloud migration create real incident-response needs; local digital forensics capacity and legal-technical frameworks (Digital Security Act enforcement, cybercrime tribunals) are underdeveloped, so applied forensic tooling has direct local value alongside global relevance.

**Possible thesis directions.**
- A logging/telemetry framework that preserves forensic evidence from serverless functions before teardown.
- Comparative forensic analysis of container runtimes (Docker vs. containerd vs. gVisor) under attack simulation.
- IoT firmware forensic acquisition pipeline for a specific class of consumer/industrial device.
- Chain-of-custody framework for multi-tenant cloud evidence across jurisdictions.

**Skills/resources/difficulty.** Linux internals, containers/Kubernetes, basic malware/attack simulation, some legal-framework reading. Cloud free-tier credits (AWS/GCP/Azure academic programs) are usually sufficient. Difficulty: Medium.

**Limitations/risks.** Legal/ethical care is required if you use real malware samples; the field lacks unified benchmarks, so you'll need to justify your own evaluation methodology carefully.

---

## 3. Zero-Knowledge Proofs for Blockchain Scalability & Privacy (zk-Rollups / zkVMs)

**Research problem.** Public blockchains are slow (Ethereum settles roughly ~15 transactions/second) because every node re-executes every transaction. Zero-knowledge proofs (ZKPs) let a "prover" convince a "verifier" that a computation was done correctly *without* re-executing it and *without* revealing the private inputs — enabling both scalability (rollups) and privacy simultaneously. The open problems are in proof-system efficiency (proving time, proof size), zkVM correctness/security, and making general-purpose computation provable at low cost.

**Why it matters now.** By late 2025, ZK-rollups (zkSync Era, Starknet, Polygon zkEVM, Scroll, Linea) had moved from research prototypes to production systems settling large real transaction volumes on Ethereum ([Eco 2026 guide](https://eco.com/support/en/articles/10080409-what-is-a-zk-rollup-a-2026-guide-to-zero-knowledge-scaling); [CoinGecko](https://coingecko.com/learn/zero-knowledge-proofs-and-zk-rollups)). The field is actively converging SNARK-style succinctness with STARK-style transparency (e.g., recursive proof composition), and applications extend well beyond crypto payments into privacy-preserving identity, verifiable ML inference, and verifiable computation generally.

**Why it will remain important.** ZKPs are a general cryptographic primitive (not blockchain-specific) with applications in privacy-preserving authentication, verifiable outsourced computation, and auditability — the underlying math and systems problems (efficient proving, succinct verification) will matter regardless of blockchain's own trajectory.

**Current activity and maturity.** Extremely active industrially (StarkWare, zkSync, Polygon, Aleo, Aztec) and academically; proof systems (Groth16, PLONK, Halo2, Nova/HyperNova, Plonky2/3) are evolving rapidly year over year.

**Influential recent work.** Nova/HyperNova folding schemes; Plonky2/Plonky3 recursive SNARKs; zkEVM correctness/auditing papers; "ZK-101" style ecosystem reports tracking the 2025–2026 SNARK/STARK convergence trend ([Four Pillars, 2026](https://fourpillarsfp.substack.com/p/foreseeing-2026-zero-knowledge-and)).

**Venues.** IEEE S&P, ACM CCS, USENIX Security, CRYPTO/EUROCRYPT/ASIACRYPT (theory-heavy, IACR flagship venues), and applied venues like AFT (Advances in Financial Technologies) and Financial Cryptography (FC).

**Competitiveness.** High at CRYPTO/EUROCRYPT/S&P/CCS (typically <20% acceptance); more approachable at systems-oriented or workshop-level venues, and there is a large, active open-source ecosystem (circom, halo2, arkworks) that lowers the barrier to a strong *applied* undergraduate contribution even without deep proof-system theory.

**Undergraduate thesis potential.** Strong for an applied-systems angle (e.g., benchmarking proving time/memory across proof systems for a specific circuit, or building a small zk-verified application); weaker for pure new-proof-system design, which typically needs graduate-level theory.

**Grad-school/scholarship value.** Very high — ZK is one of the most talent-constrained, well-funded subfields in applied cryptography right now, and even an applied benchmarking thesis signals you can engage with genuinely hard cryptographic systems.

**Bangladesh relevance.** Moderate-to-emerging: privacy-preserving verifiable computation could apply to national ID/verification systems, mobile-money auditability, and land-registry transparency — worth framing as "verifiable systems for public infrastructure," a genuinely underexplored angle in the region.

**Possible thesis directions.**
- Benchmark comparison of proof systems (Groth16 vs. PLONK vs. Halo2 vs. STARK) for a fixed circuit across proving time, verification time, and proof size.
- A zk-verified voting, credential, or land-record prototype with a formal privacy/soundness argument.
- Optimizing a specific circuit (e.g., a hash function or Merkle-proof circuit) for lower constraint count.
- A survey + empirical evaluation of zkVM security bug classes from public audit reports.

**Skills/resources/difficulty.** Abstract algebra/number theory (finite fields, elliptic curves), Rust or Circom/Solidity, willingness to read dense cryptographic papers. A regular laptop suffices for most applied benchmarking. Difficulty: Medium–Hard (theory-heavy variants are Hard).

**Limitations/risks.** The field moves very fast — a "state of the art" claim can become dated within months; scope tightly (one proof system, one circuit class) rather than attempting a broad survey that will be outdated by graduation.

---

## 4. Privacy-Preserving Federated Learning at the Network Edge

**Research problem.** Federated learning (FL) trains a shared model across many devices (phones, hospitals, edge servers) without centralizing raw data — but combining FL with edge computing introduces device heterogeneity, unreliable connectivity, communication bottlenecks, and new attack surfaces (data poisoning, backdoors, gradient-inversion privacy leaks) that centralized ML never had to deal with.

**Why it matters now.** FL is now genuinely deployed (mobile keyboards, healthcare consortia, industrial IoT) rather than purely theoretical, and 2025–2026 survey literature identifies persistent, unresolved challenges across the full FL pipeline — client heterogeneity, convergence under non-IID data, fairness, and robustness to Byzantine/malicious clients ([Federated Learning: A Survey of Core Challenges, *Computers* 2026](https://www.mdpi.com/2073-431X/15/3/155); [Federated Learning in Edge Computing: Vulnerabilities, Attacks, and Defenses, PMC 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12944444/)).

**Why it will remain important.** Data-privacy regulation (GDPR-style laws spreading globally, including growing South Asian data-protection frameworks) structurally favors "bring the model to the data" over "bring the data to the model," so FL-style architectures are likely to be a permanent feature of privacy-conscious ML deployment, not a passing trend.

**Current activity and maturity.** Mature enough to have production frameworks (Flower, FedML, NVIDIA FLARE) but still immature on security/robustness — this gap is exactly where undergraduate-scale contributions are realistic.

**Influential recent work.** Kairouz et al.'s foundational FL survey; topology-aware FL surveys addressing non-star network topologies ([ACM Computing Surveys](https://dl.acm.org/doi/full/10.1145/3659205)); FedAvg-successor aggregation algorithms; FL security surveys cataloguing poisoning/backdoor/inference attacks.

**Venues.** NeurIPS/ICML/ICLR (FL-as-ML-systems track), MobiCom/MobiSys/SenSys (FL-as-edge-systems), IEEE S&P/CCS (FL security/privacy attacks), *IEEE TNNLS*, *IEEE IoT Journal*.

**Competitiveness.** High at NeurIPS/ICML (~20–26% acceptance); more accessible at systems/edge-focused or applied-security venues, and workshops (e.g., FedEdge) are realistic first-publication targets for undergraduates.

**Undergraduate thesis potential.** Strong — a well-scoped empirical study (e.g., "how does a specific poisoning attack affect FL convergence on non-IID health/agriculture data typical of low-resource deployments") is buildable in a semester using open frameworks and public datasets.

**Grad-school/scholarship value.** High — FL sits at the intersection of distributed systems, privacy, and ML, appealing to a wide range of PhD advisors; demonstrates you can reason about systems constraints, not just model accuracy.

**Bangladesh relevance.** Very high and concrete: FL is well suited to Bangladesh's mobile-first population and fragmented healthcare data — e.g., training a diagnostic model across multiple hospitals' data without any hospital sharing raw patient records, or across low-connectivity rural clinics.

**Possible thesis directions.**
- Robustness evaluation of FL aggregation algorithms under simulated poisoning attacks on a healthcare or agricultural dataset.
- Communication-efficient FL scheme for low-bandwidth/high-latency rural network conditions (directly Bangladesh-relevant).
- Differential-privacy vs. utility trade-off study for a federated model on a real, small-institution dataset.
- FL simulation across heterogeneous edge devices (Raspberry Pi cluster) measuring energy/latency trade-offs.

**Skills/resources/difficulty.** Python/PyTorch, distributed-systems basics, some statistics (differential privacy, non-IID data handling); can be done with commodity laptops + optionally a small Raspberry Pi cluster. Difficulty: Medium.

**Limitations/risks.** "Federated learning" alone is now common enough that reviewers will expect a genuinely new angle (attack, defense, communication scheme, or a real deployment context) rather than a repeat of FedAvg on MNIST — anchor your novelty in the edge/security/low-resource angle, not the ML model itself.

---

## 5. Serverless Computing: Cold-Start Mitigation & Stateful FaaS Systems

**Research problem.** Serverless (Function-as-a-Service) platforms promise to abstract away servers, but every "cold start" — spinning up a fresh execution environment for an idle function — adds latency that can break real-time applications. A second, harder problem is *state*: serverless functions are meant to be stateless, but real applications (AI agents, workflows, databases) need fast, shared, recoverable state across invocations.

**Why it matters now.** This is one of the most active systems-research problems today: OSDI 2025 alone featured an industrial-scale study ("Fork in the Road," Ant Group + Tsinghua + SJTU) documenting that most prior cold-start optimizations fail to generalize to real large-scale production workloads ([OSDI '25](https://www.usenix.org/conference/osdi25/presentation/chai-xiaohu)), and SOSP 2024 featured multiple new orchestration/sharing systems (Dirigent, TrEnv) attacking the same problem from different angles.

**Why it will remain important.** Serverless is now a default deployment target for much of cloud-native software and, increasingly, for AI agent execution (sandboxed, ephemeral agent runtimes) — cold-start and state-management problems will persist as long as the ephemeral-execution model remains dominant, i.e., for the foreseeable future of cloud computing.

**Current activity and maturity.** Very mature research area with a long publication history (SOCK 2018 → Catalyzer/ASPLOS 2020 → Pagurus/Rainbow-Cake/ASPLOS 2024 → Fork in the Road/OSDI 2025 → DeltaBox 2026), meaning strong baselines exist to compare against, which is good for a rigorous thesis.

**Influential recent work.** "Fork in the Road" (OSDI '25); "Rainbow-Cake" layer-wise container caching (ASPLOS '24); "TrEnv" cross-function environment sharing (SOSP '24); "DeltaBox" millisecond-level sandbox checkpoint/rollback for stateful AI agents (2026) — showing the field's newest direction is specifically *AI-agent-oriented* serverless state ([arXiv:2605.22781](https://arxiv.org/pdf/2605.22781)).

**Venues.** OSDI, SOSP, ASPLOS, USENIX ATC, NSDI, EuroSys, SoCC (ACM Symposium on Cloud Computing) — the systems "top 4" (OSDI/SOSP/ASPLOS/NSDI) are highly selective (historically ~15–19% acceptance).

**Competitiveness.** Very high at OSDI/SOSP/ASPLOS; SoCC, ATC, and Middleware are comparatively more attainable and still well-regarded, making them realistic *stretch* targets for an outstanding undergraduate thesis with a strong advisor/co-author.

**Undergraduate thesis potential.** Good — a focused empirical/systems contribution (e.g., a new caching/pre-warming policy evaluated on open-source serverless platforms like OpenWhisk or Knative, or a cold-start latency benchmark study on AWS Lambda vs. Azure Functions) is realistic; full novel systems papers are hard but a rigorous *measurement* thesis is very achievable and valuable, as recent thesis-level work shows ([Nguyen 2025, Cold Start Problem in Serverless Computing](https://urn.fi/URN:NBN:fi:amk-2025121838277)).

**Grad-school/scholarship value.** High — systems research is one of the most respected and well-funded PhD tracks in CS, and cloud providers (AWS, Google, Microsoft, Alibaba) actively fund and hire from this exact research area.

**Bangladesh relevance.** Moderate: as Bangladeshi startups and government e-services (a-Chalan, National ID systems, fintech apps) increasingly adopt cloud-native/serverless architectures, cost/latency optimization work has direct local applicability, though the *research* problem itself is a global infrastructure problem, not regionally specific.

**Possible thesis directions.**
- Empirical cold-start latency benchmark across AWS Lambda, Azure Functions, and an open-source platform (OpenWhisk/Knative) under varied memory/runtime configurations.
- A new container/snapshot pre-warming heuristic evaluated against Rainbow-Cake/Pagurus baselines.
- Stateful serverless workflow orchestration prototype for a specific class of application (e.g., ML inference pipelines).
- Energy-cost trade-off analysis of serverless vs. traditional VM deployment for a realistic workload trace.

**Skills/resources/difficulty.** Strong OS/systems fundamentals, Linux containers, Go/Rust/C, some cloud-provider account or open-source FaaS platform (free-tier friendly). Difficulty: Medium–Hard.

**Limitations/risks.** Top systems venues expect rigorous, large-scale evaluation that's hard to match as an undergraduate without cloud compute credits; scope your evaluation to a clearly bounded workload class rather than claiming general improvements.

---

## 6. Carbon- and Energy-Aware Computing for Sustainable Data Centers & Edge Systems

**Research problem.** Data centers and large-scale computing (including AI training/inference) consume enormous and growing amounts of electricity and water. Grid carbon intensity varies significantly by time and location — so the research question is: how do you schedule, place, and scale computation to minimize carbon/water footprint while respecting cost, latency, and correctness constraints?

**Why it matters now.** This has become a first-class systems research topic at the very top venues: CarbonScaler won **Best Student Paper at ACM SIGMETRICS 2024**, and GAIA (carbon-cost tradeoff optimization) was published at **ASPLOS 2024** ([UMass Amherst, Hanafy et al.](https://people.cs.umass.edu/~whanafy/projects/1_project/)); more recent 2025–2026 work extends this to water footprint and workflow-level carbon-aware scheduling (ICPP '25, SoCC '25/'26) ([GreenDirector, arXiv:2609.12602](https://arxiv.org/pdf/2609.12602)).

**Why it will remain important.** Climate commitments, energy costs, and the sheer scale of AI-driven compute growth make this a structurally durable research direction — it's not tied to any one technology trend and will matter as long as computing consumes non-trivial global energy.

**Current activity and maturity.** Rapidly maturing: multiple new systems (CarbonScaler, CarbonFlex, GAIA) and a growing set of dedicated venues/workshops (LOCO — Low Carbon Computing workshop; IGSC — Green and Sustainable Computing conference) indicate an area transitioning from niche to mainstream within systems research.

**Influential recent work.** CarbonScaler (SIGMETRICS 2024, Best Student Paper); GAIA (ASPLOS 2024); SPADE signal-aware DAG scheduling (OSDI 2026); Green Scheduling on the Edge (Euro-Par 2025); water-footprint studies of data centers (SoCC 2025/2026).

**Venues.** SIGMETRICS, ASPLOS, OSDI/EuroSys, SoCC, IGSC, Euro-Par, and the ACM GREENS/LOCO workshops (good, less-competitive entry points).

**Competitiveness.** High at SIGMETRICS/ASPLOS/OSDI; the workshop tier (LOCO, GREENS, IGSC) is realistically achievable for a strong undergraduate thesis and still a legitimate, citable publication venue.

**Undergraduate thesis potential.** Strong — you can build a carbon-aware job scheduler simulation using public grid-carbon-intensity APIs (e.g., ElectricityMaps) and public cloud workload traces (e.g., Google/Alibaba cluster traces), which requires no expensive hardware.

**Grad-school/scholarship value.** High — this is a genuinely differentiated niche (most applicants show "AI" projects; very few show sustainability-systems work), and it directly appeals to a growing number of funded PhD positions and NSF/EU grants specifically earmarked for sustainable computing.

**Bangladesh relevance.** High, reframed locally: Bangladesh's grid has a very different carbon-intensity profile (heavy reliance on gas, growing solar) and severe cost sensitivity — a "carbon/cost-aware batch scheduling for Bangladeshi data centers/university HPC clusters" angle is both novel and genuinely useful, and almost no research targets this specific grid context.

**Possible thesis directions.**
- Carbon-aware job scheduler simulator using real grid-carbon-intensity data (compare Bangladesh grid profile vs. a renewable-heavy grid like a Nordic country).
- Carbon-cost-performance trade-off study replicating/extending GAIA's framework on public cluster traces.
- Water-footprint-aware workload placement study (an even less-explored sub-angle than pure carbon).
- Energy-efficiency benchmarking of ML training/inference pipelines (a concretely scoped "green AI" measurement thesis).

**Skills/resources/difficulty.** Systems/scheduling algorithms, Python/Go, basic understanding of electricity markets/carbon-intensity data, discrete-event simulation. No expensive hardware needed — simulation-based work uses public traces and APIs. Difficulty: Medium.

**Limitations/risks.** Access to real production traces can be limited; lean on public traces (Google Cluster Data, Azure Public Dataset, Alibaba Cluster Trace) and be explicit about simulation vs. real-deployment limitations.

---

## 7. Formal Verification of Autonomous & Safety-Critical Systems

**Research problem.** Autonomous vehicles, drones, medical robots, and industrial control systems must not fail — but testing alone cannot exhaustively cover their state space. Formal methods (model checking, theorem proving, runtime verification, control barrier functions) provide mathematical guarantees of correctness, but applying them to complex, learning-enabled, real-world autonomous systems remains a major open challenge.

**Why it matters now.** A 2026 systematic literature review of 46 studies (2020–mid-2025) on formal methods for ML safety identifies persistent, unresolved gaps: scalability to large models, integrating verification into training, and handling emerging paradigms like LLM-based agents ([Frontiers in AI, 2026](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1749956/full)). Regulatory pressure (ISO 26262 for automotive, EU AI Act safety requirements) is pushing industry to demand more rigorous verification, not less.

**Why it will remain important.** As autonomy spreads into higher-stakes domains (surgical robots, autonomous mining/agriculture equipment, aviation), the *cost of getting it wrong* rises, making formal guarantees more — not less — valuable over time; this is a durable, foundational CS research direction (formal methods have mattered for 50+ years and show no sign of becoming obsolete).

**Current activity and maturity.** Established methodology (model checking, SMT solving) applied to a genuinely new and harder problem (learning-enabled autonomy); active dedicated workshop community (FMAS — Formal Methods for Autonomous Systems, co-located with iFM) shows a maturing but still open subfield.

**Influential recent work.** FMAS 2025 proceedings (EPTCS 436) covering spatial-property monitoring for automated driving, local robustness verification of classifiers, and "Safe-ROS" architectures for safety-critical robots ([arXiv:2511.13245](https://arxiv.org/html/2511.13245v1)); Luckcuck's "Five Recipes for Formal Verification" of autonomous systems (widely cited framework paper).

**Venues.** FM (International Symposium on Formal Methods), CAV (Computer-Aided Verification), FMCAD, FMICS, RV (Runtime Verification), and the FMAS workshop (a good, less-competitive undergraduate entry point); also ICRA/IROS for the robotics-application side.

**Competitiveness.** High at CAV/FM (rigorous theory expectations); FMICS and FMAS are more approachable venues with a genuine track record of accepting strong student/early-career work.

**Undergraduate thesis potential.** Good, if carefully scoped — e.g., formally verifying one property (e.g., collision-avoidance safety) of a simplified robot controller using an existing model checker (e.g., NuSMV, UPPAAL) rather than attempting to verify an entire autonomous stack.

**Grad-school/scholarship value.** High — formal methods is a classic, respected, mathematically rigorous CS subfield; demonstrating you can do formal proofs/model-checking is a strong signal for theory-oriented PhD programs (a differentiator from the flood of purely applied-ML applicants).

**Bangladesh relevance.** Emerging: as Bangladesh invests in automated garment-factory robotics, drone-based agriculture/flood monitoring, and eventually autonomous vehicles, formal safety verification will matter, though today this is more a "prepare the ground" contribution than solving an urgent local problem.

**Possible thesis directions.**
- Model-check a specific safety property (e.g., geofencing, collision avoidance) of a simulated drone or ground-robot controller using UPPAAL/NuSMV.
- Runtime verification framework that monitors a reinforcement-learning-based controller for safety-property violations during execution.
- Formal specification and verification of a small but realistic industrial control system (e.g., a factory conveyor safety interlock).
- Comparative study of model-checking scalability across tools for a benchmark set of small autonomous-system controllers.

**Skills/resources/difficulty.** Discrete math, logic, automata theory, some functional/declarative programming; tools (NuSMV, UPPAAL, TLA+, Coq/Isabelle for heavier theorem-proving variants) are free. No special hardware needed. Difficulty: Medium–Hard (conceptually demanding, but tool-supported).

**Limitations/risks.** Formal methods have a steep learning curve and a small acceptance margin for error in reasoning; scope down aggressively — verifying one clearly stated property well is much stronger than a shallow attempt at "verifying the whole system."

---

## 8. Vector Databases & Learned Indexes for High-Dimensional Similarity Search

**Research problem.** Modern AI applications (semantic search, retrieval-augmented generation, recommendation, image/audio search) all need to find the "nearest neighbors" of a query vector among billions of high-dimensional embeddings — fast, accurately, and at scale. This is fundamentally a *systems and data-structures* problem: how do you index, compress, and search massive vector collections under real-world constraints (memory, updates, filters, distribution shift)?

**Why it matters now. ** This has exploded into one of the most active tracks at the top database venues: SIGMOD and VLDB 2025–2026 alone show dozens of new papers on graph-based indexes, quantization methods, GPU-accelerated search, range-filtered search, and streaming/dynamic updates — a database-scholar citation tracker lists dozens of 2025–2026 SIGMOD/VLDB papers specifically on approximate nearest-neighbor search ([rmarcus.info database tracker](https://rmarcus.info/dbscholar/papers/h05b13c97830cb069)). A comprehensive 2024 survey frames this as a maturing but still rapidly evolving systems subfield ([Pan, Wang & Li, VLDB Journal 2024](https://dl.acm.org/doi/full/10.1145/3659205)).

**Why it will remain important.** As long as embeddings (from any model, not just LLMs) remain the standard way to represent unstructured data, efficient vector search will be foundational infrastructure — this is a durable *data systems* problem independent of which specific ML models are fashionable.

**Current activity and maturity.** Extremely active but still architecturally unsettled — new index structures, quantization schemes, and hybrid (vector + structured filter) search techniques are published essentially every SIGMOD/VLDB cycle, meaning there is genuine room for a well-executed new idea.

**Influential recent work.** RaBitQ quantization (SIGMOD 2024); SymphonyQG (SIGMOD 2025); PDX data layout (SIGMOD 2025); "Vector Database Management Techniques and Systems" survey (SIGMOD companion 2024); MicroNN on-device vector DB (SIGMOD companion 2025); Harmony distributed vector search (SIGMOD 2026).

**Venues.** SIGMOD, VLDB, ICDE, CIDR (systems-adjacent, more idea-driven, historically more welcoming to early-stage/creative work).

**Competitiveness.** High at SIGMOD/VLDB (typically ~15–20% acceptance for research tracks); the *companion*/industry/demo tracks and CIDR are comparatively more attainable and still prestigious, and are realistic targets for a strong undergraduate systems thesis.

**Undergraduate thesis potential.** Strong — this is one of the most *buildable* systems-research areas for an undergraduate: you can implement and empirically compare index structures (HNSW, IVF, quantization variants) on standard public benchmarks (e.g., ANN-Benchmarks, SIFT1M, GIST1M) without needing exotic hardware.

**Grad-school/scholarship value.** High — database/data-systems PhD programs are actively recruiting in this exact area right now because of the RAG/LLM-infrastructure boom, and a hands-on systems-benchmarking thesis translates directly into research-assistant-ready skills.

**Bangladesh relevance.** Moderate: directly useful for any local search/recommendation/RAG product (increasingly common in local startups), though the *research contribution* itself is a global systems problem, not regionally specific.

**Possible thesis directions.**
- Empirical comparison of graph-based (HNSW) vs. quantization-based (IVF+PQ/RaBitQ) indexes under memory and recall constraints for a fixed hardware budget.
- A new hybrid filter-aware index for combined structured + vector queries (an active, unsettled subproblem).
- On-device/edge vector search system evaluation (relevant to mobile-first markets like Bangladesh).
- Reproduction + extension of a recent SIGMOD/VLDB paper's benchmark with a new workload or dataset not yet studied.

**Skills/resources/difficulty.** Data structures/algorithms, C++/Rust/Python, linear algebra (distance metrics, dimensionality), systems benchmarking discipline. A capable laptop or a modest GPU/cloud instance is enough for million-scale benchmarks. Difficulty: Medium.

**Limitations/risks.** The field publishes extremely fast; a literature review done in month 1 may already be stale by month 4 — budget time for continuous re-checking of arXiv/SIGMOD-VLDB proceedings throughout the thesis, not just at the start.

---

## 9. Pangenome Graph Algorithms & Population-Scale Computational Genomics

**Research problem.** For decades, genomics compared everyone's DNA to a single "reference genome" from one individual — which introduces systematic bias against anyone genetically different from that reference. The fix is a **pangenome graph**: a single data structure representing many genomes at once, where nodes are DNA segments and edges represent observed adjacencies across individuals. This turns classic bioinformatics algorithms (alignment, variant calling, indexing) into much harder *graph* algorithm problems.

**Why it matters now.** Long-read sequencing has made high-quality, haplotype-resolved pangenomes practical to build at scale, and 2025–2026 work is actively extending pangenome graphs with synteny-awareness (preserving gene order/context, not just similarity) — a 2026 preprint on synteny-aware microbial pangenome graphs frames this as a persistent, unsolved challenge in comparative genomics ([bioRxiv 2026](https://www.biorxiv.org/content/10.64898/2026.07.03.736256.full.pdf)). Human, plant (e.g., tomato breeding), and microbial pangenome graphs are all active fronts.

**Why it will remain important.** Sequencing costs keep falling and datasets keep growing, so "how do we represent and query many genomes at once, efficiently and without bias" is a foundational, structural problem in genomics that will persist across whatever downstream application (disease research, agriculture, conservation) drives the data collection.

**Current activity and maturity.** Rapidly maturing — human pangenome graph tools (e.g., from the Human Pangenome Reference Consortium ecosystem) are becoming standard, but core algorithmic problems (graph indexing, read mapping to graphs, cluster/motif detection in graphs, structural variant calling from graphs) are still active research, not solved engineering.

**Influential recent work.** "Pangenome graphs and their applications in biodiversity genomics" (*Nature Genetics* 2025, a widely cited review); "Graph pangenome captures missing heritability and empowers tomato breeding" (*Nature* 2022, a landmark applied result); efficient short-read mapping to ED-string pangenome graphs (*Bioinformatics* 2023); cluster-identification algorithms in pangenome graphs (bioRxiv 2023).

**Venues.** RECOMB, ISMB/ECCB (the flagship computational-biology conferences), *Bioinformatics* (Oxford), *Genome Research*, *Nature Genetics*, WABI (Workshop on Algorithms in Bioinformatics).

**Competitiveness.** High at RECOMB/ISMB (competitive, rigorous program committees, though acceptance rates vary by track, often 20–25% for full papers); WABI and *Bioinformatics* journal are more approachable, well-respected entry points.

**Undergraduate thesis potential.** Good — algorithmic sub-problems (e.g., a new graph-indexing heuristic, or benchmarking existing pangenome tools like `vg`, `pggb`, or `minigraph` on a new dataset/organism) are tractable without needing to run new sequencing experiments yourself, since large public pangenome datasets already exist.

**Grad-school/scholarship value.** High — computational biology PhD programs value strong CS/algorithms fundamentals applied to biology, and this is a genuinely interdisciplinary, well-funded area (NIH, Wellcome Trust, and many university genomics initiatives).

**Bangladesh relevance.** High and underexplored: Bangladesh has significant population genetic diversity and specific agricultural genomics needs (rice, jute, fisheries) — building or applying pangenome tools to a Bangladesh-relevant crop or population dataset would be both novel and locally impactful, since almost no South Asian population-specific pangenome work currently exists.

**Possible thesis directions.**
- Build/benchmark a pangenome graph for a Bangladesh-relevant crop (e.g., rice variety diversity) using public sequencing data and existing tools (`pggb`, `vg`).
- A new heuristic for faster short-read alignment to pangenome graphs, benchmarked against `vg`/`minigraph`.
- Structural-variant calling accuracy comparison: linear reference vs. pangenome graph, on a public human or plant dataset.
- Algorithmic study of motif/cluster detection in pangenome graphs (extending recent bioRxiv work).

**Skills/resources/difficulty.** Graph algorithms, some biology/genomics background (learnable), Python/C++, familiarity with bioinformatics file formats (FASTA/VCF/GFA). Public datasets (1000 Genomes, Human Pangenome Reference Consortium, plant genome databases) are free; large-scale computation may need a university HPC cluster or cloud credits. Difficulty: Medium–Hard (biology domain knowledge is an added learning curve).

**Limitations/risks.** Requires investing time in domain (biology) knowledge you may not have from a pure CSE background; mitigate by pairing with a biology/bioinformatics co-supervisor if available, and by choosing an algorithmically-framed thesis question rather than a wet-lab-dependent one.

---

## 10. Clinical NLP & Semantic Interoperability (FHIR) for Digital Health Systems

**Research problem.** Most clinical information (doctors' notes, discharge summaries, patient histories) is unstructured free text, but health systems need structured, interoperable data (using the HL7 FHIR standard) to enable data sharing, decision support, and analytics across hospitals and countries. The research problem is building NLP systems that reliably, safely, and efficiently convert unstructured clinical text into structured, standards-compliant data — especially for languages and healthcare contexts not well-served by existing (mostly English, US-centric) tools.

**Why it matters now.** This is an active 2025–2026 research front: work on FHIR-based clinical-NLP pipelines for non-English contexts (e.g., a 2025 French-language clinical concept-extraction framework for Canadian EHRs, [Electronics 2025](https://espace2.etsmtl.ca/33030/1/April-A-2025-33030.pdf)); benchmark datasets and agents for FHIR-based question answering (FHIRPath-QA, CL4Health @ LREC 2026, [ACL Anthology](https://aclanthology.org/2026.cl4health-1/)); and reinforcement-learning-trained clinical tool-calling agents for structured FHIR reasoning ([arXiv:2605.14126](https://arxiv.org/pdf/2605.14126)) — showing this is simultaneously an NLP problem, a systems-integration problem, and a safety problem.

**Why it will remain important.** Global health-data interoperability (WHO digital health initiatives, national EHR rollouts) is a decades-long infrastructure project, and language coverage (beyond English) is a permanent, structural gap — this ensures long-term relevance regardless of which specific NLP model architecture is currently fashionable.

**Current activity and maturity.** Rapidly growing, with a dedicated recurring workshop (CL4Health, now in its third edition at LREC 2026) and increasing recognition that current systems fail badly outside English/high-resource settings.

**Influential recent work.** FHIRPath-QA benchmark (CL4Health 2026); LLM-based FHIR knowledge assessment study (*JMIR* 2025); French clinical-NLP-to-FHIR pipeline (2025); "Reinforcement Learning for Tool-Calling Agents in FHIR" (2026).

**Venues.** CL4Health (workshop @ LREC/ACL), *Journal of the American Medical Informatics Association (JAMIA)*, *Journal of Medical Internet Research (JMIR)*, AMIA Annual Symposium, ACL/EMNLP clinical-NLP tracks.

**Competitiveness.** Moderate — clinical NLP is competitive at flagship NLP venues (ACL/EMNLP main tracks are highly selective, ~20–24%) but the dedicated health-informatics venues (AMIA, JAMIA, CL4Health workshop) are more attainable and highly respected within the specific field.

**Undergraduate thesis potential.** Strong, especially for Bangla: building the *first* Bangla clinical-concept-extraction-to-FHIR pipeline (or a rigorous gap-analysis of why existing tools fail on Bangla clinical text) would be both genuinely novel globally and immediately useful locally — very few languages beyond English/French/Spanish/Chinese have any published clinical-NLP-to-FHIR work at all.

**Grad-school/scholarship value.** High — health informatics/clinical NLP is a well-funded, ethically meaningful, and internationally recognized subfield (WHO, Gates Foundation, NIH all fund digital-health interoperability work), and demonstrating a low-resource-language contribution is a distinctive, memorable thesis story for applications.

**Bangladesh relevance.** Extremely high and directly actionable: Bangladesh's digital health records are fragmented, mostly unstructured, and almost entirely unaddressed by existing clinical-NLP research (which is English/French/Chinese-centric) — this is one of the strongest "global problem + Bangladesh-specific novel contribution" pairings in this entire list.

**Possible thesis directions.**
- Build a Bangla clinical-concept-extraction pipeline mapping to FHIR resources (e.g., Condition, MedicationRequest), using a small annotated corpus you help create.
- Benchmark existing multilingual LLMs' FHIR knowledge/accuracy specifically on Bangla clinical text (following the JMIR 2025 methodology).
- A FHIRPath-QA-style benchmark adapted to a low-resource-language EHR context.
- Privacy-preserving synthetic clinical-note generation for Bangla NLP model training (addressing data-scarcity).

**Skills/resources/difficulty.** NLP (transformers/LLMs), some healthcare-domain reading (FHIR spec, ICD/SNOMED coding basics), Bangla language processing. Needs careful ethical/privacy handling if real patient data is involved — synthetic or de-identified public datasets (e.g., MIMIC-IV, translated/adapted) are safer starting points. Difficulty: Medium (NLP engineering) to Hard (if building original annotated clinical corpora).

**Limitations/risks.** Real clinical data access requires IRB/ethics approval and hospital partnerships that can be slow to arrange — plan a fallback using public English datasets (MIMIC-IV) translated/adapted for methodology validation if local data access stalls.

---

## 11. Soft Robotics & Swarm Robotics for Collective Physical Intelligence

**Research problem.** Traditional rigid robots struggle with unstructured, delicate, or unpredictable environments (surgery, disaster rubble, handling fragile objects). Soft robotics builds robots from compliant, deformable materials for safer physical interaction, while swarm robotics coordinates many simple robots to achieve complex collective behavior without central control — and combining the two (soft robot swarms) is an especially young, hard problem in modeling, actuation, and decentralized coordination.

**Why it matters now.** Both subfields are highly active at top robotics venues: ICRA 2025 accepted 1,606 of 4,153 submissions (~38.7%), and IROS 2025 accepted 1,991 of 4,306 (~46.2%) ([Omron SINIC X](https://www.omron.com/sinicx/en/activity/news-tag/robotics/)) — high absolute paper volume with moderate, achievable acceptance rates, and a dedicated flagship venue (RoboSoft — IEEE-RAS International Conference on Soft Robotics) now runs annually. 2025 work spans drug-delivery-oriented magnetic soft-robot swarms ([*National Science Review* 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12628758/)) to bio-inspired soft-robot-worm collectives (ICRA 2025, Harvard).

**Why it will remain important.** Physical robots that can safely interact with humans, biological tissue, and unstructured environments are a durable, foundational robotics goal (surgery, agriculture, disaster response, space exploration all need this), independent of any particular AI hype cycle.

**Current activity and maturity.** Soft robotics is maturing (dedicated conference, growing industrial interest); swarm robotics is more established theoretically but combining the two (soft swarms) is genuinely early-stage, offering more room for original undergraduate contributions than heavily saturated rigid-robot subfields.

**Influential recent work.** "Swarm coordination of fish-like magnetic soft robots... toward efficient drug delivery" (*National Science Review* 2025); "Individual and Collective Behaviors in Soft Robot Worms" (ICRA 2025, Harvard); ongoing Cornell soft-robot-swarm program (strain-based consensus, inflatable modular robots).

**Venues.** ICRA, IROS, RoboSoft (IEEE-RAS), RSS (Robotics: Science and Systems, theory-strong/selective), SWARM (International Symposium on Swarm Behavior and Bio-Inspired Robotics).

**Competitiveness.** ICRA/IROS acceptance rates (~39–46%) are notably more attainable than top ML/systems venues, though still requiring rigorous experimental validation; RoboSoft and SWARM are excellent, less-oversubscribed venues well-suited to strong student work.

**Undergraduate thesis potential.** Strong for a hardware-plus-software project (e.g., building simple soft actuators + a swarm coordination algorithm), though it requires lab/fabrication access; a simulation-only thesis (e.g., in a physics engine) is a reasonable fallback if hardware/lab resources are limited.

**Grad-school/scholarship value.** High — robotics PhD programs (mechanical + CS + bioengineering intersections) actively seek candidates with hands-on hardware experience, which differentiates you sharply from purely software-based applicants.

**Bangladesh relevance.** Moderate-to-emerging: soft-robotic principles are relevant to Bangladesh's agriculture (safe fruit/crop-handling robots), disaster response (flood/rubble search), and growing garment-manufacturing automation — genuine future application space, though current local research infrastructure for hardware robotics is limited.

**Possible thesis directions.**
- Design and characterize a low-cost soft gripper/actuator using accessible materials (e.g., silicone casting, pneumatic/tendon-driven), evaluated on grasping fragile objects.
- Simulation-based swarm coordination algorithm for a specific task (e.g., search-and-rescue coverage) using an open-source swarm simulator (e.g., ARGoS, Webots).
- Strain-based or vibration-based decentralized consensus algorithm for a small soft-robot swarm (extending Cornell-style work).
- Bio-inspired locomotion controller for a soft robot, benchmarked in simulation against rigid-robot baselines.

**Skills/resources/difficulty.** Control theory basics, embedded systems (microcontrollers), some materials/mechanical intuition (or a co-supervisor with ME background), simulation tools (ROS, Webots, ARGoS). Hardware work needs lab/fabrication access (3D printing, basic electronics); simulation-only work needs just a computer. Difficulty: Medium (simulation) to Hard (real hardware fabrication).

**Limitations/risks.** Hardware robotics theses are resource- and time-intensive and vulnerable to lab-access constraints at many universities; have a simulation-based fallback plan and scope the physical prototype narrowly (one gripper, one behavior) rather than attempting a full swarm-hardware system.

---

## 12. Quantum Networking: Quantum Key Distribution (QKD) & Quantum Repeaters

**Research problem.** Quantum key distribution offers information-theoretically secure communication, but quantum signals cannot be copied or classically amplified (no-cloning theorem), so they degrade over distance. **Quantum repeaters** are the proposed fix — but building practical, scalable repeater networks (routing, entanglement swapping, memory synchronization) remains unsolved at real-world distances and scale.

**Why it matters now.** This is a heavily, internationally funded 2025–2026 priority: Germany's BMFTR is funding a ~€12 million collaborative quantum-repeater project (Quantumrepeater.net, 42 partners) ([Saarland University, 2026](https://www.uni-saarland.de/en/news/new-collaborative-project-to-explore-technologies-and-demonstrator-systems-for-quantum-repeaters-44947.html)); Toshiba and LQUOM launched a joint long-distance QKD/repeater research program running through March 2027 ([The Quantum Insider, 2026](https://thequantuminsider.com/2026/03/30/toshiba-lquom-long-distance-qkd-quantum-repeater-research/)); active PhD studentships are being funded specifically in this space (e.g., Manchester Metropolitan University, closing March 2026).

**Why it will remain important.** Quantum networking underlies both long-term cryptographic security *and* the longer-term "quantum internet" vision (distributed quantum computing, blind quantum computation) — a genuinely foundational, multi-decade research program comparable in scope to the early classical internet.

**Current activity and maturity.** Still largely experimental/early-stage (lab and testbed demonstrations, not global-scale deployment) — meaning the *systems/algorithms* side (routing protocols, resource allocation, scheduling for entanglement distribution) is comparatively more accessible to a CS-background student than the physics/hardware side.

**Influential recent work.** "Making Quantum Networks Work: Routing, Calibration, and Programmable Quantum Repeaters" ([arXiv:2606.22316](https://arxiv.org/pdf/2606.22316)); "QKD Routing Protocol in Quantum Networks: Overview and Challenges" ([arXiv:2407.13156](https://arxiv.org/pdf/2407.13156)); connectionless hop-by-hop entanglement distribution study (QCNC 2025, [White Rose repository](https://eprints.whiterose.ac.uk/id/eprint/227261)); continuous-variable multiplexed quantum repeater networks (*Quantum Science and Technology* 2025).

**Venues.** QIP (Quantum Information Processing, the flagship theory venue), IEEE QCNC (Quantum Communications, Networking and Computing), IEEE ICC/Globecom quantum-networking tracks, *npj Quantum Information*, *Quantum Science and Technology*.

**Competitiveness.** High at QIP (highly theoretical, physics-heavy, very selective); QCNC and networking-adjacent venues are considerably more approachable for a CS-networking-background thesis focused on the *classical control-plane* side of quantum networks (routing, scheduling, resource allocation) rather than quantum physics itself.

**Undergraduate thesis potential.** Good, if you pick the *networking/algorithms* angle rather than the physics/hardware angle — e.g., simulating and comparing entanglement-routing protocols on a network topology, which is tractable using existing quantum-network simulators (e.g., NetSquid, SeQUeNCe) without needing a physical quantum lab.

**Grad-school/scholarship value.** High — quantum information/networking is one of the most strategically funded research areas globally right now (national quantum initiatives in the US, EU, China, Japan, India all bankroll this), and a CS-networking-flavored contribution is a distinctive, well-timed thesis topic.

**Bangladesh relevance.** Low-to-speculative today (no quantum infrastructure exists locally), but worth noting as a genuinely future-facing, prestige-signaling research choice for graduate applications rather than a near-term local-impact project — be transparent about this trade-off if discussing Bangladesh relevance in your thesis framing.

**Possible thesis directions.**
- Simulate and compare entanglement-routing/repeater-placement strategies on realistic network topologies using an open-source quantum-network simulator (NetSquid, SeQUeNCe).
- Algorithmic study of resource (entanglement/memory) scheduling for multi-user QKD networks.
- Survey + gap analysis of QKD network routing protocols (a well-scoped literature contribution, citable and useful).
- Performance modeling of a specific quantum-repeater architecture under realistic noise/loss parameters.

**Skills/resources/difficulty.** Networking fundamentals (routing/scheduling algorithms), probability/queueing theory, basic quantum information concepts (learnable without a full quantum-computing background), simulation tools (NetSquid, SeQUeNCe — both free, run on a normal computer). Difficulty: Medium–Hard (conceptually novel domain, but simulator-based work is accessible).

**Limitations/risks.** Easy to drift into physics you're not equipped to verify — stay disciplined about which layer you're contributing to (classical control/routing algorithms), and be upfront in your thesis about relying on established quantum-physical models rather than deriving them yourself.

---

## 13. Next-Generation Networking: 6G, Network Slicing & Programmable Data Planes

**Research problem.** As mobile networks evolve toward 6G, a single physical network must simultaneously serve extremely different needs (ultra-low-latency industrial control, massive IoT sensor traffic, high-bandwidth video) — this requires "network slicing" (virtual, isolated network partitions) and programmable data planes (e.g., P4-programmable switches) that can be reconfigured in software rather than fixed in hardware.

**Why it matters now.** 6G standardization discussions are actively underway globally, and hybrid PQC-for-6G-authentication work (noted in Section 1's search results) shows security and next-gen networking are converging as an active joint research front; programmable networking (P4, SDN) has matured from research novelty to a standard industry and academic tool, actively used in current top-tier networking papers.

**Why it will remain important.** Mobile/wireless connectivity is core global infrastructure that keeps needing new generations (3G→4G→5G→6G), and the *general* problems (slicing, programmability, latency-critical scheduling) recur at each generation — deep expertise here transfers across hardware generations.

**Current activity and maturity.** Mature methodological toolkit (SDN/P4 programmability, well-established since ~2015) now being actively applied to newer 5G-Advanced/6G problems — a good balance of "not too bleeding-edge to be unstable" and "not so old it's saturated."

**Influential recent work.** Ongoing 5G/6G network-slicing optimization papers at SIGCOMM/NSDI/MobiCom; P4-programmable data-plane security and telemetry work; hybrid PQC-6G-authentication frameworks (noted in PQC migration literature above).

**Venues.** SIGCOMM, NSDI, MobiCom, MobiSys, IEEE INFOCOM, IEEE/ACM Transactions on Networking.

**Competitiveness.** Very high at SIGCOMM/NSDI/MobiCom (typically ~15–18% acceptance, among the most selective in all of CS); IEEE INFOCOM has a larger volume and correspondingly somewhat higher (though still competitive) acceptance; regional/national telecom conferences and IEEE workshops offer accessible entry points.

**Undergraduate thesis potential.** Moderate — genuinely competitive contributions typically need testbed access (e.g., Mininet for SDN simulation is accessible, but real 5G/6G hardware testbeds are not); a simulation-based network-slicing resource-allocation algorithm thesis is realistic, a hardware-testbed contribution is harder without institutional infrastructure.

**Grad-school/scholarship value.** High — networking is a classic, well-respected systems subfield with strong industry (telecom, cloud) and academic demand.

**Bangladesh relevance.** High and concrete: Bangladesh's telecom sector (Grameenphone, Robi, Banglalink, and the BTRC regulator) is actively planning 5G/eventual 6G rollout, and infrastructure-planning research (coverage optimization, slicing for rural connectivity, cost-aware deployment) is directly locally relevant, not just theoretically interesting.

**Possible thesis directions.**
- Network-slicing resource-allocation algorithm (simulation-based) optimized for a mixed urban/rural traffic profile representative of Bangladesh.
- P4-based programmable data-plane prototype for a specific telemetry/security use case (e.g., in-network anomaly detection).
- Cost-aware 5G/6G rural-connectivity deployment optimization model for low-ARPU (average-revenue-per-user) markets.
- Latency/throughput benchmarking of open-source SDN controllers under simulated slicing scenarios.

**Skills/resources/difficulty.** Computer networks fundamentals, some optimization/queueing theory, SDN/P4 programming, network simulators (Mininet, ns-3). No exotic hardware needed for simulation-based work. Difficulty: Medium.

**Limitations/risks.** Without real hardware/telecom-operator data, results can feel abstract; strengthen credibility by using realistic, cited traffic models and, if possible, partnering with a local telecom operator or regulator for real (even if coarse) traffic statistics.

---

## 14. Accessible Computing & HCI for Low-Resource-Language and Disability Contexts

**Research problem.** Most HCI and accessibility research (screen readers, voice interfaces, adaptive UIs) is designed and evaluated for English-speaking, high-resource-infrastructure users. Billions of people who speak low-resource languages, have low literacy, or live with disabilities in low-infrastructure settings are systematically underserved — the research problem is designing and evaluating interfaces that genuinely work for these contexts, not just adapting Western designs superficially.

**Why it matters now.** Global HCI research is increasingly recognizing this as a structural equity gap, not a niche concern; ACM SIGCHI (the flagship HCI venue) and ASSETS (the flagship accessibility venue) both have active, growing "Global South" and "low-resource" tracks. Combined with rapid mobile-phone penetration in the Global South, there is both academic and practical urgency.

**Why it will remain important.** Language and disability diversity are permanent features of the human population — as computing becomes more universal, ensuring genuine accessibility (not just for English/high-resource users) is a durable, ethically central, and legally increasingly mandated (accessibility legislation is spreading globally) research direction.

**Current activity and maturity.** Established methodologically (HCI has decades of user-study rigor) but substantively under-explored for most specific low-resource-language/disability combinations — meaning almost any well-executed Bangla-specific accessibility study is likely to be a genuine, citable contribution.

**Influential/representative work.** ACM ASSETS proceedings (accessibility-technology flagship); SIGCHI's growing body of "HCI4D" (HCI for Development) work; voice-interface studies for low-literacy users in South Asia and Africa.

**Venues.** ACM CHI, ACM ASSETS, ACM COMPASS (Computing and Sustainable Societies), IEEE/ACM ICTD-adjacent venues, *ACM Transactions on Accessible Computing (TACCESS)*.

**Competitiveness.** CHI is highly competitive (~20–26% acceptance, thousands of submissions); ASSETS and COMPASS are somewhat more attainable and highly respected within the accessibility/development-computing community, and are realistic first-publication targets for a rigorous undergraduate user study.

**Undergraduate thesis potential.** Very strong — HCI theses are naturally scoped to a semester (design → prototype → user study → analysis), don't require expensive hardware, and a Bangla-language accessibility study is both feasible and highly likely to be a genuinely novel contribution given the current literature gap.

**Grad-school/scholarship value.** High, especially for HCI/accessibility-focused PhD programs, and increasingly valued by "responsible/inclusive computing" initiatives at major universities and by scholarship programs (e.g., Fulbright, Commonwealth) that value social-impact framing alongside technical rigor.

**Bangladesh relevance.** Extremely high and directly actionable: Bangla is spoken by ~230+ million people yet remains dramatically underserved in accessibility tooling (screen readers, voice assistants, accessible UI design guidelines) — this is a rare case where the "global problem" (digital accessibility) and "Bangladesh-specific contribution" (Bangla-language accessible computing) are essentially the same project.

**Possible thesis directions.**
- Design and user-study evaluation of a Bangla screen-reader/voice-interface improvement for visually impaired users.
- Accessibility audit + redesign study of a major Bangladeshi e-government or e-commerce platform, with disabled users as study participants.
- Low-literacy-friendly UI design patterns for mobile financial services (bKash/Nagad-style apps), evaluated with real low-literacy users.
- Comparative usability study of existing screen readers on Bangla text-to-speech quality and comprehension.

**Skills/resources/difficulty.** HCI methods (user study design, qualitative/quantitative analysis, ethics/consent processes), some front-end/mobile development, Bangla NLP/TTS familiarity helpful. Requires access to real user participants (disabled users, low-literacy users) — plan recruitment and ethics approval early. Difficulty: Medium (technically); the *human research process* (recruitment, IRB, consent) needs early planning.

**Limitations/risks.** Recruiting genuinely representative participants (especially disabled or low-literacy users) ethically and rigorously takes real lead time — start participant recruitment and ethics clearance in the first weeks of the semester, not after building the prototype.

---

## 15. Misinformation Detection & Trustworthy Information Retrieval

**Research problem.** Search engines, recommendation systems, and (increasingly) LLM-based retrieval-augmented generation systems can surface or amplify false, manipulated, or low-quality information. The research problem spans detection (is this claim/content misleading?), retrieval-system design (how do you rank for *trustworthiness*, not just relevance/engagement?), and evaluation (how do you even measure "trustworthy" retrieval rigorously?).

**Why it matters now.** Misinformation research has matured from a purely NLP-classification problem into a full information-retrieval-systems problem, especially as RAG systems risk retrieving and confidently repeating false information; election-integrity and public-health misinformation remain persistent, globally recurring concerns that keep this research area continuously funded and relevant.

**Why it will remain important.** As long as information systems mediate what billions of people believe (a permanent feature of a connected world), trustworthy retrieval and misinformation-resilience will remain core, high-stakes research problems — not tied to any single platform or current-events cycle.

**Current activity and maturity.** Mature as an NLP-classification problem (many fake-news datasets/classifiers exist); still actively evolving as a *systems/retrieval* problem (trustworthy RAG, source-credibility-aware ranking, misinformation propagation modeling in social networks).

**Influential/representative work.** Long-standing lineage from early "fake news detection" NLP work through to current RAG-hallucination and source-attribution research; SIGIR and TREC (Text REtrieval Conference) have run dedicated misinformation/health-misinformation retrieval tracks in recent years.

**Venues.** SIGIR, WWW (The Web Conference), CIKM, WSDM, ACL/EMNLP (NLP-classification angle), TREC (shared-task/benchmark venue, good structured entry point).

**Competitiveness.** High at SIGIR/WWW (typically ~18–22% acceptance); TREC shared tasks are an excellent, less-competitive, well-structured way to produce a rigorous, benchmarked undergraduate contribution (you get data, a task definition, and comparability "for free").

**Undergraduate thesis potential.** Strong — participating in or replicating a TREC-style misinformation/health-misinformation retrieval task, or building a Bangla-language misinformation-detection benchmark (an area with very little existing work), is realistic and well-scoped.

**Grad-school/scholarship value.** Good — combines NLP, IR systems, and social-impact framing; particularly appealing if you can show both technical rigor (proper IR evaluation methodology) and awareness of real-world stakes.

**Bangladesh relevance.** Very high: Bangladesh has experienced serious real-world harms from social-media misinformation (communal violence incidents linked to viral rumors, health misinformation during COVID-19), and Bangla-language misinformation detection/retrieval is almost entirely unaddressed by existing (English-centric) research — another strong "global problem, locally under-served" pairing.

**Possible thesis directions.**
- Build and benchmark a Bangla-language misinformation/rumor-detection dataset and classifier, following rigorous IR/NLP evaluation methodology.
- Study of misinformation propagation patterns in a Bangladeshi social-media dataset (network analysis + content analysis).
- Trustworthy-RAG evaluation: measure how often a RAG pipeline retrieves and repeats misinformation for Bangla-language health/political queries, and propose a mitigation.
- Replicate/extend a TREC health-misinformation retrieval task methodology on a South Asian language/dataset.

**Skills/resources/difficulty.** NLP, information-retrieval evaluation methodology (precision/recall/NDCG etc.), some network analysis, Bangla language processing. Public datasets and shared-task frameworks (TREC) lower the resource bar significantly. Difficulty: Medium.

**Limitations/risks.** Handling real misinformation/social-media data requires care around platform terms-of-service, privacy, and psychological content-exposure for you as a researcher; plan data collection and ethics review early, and consider synthetic/curated datasets as a safer complement to real social-media data.

---

## 16. Domain-Specific Compilers for Heterogeneous & AI Accelerator Hardware

**Research problem.** Modern hardware is increasingly heterogeneous (CPUs, GPUs, TPUs, NPUs, FPGAs), each with very different programming models and performance characteristics. General-purpose compilers can't optimally target all of them — so there's a growing need for **domain-specific compilers** (e.g., MLIR-based, tensor-compiler stacks like TVM/XLA/Triton) that can take a high-level program and generate efficient, hardware-specific code automatically.

**Why it matters now.** This is one of the fastest-growing subfields of programming-languages/compilers research precisely *because* of the AI accelerator boom — but the compiler techniques themselves (auto-scheduling, tensor-layout optimization, kernel fusion, intermediate-representation design) are general PL/systems contributions independent of any specific AI model.

**Why it will remain important.** Hardware heterogeneity is a structural, permanent trend (not just an AI-era artifact) — as long as new specialized chips keep appearing (which shows no sign of stopping), the "how do we compile efficiently to new hardware" problem persists as a foundational systems/PL research direction.

**Current activity and maturity.** Very active, with a strong existing toolkit (MLIR, TVM, XLA, Triton) that provides solid infrastructure to build on rather than starting from scratch — meaning a well-scoped extension/optimization contribution is realistic without building a compiler from zero.

**Influential/representative work.** MLIR (multi-level IR framework, widely adopted since ~2019); TVM/Ansor auto-scheduling; Triton (OpenAI's GPU-kernel DSL/compiler); ongoing PLDI/ASPLOS/MLSys papers on tensor-compiler optimization.

**Venues.** PLDI, POPL, CGO (Code Generation and Optimization), ASPLOS, MLSys (a newer, compiler/systems-for-ML-focused venue).

**Competitiveness.** High at PLDI/POPL (typically ~20–24% acceptance, very rigorous); CGO and MLSys are somewhat more approachable and highly relevant/well-regarded, especially MLSys for AI-hardware-compiler work specifically.

**Undergraduate thesis potential.** Good — extending an existing open-source compiler framework (e.g., adding a new optimization pass to TVM/MLIR for a specific kernel type or hardware target) is a concrete, buildable, and well-scoped contribution; building a full new compiler from scratch is not realistic in one semester.

**Grad-school/scholarship value.** High — PL/compilers is one of the most theoretically respected CS subfields, and "systems-for-ML" (compiler optimization for AI hardware specifically) is currently one of the most recruited PhD specializations by both academia and industry (NVIDIA, Google, Meta all have dedicated compiler teams).

**Bangladesh relevance.** Low-to-moderate directly (Bangladesh doesn't currently design accelerator hardware), but the *skills* (compiler engineering, systems optimization) are highly portable and valuable, and edge-AI-compiler work (optimizing models for cheap, locally-available hardware) has real local relevance for cost-constrained deployment.

**Possible thesis directions.**
- Add/evaluate a new optimization pass (e.g., operator fusion, memory-layout transformation) in an open-source tensor compiler (TVM or MLIR-based) for a specific kernel class.
- Benchmark and analyze auto-scheduling search-space effectiveness (Ansor-style) on a new hardware target (e.g., a specific edge NPU or embedded GPU).
- Compiler-level energy/latency optimization study for deploying models on cheap, locally-available edge hardware (Raspberry Pi, low-cost NPUs) — a genuinely Bangladesh-relevant "green/frugal AI infrastructure" angle.
- Comparative study of compiler-generated code quality across TVM/XLA/Triton for a fixed set of representative kernels.

**Skills/resources/difficulty.** Strong programming-languages/compilers fundamentals, C++/Python, computer architecture basics, willingness to read dense open-source codebases (TVM/MLIR are large). No exotic hardware strictly required (can target CPU/commodity GPU), though access to specific accelerators strengthens the contribution. Difficulty: Hard (steep codebase learning curve, but well-defined once scoped).

**Limitations/risks.** The learning curve to become productive in a large compiler codebase (MLIR/TVM) is real and can eat a third of your semester if not planned for — start with the framework's own tutorials/examples in week one, and pick your optimization target only after you can already build and run the existing pipeline end-to-end.

---

## 17. Perceptual Rendering & Haptics for AR/VR/XR Systems

**Research problem.** Immersive AR/VR/XR systems must render visuals, audio, and (increasingly) touch/force feedback (haptics) convincingly and in real time, while working within tight latency budgets (delay causes motion sickness) and limited hardware (mobile/standalone headsets). Open problems span perceptually-optimized rendering (exploiting human visual/haptic perception limits to save compute), realistic haptic feedback hardware/software, and cross-modal (visual+haptic+audio) consistency.

**Why it matters now.** XR hardware (Apple Vision Pro, Meta Quest line, and various enterprise headsets) has matured enough that software/perceptual bottlenecks — not hardware alone — are now the limiting factor for mainstream adoption; haptics research specifically is seeing renewed investment as a key unlock for "presence" in VR/AR (surgical training, remote-manipulation, education use cases).

**Why it will remain important.** Immersive computing is a long-horizon computing paradigm (alongside desktop and mobile), and human perceptual/haptic constraints are permanent — perceptually-optimized rendering and haptic-feedback research will remain relevant across hardware generations.

**Current activity and maturity.** Graphics/rendering side is mature (decades of foveated-rendering, perceptual-optimization research); haptics is comparatively less mature and offers more open problems, especially in low-cost/accessible haptic feedback (relevant for resource-constrained settings).

**Influential/representative work.** Foveated rendering research (exploiting reduced peripheral visual acuity to cut GPU workload); recent SIGGRAPH/SIGGRAPH Asia papers on perceptually-driven level-of-detail and haptic rendering; IEEE VR/ISMAR papers on latency-perception trade-offs.

**Venues.** SIGGRAPH / SIGGRAPH Asia (flagship graphics venues, extremely competitive), IEEE VR, ISMAR (IEEE International Symposium on Mixed and Augmented Reality), ACM Symposium on Applied Perception (SAP), IEEE World Haptics Conference.

**Competitiveness.** Very high at SIGGRAPH (typically ~20–26% acceptance out of a huge submission pool, and extremely high production-quality expectations); IEEE VR/ISMAR and the Haptics-specific venues are more attainable and still well-respected within XR research specifically.

**Undergraduate thesis potential.** Good if scoped to software/perceptual-study work (e.g., a user study measuring perceptual thresholds for a specific rendering shortcut, or building a low-cost haptic-feedback prototype); full production-quality SIGGRAPH-level rendering contributions are hard to match without a graphics lab's resources.

**Grad-school/scholarship value.** Good — graphics/HCI/XR PhD programs value both the technical (rendering/optimization) and human-perception (user study) sides, and showing you can do rigorous perceptual user studies is a distinctive skill.

**Bangladesh relevance.** Moderate: XR for education/vocational training (e.g., low-cost VR-based skills training for garment-industry or agricultural workers) and telemedicine/remote-surgery-training applications are realistic, locally meaningful application domains, even if XR hardware itself isn't manufactured locally.

**Possible thesis directions.**
- User study measuring acceptable perceptual/rendering-quality trade-offs (e.g., foveated rendering thresholds) on accessible/mobile VR hardware.
- Low-cost haptic-feedback device design + evaluation for a specific training use case (e.g., surgical or vocational-skill training).
- Latency-perception study: how much end-to-end latency is tolerable before presence/immersion breaks down, for a specific task type.
- Educational-XR prototype (e.g., a VR chemistry-lab or vocational-training simulation) with a rigorous learning-outcomes user study — bridges HCI, graphics, and education research.

**Skills/resources/difficulty.** Computer graphics fundamentals, Unity/Unreal or WebXR development, basic human-perception/psychophysics knowledge, user-study methodology. Needs at least one VR/AR headset (Quest-class devices are relatively affordable) or can be done with WebXR/mobile-AR for lower-cost alternatives. Difficulty: Medium.

**Limitations/risks.** Hardware access (headsets) can be a real constraint depending on your department's lab resources; a mobile-AR (phone-based) or WebXR-based thesis is a lower-cost, still-legitimate fallback if dedicated VR/haptic hardware isn't available.

---

## 18. Secure Real-Time Fraud Detection & Digital Payment Systems (FinTech)

**Research problem.** Mobile money and digital-payment systems (e.g., bKash, Nagad, M-Pesa-style platforms) process enormous transaction volumes in real time, and fraud (SIM-swap attacks, social-engineering scams, account-takeover, money-laundering layering) evolves faster than static rule-based defenses can keep up with. The research problem is building fraud-detection and secure-transaction-authentication systems that are accurate, fast (sub-second), explainable (for regulatory/dispute purposes), and robust to adversarial adaptation by fraudsters — all under strict low-latency, high-throughput constraints.

**Why it matters now.** Mobile-money adoption has exploded across the Global South specifically (making this a genuinely global-South-centered research problem, not an afterthought), and financial regulators worldwide are increasingly demanding explainable, auditable fraud-detection systems (not black-box models) — creating active research tension between detection accuracy and explainability/regulatory compliance.

**Why it will remain important.** Digital payments are structurally replacing cash globally, and fraud is an adversarial, continuously evolving problem (attackers adapt to defenses) — meaning this is a permanent arms race, not a solvable-once problem, ensuring long-term research relevance.

**Current activity and maturity.** Methodologically mature (graph-based fraud detection, real-time streaming ML, anomaly detection are established techniques) but continuously challenged by new fraud patterns and by the tension between model complexity and real-time/explainability constraints — an area where "keeping up" itself is the ongoing research contribution.

**Influential/representative work.** Graph neural network approaches to transaction-network fraud detection; real-time streaming fraud-detection systems (industry + academic collaboration papers, e.g., from PayPal, Visa research teams); central-bank-digital-currency (CBDC) security/design research (an adjacent, fast-growing area as many central banks, including Bangladesh Bank, explore CBDC pilots).

**Venues.** ACM CCS/IEEE S&P (security angle), KDD (Knowledge Discovery and Data Mining — fraud-detection-as-data-mining angle), AFT (Advances in Financial Technologies), Financial Cryptography (FC), ACM International Conference on AI in Finance (ICAIF).

**Competitiveness.** High at CCS/S&P/KDD (typically ~15–20% acceptance); AFT, FC, and ICAIF are more specialized, somewhat more attainable, and highly relevant venues specifically for finance-security-systems work.

**Undergraduate thesis potential.** Strong — fraud-detection research is naturally data-driven and benchmarkable; you can work with public fraud-detection datasets (e.g., Kaggle's credit-card-fraud datasets, or synthetic transaction-network generators) or, ideally, a real (anonymized) local mobile-money dataset if you can arrange access through a university-industry partnership.

**Grad-school/scholarship value.** High, especially if you frame it as **both** a technical (graph ML / real-time systems) and a policy-relevant (explainability, financial inclusion) contribution — this dual framing is attractive to both technical PhD programs and development-economics-adjacent programs/scholarships.

**Bangladesh relevance.** Extremely high and immediate: Bangladesh is one of the world's largest and fastest-growing mobile-financial-services markets (bKash alone serves tens of millions of users), fraud is a well-documented, serious real-world problem, and there is essentially no published academic research on Bangladesh-specific mobile-money fraud patterns — a rare, high-impact "obviously needed, currently missing" thesis opportunity.

**Possible thesis directions.**
- Graph-based fraud-detection model for mobile-money transaction networks, evaluated on a public or (with permission) real anonymized dataset.
- Explainable-AI framework for fraud-detection decisions tailored to regulatory/dispute-resolution needs (e.g., for Bangladesh Bank compliance contexts).
- Real-time streaming fraud-detection system benchmark (latency/throughput/accuracy trade-offs) suitable for mobile-money-scale transaction volumes.
- Security analysis of SIM-swap/social-engineering attack vectors specific to mobile-money authentication flows in South Asia, with proposed mitigations.

**Skills/resources/difficulty.** Machine learning (especially graph neural networks and anomaly detection), data engineering, some financial-domain knowledge, security/threat-modeling basics. Public datasets are accessible; a real local dataset would need an industry partnership (worth pursuing early, as it dramatically strengthens the thesis). Difficulty: Medium.

**Limitations/risks.** Getting access to real, sensitive financial-transaction data is genuinely hard (privacy, regulatory, and competitive-sensitivity concerns) — start industry-partnership conversations very early in the semester, and have a public-dataset-based fallback plan ready so your thesis timeline doesn't depend entirely on data access that may not materialize.

---

# Comparative Summary

This table gives a relative (not absolute) comparison across the factors you asked about. "High/Med/Low" reflects informed judgment based on the research above, not a precise metric.

| # | Area | Academic Significance | Future Relevance | Novelty/Opportunity | Undergrad Feasibility | Publication Potential | Grad-School Value | Dataset/Tool Availability | Bangladesh Applicability |
|---|------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | PQC Migration | High | Very High | Med (systems angle) / Low (new-algorithm angle) | High (measurement) | Med–High | High | High (open TLS/crypto libraries) | High |
| 2 | Cloud/IoT Digital Forensics | Med–High | High | High | High | Medium | Med–High | Med (need cloud/IoT testbed) | High |
| 3 | ZK Proofs for Blockchain | High | High | High (systems) / Med (theory, needs deep math) | Med | Med–High | Very High | High (open-source ZK libraries) | Med (emerging) |
| 4 | Federated Learning at Edge | High | High | Med (crowded; needs sharp angle) | High | Med–High | High | High (open frameworks + public data) | Very High |
| 5 | Serverless Cold-Start/State | High | High | Med–High | Med (needs cloud access) | Med (top venues hard) / High (workshop-level) | High | Med (cloud credits needed) | Medium |
| 6 | Carbon-Aware Computing | High (newly prestigious) | Very High | High (young field) | High (simulation-based) | Med–High | High | High (public traces/APIs) | High (novel local angle) |
| 7 | Formal Verification of Autonomy | High | High | Med (established methods, new domain) | Med (steep learning curve) | Med | High (theory signal) | High (free tools) | Med–Low (emerging) |
| 8 | Vector DB / Learned Indexes | High | Very High | High | High | High | High | High (public benchmarks) | Medium |
| 9 | Pangenome Graphs | High | High | High | Med (needs bio background) | Med–High | High | High (public genomic data) | High (underexplored locally) |
| 10 | Clinical NLP / FHIR | High | High | Very High (esp. for Bangla) | High | Med–High | High | Med (real data hard; public EN data OK) | Very High |
| 11 | Soft/Swarm Robotics | Med–High | High | High (soft swarms very young) | Med (hardware access needed) | High (ICRA/IROS ~40-46% accept.) | High | Med (needs lab/fab access) | Medium (emerging) |
| 12 | Quantum Networking | High (theory) | High (strategic) | High | Med (simulator-based OK) | Med (niche venues) | Very High (prestige) | High (free simulators) | Low (speculative) |
| 13 | 6G / Programmable Networking | High | High | Med | Med (real testbeds scarce) | Med (top venues very hard) | High | Med (simulators OK, real data scarce) | High |
| 14 | Accessible HCI (low-resource) | Med–High | High | Very High (esp. for Bangla) | Very High | High (ASSETS/COMPASS attainable) | High | High (just need participants) | Very High |
| 15 | Misinformation/Trustworthy IR | High | High | Very High (esp. for Bangla) | High | High (TREC is a great entry) | Good | High (TREC + public data) | Very High |
| 16 | Domain-Specific Compilers | High | Very High | Med (crowded but well-funded) | Med (steep codebase curve) | Med (PLDI/POPL hard) / High (MLSys/CGO) | Very High | High (open-source TVM/MLIR) | Low–Med |
| 17 | AR/VR/XR Haptics & Perception | Med–High | High | High | Med (hardware-dependent) | Med (SIGGRAPH very hard) / High (IEEE VR/ISMAR) | Good | Med (headset access needed) | Medium |
| 18 | FinTech Fraud Detection | Med–High | Very High | Very High (esp. locally) | High | Med–High | High | Med (real data hard, public OK) | Very High |

### Key trade-offs to weigh

- **Prestige vs. accessibility of venues.** Areas like ZK proofs, serverless systems, quantum networking, and domain-specific compilers have *very* high-prestige flagship venues (CCS, OSDI, QIP, PLDI) that are extremely hard to publish in as an undergraduate — but nearly all of them also have strong, respected "tier-2" venues (workshops, MLSys, CGO, QCNC, FMAS) that are realistic and still valuable for grad applications. Don't chase the flagship venue as your only bar of success.
- **Novelty vs. safety.** The most novel, least-crowded angles here (Bangla clinical NLP, Bangla misinformation detection, Bangladesh-specific mobile-money fraud, carbon-aware scheduling for the Bangladesh grid) are novel *precisely because* almost nobody has done them — which means less prior work to lean on, but also a much lower bar to be "the first" at something citable.
- **Hardware/data dependency is the single biggest feasibility risk.** Soft robotics, XR/haptics, and 6G/testbed networking are excellent research areas but are the most vulnerable to your department's actual lab/hardware access. Simulation-based, open-dataset areas (vector databases, carbon-aware scheduling, formal verification, quantum-network simulation) are the safest bets if your institution has limited lab infrastructure.
- **Math/theory depth vs. systems/engineering depth.** If you're stronger in discrete math/theory, lean toward formal verification, ZK proofs (theory side), or quantum networking. If you're stronger in systems/engineering, lean toward serverless systems, vector databases, carbon-aware scheduling, or domain-specific compilers.
- **Global-problem framing vs. Bangladesh-specific novelty.** Several areas (14, 10, 15, 18, 4, 6, 9) let you write a thesis that is *simultaneously* addressing a recognized global research problem *and* filling an almost complete regional research gap — this dual framing tends to be the most persuasive combination for grad-school applications, since it shows both technical seriousness and independent judgment about what's worth studying.

---

# Top Picks: 5–8 Especially Promising Directions

Balancing research depth, originality, feasibility for a one-semester undergraduate thesis, future relevance, and graduate-school value, these stand out most:

**1. Clinical NLP & Semantic Interoperability for Bangla Healthcare (Area 10).** This is arguably the single strongest opportunity on this list: a nearly unstudied language-and-region combination, feasible with existing NLP tools, directly useful to Bangladesh's health system, and matched to an active, internationally recognized research front (CL4Health, FHIR interoperability). It tells a compelling, memorable story for grad applications: technical NLP skill *plus* independent judgment to identify and address a real, underserved problem.

**2. Bangla Misinformation Detection & Trustworthy Retrieval (Area 15).** Similarly underexplored, with the added benefit of TREC-style shared tasks giving you a ready-made, rigorous evaluation methodology to build on rather than invent from scratch — lowering execution risk while keeping novelty high.

**3. Carbon-Aware Computing for the Bangladesh Grid Context (Area 6).** A genuinely prestigious, fast-rising systems-research area (SIGMETRICS Best Student Paper 2024, ASPLOS 2024) that is entirely simulation/public-data feasible, requires no expensive lab hardware, and gives you a distinctive, non-generic sustainability angle that most applicants won't have.

**4. Vector Databases & Learned Indexes (Area 8).** The most "hot right now" systems-research area on this list with dozens of 2025–2026 SIGMOD/VLDB papers, extremely buildable with public benchmarks and commodity hardware, and directly relevant to the RAG/LLM-infrastructure boom that graduate programs are actively hiring/funding around — a technically rigorous, low-resource-risk choice.

**5. Federated Learning at the Edge for Low-Connectivity Healthcare/Agriculture (Area 4).** Genuinely global research problem (privacy-preserving distributed ML) with a sharp, well-motivated Bangladesh angle (rural connectivity, fragmented healthcare data) that gives your otherwise-crowded FL thesis a distinctive, defensible novelty claim.

**6. Post-Quantum Cryptography Readiness Measurement (Area 1).** Rides a genuinely urgent, well-funded global wave (NIST standards, national migration mandates) with a concrete, feasible undergraduate angle (empirical measurement of regional PQC adoption) that nobody appears to have done for Bangladesh/South Asia specifically — strong signal of both technical and strategic thinking.

**7. Digital Forensics for Cloud-Native/Ephemeral Systems (Area 2).** A genuine, persistent methodological gap in a security subfield that is less oversubscribed than mainstream cybersecurity, buildable with free-tier cloud resources, and pairs well with Bangladesh's growing fintech/e-government cloud footprint for a locally grounded angle.

**8. Fraud Detection for Mobile Financial Services (Area 18).** An area with obvious, large-scale local stakes (Bangladesh's massive mobile-money ecosystem), strong methodological grounding (graph ML, real-time systems), and a compelling dual technical/policy framing — provided you start pursuing an industry-data partnership very early, since that access question is the main risk to manage.

**A general note on choosing among these:** the strongest single differentiator for grad-school applications is usually not "which exact subfield sounds most impressive" but **how well you can show a genuine, well-reasoned research question, rigorous methodology, and honest handling of your work's limitations** — several of the areas above (especially 10, 15, 6, and 8) let you demonstrate all three while also filling a real, citable gap in the literature. Pick the one where your own genuine curiosity and your department's actual resources (advisor expertise, lab/compute access, potential industry contacts) line up best — that alignment will matter more to your thesis quality than the topic's abstract prestige.
