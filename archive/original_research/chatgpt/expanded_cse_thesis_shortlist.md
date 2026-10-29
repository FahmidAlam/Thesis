# Expanded CSE Thesis Shortlist: Eight Candidates with Methods, Resources, Scores, and Risk Controls

**Prepared:** 10 October 2026  
**Student context:** Final-year undergraduate CSE; two semesters; undergraduate-scale compute and budget assumed  
**Important:** Scores are decision aids, not objective publication probabilities. Novelty remains provisional until the exact gap is checked against newer literature.

## 1. Fifteen-topic longlist

| # | Candidate title | Main domain | Why it may work | Early warning |
|---:|---|---|---|---|
| 1 | Robust Bengali Information Retrieval Under Query-Form Variation | IR / low-resource computing | Public benchmark and established metrics; no large model training required | Need human-validated query variants and current novelty check |
| 2 | Exploit-Aware Prioritization of Open-Source Dependency Vulnerabilities | Cybersecurity / software supply chain | Important problem; public OSV, CISA KEV and package metadata | KEV-to-package overlap may be sparse |
| 3 | Benchmarking Automated Detection of API Authorization Failures | Application security | Testable flaw taxonomy and a local vulnerable app | Single app limits external validity |
| 4 | Repeatability of Energy and Carbon Measurements for Software Workloads | Green software / systems | Measurement methodology is an active concern | Need credible energy instrumentation |
| 5 | Event-Held-Out Evaluation of Sentinel-1 Flood Segmentation | Climate / geospatial CSE | Public benchmark and meaningful disaster use case | Geospatial learning curve and label uncertainty |
| 6 | Correctness–Latency Trade-offs in Streaming Pipelines with Unreliable Events | Data engineering / distributed systems | Controlled local setup; no specialist hardware | Must isolate a specific question |
| 7 | Missingness and Coverage Bias in Open Air-Quality Data | Data science / environmental computing | Open data, important measurement problem | City and sensor coverage may be inconsistent |
| 8 | Calibration and Abstention Under Crop-Disease Dataset Shift | Agriculture / trustworthy AI | Real issue with public datasets | Active, saturated field of work |
| 9 | Leakage-Safe Evaluation of Environmental Prediction Benchmarks | Research methods / scientific computing | Reproducibility and realistic split design matter | Can become broad or duplicative of #5 |
| 10 | Time-to-Remediation Patterns in Vulnerable Package Versions | Software engineering / security | Public advisory/version history may permit longitudinal analysis | Missing/fuzzy timestamps and ecosystem differences |
| 11 | Tail-Latency and Recovery of an Edge/Cloud Service Under Network Failure | Distributed systems | Reproducible local fault injection | Must keep deployment architecture small |
| 12 | Query Plans and Indexing Under Tight Memory Budgets | Databases / systems | Controlled benchmark, classic CSE depth | Need a representative workload and hypothesis |
| 13 | Signed Audit Logs vs Merkle Trees vs a Conventional Database | Trusted systems | Clear correctness/storage/latency evaluation | Blockchain/provenance area needs a strong threat model |
| 14 | Cross-City Transfer and Data Quality in Air-Pollution Time Series | Environmental computing | Combines regional importance with measurable transfer | Requires stable station coverage and harmonized metadata |
| 15 | Reliable Emergency Information on Low-Bandwidth Devices | Accessible computing / HCI | Social value and measurable accessibility tasks | Overlaps previous HCI exploration; participant ethics |

The shortlist below keeps a mix of information retrieval, security, systems, environmental computing and data engineering; it does not allocate equal space to each field simply for symmetry.

## 2. Weighted ranking

Weights requested for this screening are: gap strength 20%, novelty 15%, importance 15%, feasibility 15%, data/resources 10%, evaluation clarity 10%, publication potential 10%, graduate-study skills 5%.

Scores are each out of 10. Weighted total = sum(score × criterion weight) / 100, yielding a result out of 10. Totals are approximate because the underlying evidence and available hardware are not yet fully known.

| Rank | Candidate | Gap 20% | Novelty 15% | Importance 15% | Feasibility 15% | Resources 10% | Evaluation 10% | Publication 10% | Skills 5% | Weighted score /10 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Bengali IR robustness | 7.5 | 7.5 | 8.0 | 9.0 | 8.5 | 9.0 | 7.5 | 8.0 | **8.08** |
| 2 | Dependency vulnerability prioritization | 7.5 | 7.0 | 9.0 | 7.5 | 8.0 | 8.0 | 7.5 | 9.0 | **7.83** |
| 3 | Software-energy measurement repeatability | 7.5 | 7.0 | 8.5 | 8.0 | 8.0 | 8.5 | 7.0 | 8.5 | **7.80** |
| 4 | API authorization test coverage | 7.0 | 6.5 | 8.5 | 8.0 | 8.0 | 9.0 | 7.0 | 9.0 | **7.70** |
| 5 | Event-held-out flood mapping | 7.5 | 7.0 | 9.0 | 6.5 | 7.0 | 8.5 | 7.5 | 8.5 | **7.60** |
| 6 | Streaming pipeline correctness | 7.0 | 6.5 | 8.0 | 8.0 | 8.5 | 8.5 | 7.0 | 8.5 | **7.60** |
| 7 | OpenAQ missingness/coverage analysis | 7.0 | 6.5 | 8.5 | 7.0 | 7.0 | 8.0 | 7.0 | 8.0 | **7.30** |
| 8 | Crop disease cross-domain reliability | 6.5 | 5.5 | 8.0 | 8.0 | 8.5 | 8.5 | 6.5 | 7.5 | **7.25** |

**How to read this ranking:** The Bengali IR option wins mostly on evaluability and low risk, not because NLP is automatically superior. The supply-chain topic offers stronger direct security/industry value but has a label-matching risk. The green-software topic is very attractive only if energy measurement works on available hardware. A high score cannot override those kill criteria.

---

## Topic 1 — Robust Bengali Information Retrieval Under Orthographic and Query-Form Variation

### 1. Proposed title

**Robust Bengali Information Retrieval Under Orthographic and Query-Form Variation: A Reproducible Comparison of Lexical, Dense, and Hybrid Search**

### 2. Domain

Information retrieval (IR), low-resource language computing, data-centric evaluation. This is not a model-training thesis by default; the main work is a benchmark, controlled tests and analysis.

### 3. Real-world problem

A search engine may work well for clean, well-formed Bengali text but fail when users make spelling variations, type Romanized Bangla, mix English terms into Bengali, or enter very short queries. Relevant information can then be effectively inaccessible even when the document exists.

### 4–5. Background and provisional gap

MIRACL is a multilingual retrieval benchmark that includes Bengali and supplies human-judged queries/passages and baseline results ([Zhang et al., 2023](https://aclanthology.org/2023.tacl-1.63/)). Its reported Bengali dev results show a meaningful comparison space between BM25 and hybrid lexical/dense retrieval. BEIR demonstrates that models can behave differently across retrieval tasks and that lexical retrieval remains a serious baseline ([Thakur et al.](https://arxiv.org/abs/2104.08663)).

**Gap hypothesis — moderate, unverified for novelty:** A standard benchmark result may not capture robustness to realistic Bengali query forms. The exact recent literature on transliteration, code-mixing and query spelling must be reviewed. If equivalent challenge sets already exist, position the work as a careful replication/extension of an under-evaluated query category rather than claiming first discovery.

### 6. Research questions

- RQ1: How much do nDCG@10, MRR@10 and Recall@100 change for validated spelling, Romanized Bangla and code-mixed variants relative to the original query?
- RQ2: Which retrieval family—BM25, multilingual dense retrieval, or a hybrid—degrades least for each query-variation type?
- RQ3: Are gains robust across query length and topic, or concentrated in a small subset?
- RQ4: What is the latency and memory cost per query for each retrieval approach on the same machine?

### 7. Methodology

1. Download and inspect the official Bengali MIRACL split; confirm data access and license terms before redistribution.
2. Reproduce at least one published lexical baseline and one reported neural/hybrid baseline as closely as available software permits.
3. Choose a manageable subset (for example, 150–250 held-out queries) for a manually validated robustness challenge set. Create transformations such as common spelling variants, Roman-script transliteration, Bangla-English code-mixing and shortened/underspecified wording. Keep the original query linked to each variant.
4. Ask at least two Bengali-proficient reviewers to check whether each transformed query preserves the intended information need; report agreements and remove meaning-changing items.
5. Freeze the test set before tuning. Tune only on training/development data; avoid repeated testing against the final set.
6. Run BM25, one off-the-shelf multilingual dense model, and a hybrid combination. Do not fine-tune large models unless the baseline experiment is already reproducible and the supervisor approves the extra scope.
7. Report per-transformation results, macro averages, paired bootstrap confidence intervals or an appropriate paired significance test, error examples, latency and memory.
8. Publish the test construction recipe and code, while respecting the source dataset license and not redistributing restricted content.

### 8. Data and resources

- [MIRACL official site](https://miracl.ai/) and [TACL paper/data description](https://aclanthology.org/2023.tacl-1.63/). The benchmark is based on Wikipedia retrieval and has a Bengali subset. Check the official terms and exact split format before use.
- [BEIR](https://github.com/beir-cellar/beir) as a methodological reference for heterogeneous IR testing; it is not a replacement for Bengali data.
- Software: Python, Pyserini/Lucene or Elasticsearch/OpenSearch for BM25, Hugging Face/SentenceTransformers or the original released MIRACL baseline implementation for dense retrieval, standard IR evaluation tools. Choose one stack and pin versions.
- Hardware: CPU-only baseline is possible; dense embedding can be slower without GPU. Keep the test collection small enough for available RAM and storage.
- People/ethics: two or more reviewers for meaning-preservation checks. This is not a sensitive-user-data study, but follow supervisor requirements for participants/consent.

### 9. Baselines and evaluation

- **Baselines:** BM25; the same dense-retrieval family as the selected published benchmark baseline where reproducible; linear/rank hybrid; optionally a cross-encoder reranker only if compute allows.
- **Metrics:** nDCG@10, MRR@10, Recall@100; relative performance drop against original queries; latency (median and p95), index/model memory.
- **Statistics:** per-query paired bootstrap intervals or Wilcoxon signed-rank test; report effect sizes and sample sizes, not only p-values.
- **Validity:** query variants are not natural logs unless actually collected as such. Describe them as a human-validated challenge set. Keep data splits and model-selection steps separate.

### 10. Expected contribution

A small reproducible test set, a breakdown of retrieval failure by query variation, and evidence on whether hybrid retrieval improves robustness enough to justify cost. A negative result can still be useful if it is well controlled.

### 11–12. Risks and fallback

- **Risk:** Query variants do not preserve meaning. **Mitigation:** native-speaker checks, agreement reporting and rejection of ambiguous cases.
- **Risk:** The scope of Bengali transliteration is too broad. **Mitigation:** limit variants to two or three types.
- **Risk:** Recent work already covers the gap. **Mitigation:** change the transformation or frame as a reproducibility benchmark with a more defensible evaluation setting.
- **Fallback:** Use only spelling and short-query variation; compare BM25 and one multilingual dense model. This is still a credible, well-documented empirical thesis if the hypothesis and analysis are sound.

### 13. Two-semester timeline

**Semester 1 / proposal and pre-defence**
- Weeks 1–2: related-work map and download/inspect MIRACL.
- Weeks 3–4: reproduce BM25; make a data-card/split checklist and draft final RQs.
- Weeks 5–7: baseline dense/hybrid setup; assess runtime/memory.
- Weeks 8–10: design challenge-set protocol, reviewer instructions and ethics/supervisor approval if required.
- Weeks 11–12: pilot 30–50 variants, check reliability and adjust the scope.
- Weeks 13–14: preliminary metrics/error examples, methodology write-up and pre-defence.

**Semester 2 / final thesis**
- Weeks 1–3: freeze test-set protocol and finish variant validation.
- Weeks 4–6: final runs, repeated evaluation and confidence intervals.
- Weeks 7–8: latency/memory runs and error analysis.
- Weeks 9–10: sensitivity checks and reproducibility package.
- Weeks 11–13: thesis drafting/revision.
- Weeks 14–15: final defence slides and practice.

### 14–15. Suitability and literature

Good fit for an undergraduate because the problem is experimentally clear and can be narrowed without expensive training. Skills: IR evaluation, dataset design, reproducible experimentation, multilingual text processing, statistics and performance measurement. It can connect to search systems, digital inclusion and multilingual information access.

Key literature: [MIRACL (2023)](https://aclanthology.org/2023.tacl-1.63/); [BEIR (2021)](https://arxiv.org/abs/2104.08663). These are starting points, not a complete related-work set.

---

## Topic 2 — Exploit-Aware Prioritization of Open-Source Dependency Vulnerabilities

### 1. Proposed title

**Beyond Severity-Only Triage: An Empirical Evaluation of Exploitation Evidence and Package-Health Signals for Open-Source Dependency Vulnerability Prioritization**

### 2. Domain

Cybersecurity, software supply-chain security, software repository mining and risk-based maintenance.

### 3. Real-world problem

Projects often produce many dependency warnings. A severity score is useful, but a maintainer also wants to know which warnings deserve immediate attention. Known exploitation evidence and selected maintenance/security-health signals may help rank alerts, but those signals could also mislead.

### 4–5. Background and provisional gap

OSV makes package-version vulnerability queries available ([API](https://google.github.io/osv.dev/api/)); CISA's KEV catalogue identifies vulnerabilities known to have been exploited in the wild and offers CSV/JSON formats ([CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)). OpenSSF Scorecard assesses several repository security practices ([project](https://openssf.org/projects/scorecard/)). A 2025 dataset paper maps vulnerabilities to package versions across npm, PyPI, Cargo and RubyGems ([paper](https://doi.org/10.1016/j.dib.2025.111903)); a separate 2025 MSR paper evaluates use of OWASP Dependency-Check in Apache projects ([paper](https://doi.org/10.1109/MSR66628.2025.00027)).

**Gap hypothesis — moderate:** There may be value in evaluating whether a narrowly defined multi-signal ranking improves the *triage order* versus severity-only ranking, but the novelty of the feature combination is not established. Search recent vulnerability prioritization, exploit prediction, EPSS, KEV, package health, and dependency reachability studies before finalizing.

### 6. Research questions

- RQ1: In a dated sample of public project dependency manifests, how many vulnerable direct and transitive dependency instances can be identified and linked reliably to OSV records?
- RQ2: Compared with severity-only ranking, does adding known-exploitation evidence improve top-k retrieval of KEV-listed vulnerabilities?
- RQ3: Do one or two predeclared package-health signals improve ranking, or mainly add noise?
- RQ4: How do results vary between npm and PyPI and between direct and transitive dependencies?

### 7. Methodology

1. Run a two-week data feasibility check on one ecosystem first (Python/PyPI or npm). Include a second ecosystem only if the join quality is adequate.
2. Select a manageable cohort of actively maintained public projects using transparent criteria; collect package manifests/lockfiles and commit hash/date snapshots.
3. Extract direct/transitive dependency versions. Query OSV or use a dated public snapshot; preserve advisory identifiers and version ranges.
4. Add CISA KEV matching by CVE or documented mapping. Record unmatched records and never treat unmatched as “safe.”
5. Capture a limited set of repository-health features (for example, a small number of OpenSSF Scorecard checks) and freeze them at a documented date to reduce temporal leakage.
6. Compare predeclared ranking policies: severity-only; severity plus KEV evidence; severity plus selected package-health signals; a combined ranking.
7. Evaluate top-k known-exploited recall/precision, nDCG or average precision, alert volume before first known-exploited item, and ecosystem breakdown. Use temporal snapshots where possible.
8. Conduct sensitivity analysis for identifier matching, missing scores and different top-k thresholds.

### 8. Data and resources

- [OSV API](https://google.github.io/osv.dev/api/); [OSV records / data](https://osv.dev/).
- [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- [OpenSSF Scorecard](https://openssf.org/projects/scorecard/) and [check definitions](https://github.com/ossf/scorecard/blob/main/docs/checks.md).
- [2025 package-version vulnerability dataset](https://doi.org/10.5281/zenodo.15432733) and paper [DOI](https://doi.org/10.1016/j.dib.2025.111903); use its terms and size/access conditions.
- [2025 SCA adoption study](https://doi.org/10.1109/MSR66628.2025.00027).
- Hardware: a laptop/desktop, Python, a relational store or local analytical engine. No GPU required. API rate/terms and snapshots must be documented.

### 9. Baselines and evaluation

- **Baselines:** CVSS/severity ordering; KEV-first ordering where a match exists; combined rule-based rank; optional EPSS where coverage and terms allow, but do not add signals until the simple baselines work.
- **Metrics:** Precision@K, Recall@K, nDCG@K, average precision, number of warnings reviewed before a known-exploited item appears; runtime/data-join failure rates.
- **Statistics:** bootstrap confidence intervals over projects or vulnerabilities; ecosystem-specific reporting.
- **Validity warning:** CISA KEV is a conservative known-exploitation list, not a comprehensive negative/positive label for exploitability. A vulnerability not in KEV is not proven harmless.

### 10. Expected contribution

A replicable vulnerability-prioritization evaluation and an empirical answer about whether selected public signals change what a maintainer sees first. A transparent finding that signals do not help is still useful.

### 11–12. Risks and fallback

- **Critical risk:** Few package advisories map to KEV entries. Check before committing to the proposal.
- **Critical risk:** Dependency graph extraction and affected-version logic are wrong. Validate a manual sample of at least 50 package/advisory matches.
- **Scope risk:** Too many ecosystems. Start with one, maximum two.
- **Fallback:** Study vulnerable dependency remediation delays in public projects or compare advisory matching quality and missingness across ecosystems. Keep KEV as a limited external validation subset.

### 13. Two-semester timeline

**Semester 1:** Weeks 1–2 data intersection and feasibility gate; weeks 3–5 related-work table and cohort definition; weeks 6–8 data parser and manual validation; weeks 9–11 baseline severity and KEV ranking; weeks 12–14 preliminary results and proposal/pre-defence.

**Semester 2:** Weeks 1–3 finalize data snapshot and joins; weeks 4–6 evaluate ranking variants; weeks 7–8 sensitivity and error analysis; weeks 9–10 reproduce on second ecosystem if approved; weeks 11–13 thesis/reproducibility package; weeks 14–15 defence preparation.

### 14–15. Suitability and literature

Strong fit for students interested in cybersecurity, backend engineering and empirical software engineering. Skills: vulnerability data, dependency graphs, API/data engineering, secure software lifecycle, ranking evaluation and reproducible research. It has career and graduate-study relevance without requiring a novel AI model.

Literature: [package vulnerability dataset, 2025](https://doi.org/10.1016/j.dib.2025.111903); [SCA adoption study, MSR 2025](https://doi.org/10.1109/MSR66628.2025.00027); [OSV API](https://google.github.io/osv.dev/api/); [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog); [OpenSSF Scorecard](https://openssf.org/projects/scorecard/).

---

## Topic 3 — Repeatability of Software-Energy and Carbon Measurements

### 1. Proposed title

**Do Software Energy Rankings Reproduce? A Controlled Study of Measurement Variability and Energy per Operation on Consumer Hardware**

### 2. Domain

Green software engineering, performance engineering, computer systems and sustainable computing.

### 3. Real-world problem

Teams can make choices based on claims that one algorithm, runtime, or architecture is greener. If measurement differences are smaller than run-to-run noise—or if methods estimate energy differently—the claimed improvement may not be reliable.

### 4–5. Background and provisional gap

The 2024 Green Software Measurement Model paper identifies measurement uncertainty/ambiguity and low standardization/generalization as problems in software energy evaluation ([GSMM](https://doi.org/10.1016/j.future.2024.01.033)). The Green Software Foundation's Software Carbon Intensity standard defines emissions per functional unit and requires the software boundary and calculation method to be disclosed ([SCI](https://greensoftware.foundation/standards/sci/)). CodeCarbon is a practical tool but notes that its estimates do not include all lifecycle emissions and depend on measurement assumptions ([FAQ](https://docs.codecarbon.io/latest/explanation/faq/)).

**Gap hypothesis — moderate:** A tightly controlled, openly reproducible study of method agreement, background load, workload length and rank stability on a consumer machine could provide useful evidence. The exact comparison must be validated against existing measurement studies.

### 6. Research questions

- RQ1: How much variation exists across repeated measurements of fixed software workloads under idle and controlled background-load conditions?
- RQ2: Do alternative implementations retain the same energy-per-operation ranking across workload sizes and measurement windows?
- RQ3: How closely do available software estimates or CPU energy counters agree, and under what conditions do rankings diverge?
- RQ4: Does normalizing by completed useful work change the interpretation compared with reporting total runtime or total energy?

### 7. Methodology

1. Confirm energy-counter or power-meter availability before locking the topic. Record hardware, OS, power plan and firmware/tool access.
2. Choose 3–5 fixed, deterministic workloads (for example, compression, JSON parsing, database query workload, or image transformations) with correctness checks.
3. Implement 2–3 equivalent alternatives only where work and outputs can be made identical.
4. Predefine energy boundary and functional unit (e.g., joules per 1,000 valid records processed). Warm up consistently, isolate other work, randomize run order, and repeat sufficiently.
5. Compare idle baseline, controlled background load, short and long runs, and at least two measurement approaches if feasible.
6. Store raw measurements, environment details, commit hash, package versions, and workload inputs.
7. Report median/distribution, confidence intervals, run variance, effect size, energy per successful work unit, runtime and memory. Avoid interpreting an emissions estimate as direct atmospheric measurement.

### 8. Resources

- [GSMM paper](https://doi.org/10.1016/j.future.2024.01.033).
- [Software Carbon Intensity specification](https://greensoftware.foundation/standards/sci/).
- [CodeCarbon documentation and FAQ](https://docs.codecarbon.io/latest/explanation/faq/).
- Optional [Carbon Aware SDK](https://carbon-aware-sdk.greensoftware.foundation/docs/overview) if carbon-intensity scheduling is included; do not let a service API become a critical dependency.
- Hardware: one documented computer with supported CPU energy counters or a power meter is highly preferred. If only estimates are available, narrow the claim to estimator agreement/resource proxies.

### 9. Baselines and evaluation

- **Baselines:** idle-corrected energy per operation; total energy; runtime-only ranking; two measurement sources if hardware allows.
- **Metrics:** joules/useful operation, runtime, peak/mean memory, variance coefficient, confidence interval, rank stability, measurement overhead.
- **Statistics:** repeated trials, randomized run order, paired comparisons and confidence intervals. Report background activity and outliers with a predeclared rule.

### 10. Expected contribution

An open measurement protocol and evidence on whether reported energy savings are stable under realistic repeated-run conditions. The contribution is methodological and empirical, not a claim that a single tool produces absolute truth.

### 11–12. Risks and fallback

- **Critical risk:** No usable energy counters or meter. Verify during week 1.
- **Risk:** Hardware variation dominates the result. Use one fixed machine and state that external validity is limited.
- **Risk:** Different implementations do different work. Use output correctness checks and a common functional unit.
- **Fallback:** Evaluate estimator agreement and resource/time variability without claiming measured physical energy reduction; or pivot to a performance/energy measurement protocol using a supervisor's lab PC.

### 13. Timeline

**Semester 1:** Week 1 hardware gate; weeks 2–4 literature and protocol; weeks 5–7 workload correctness and pilot measurements; weeks 8–10 repeatability tests; weeks 11–12 preliminary statistics; weeks 13–14 proposal/pre-defence.

**Semester 2:** Weeks 1–3 full measurements; weeks 4–6 workload-size/background-load sensitivity; weeks 7–8 replication runs; weeks 9–10 analysis and reporting; weeks 11–13 thesis; weeks 14–15 defence.

### 14–15. Suitability and literature

A good non-ML-heavy systems topic with relevance to cloud/software performance and sustainability. It develops benchmarking, experimental control, statistical interpretation, performance instrumentation and reproducibility. Its novelty is narrower than its social relevance; a supervisor's measurement expertise would help.

Literature: [GSMM (2024)](https://doi.org/10.1016/j.future.2024.01.033); [SCI standard](https://greensoftware.foundation/standards/sci/); [CodeCarbon measurement FAQ](https://docs.codecarbon.io/latest/explanation/faq/).

---

## Topic 4 — Benchmarking API Authorization Failure Detection

### 1. Proposed title

**Beyond Endpoint Fuzzing: Measuring Automated Test Coverage for Object-, Property-, and Function-Level API Authorization Failures**

### 2. Domain

Application security, API testing, secure software development.

### 3. Problem

An API can be syntactically correct and still reveal another user's data or allow a user to perform an administrative action. These failures often require context across accounts, roles, object ownership, and allowed fields.

### 4–5. Background and gap

OWASP's API Security Top 10 includes broken object-level authorization, broken object property-level authorization and broken function-level authorization ([official list](https://api-security.owasp.org/editions/2023/en/0x11-t10/)). OWASP crAPI is intentionally vulnerable and can be deployed locally for education/testing ([project](https://owasp.org/projects/crapi)).

**Gap hypothesis — moderate:** The measurable issue is the detection/false-positive profile across test strategies when permissions depend on user/object/property context. It is not proven that the proposed tool set has not been compared already.

### 6. RQs

- What is the recall of selected API-testing approaches for known authorization flaw variants?
- Which flaw types are missed most often and why?
- How do detection rate, false positives, requests sent and analyst effort trade off?

### 7. Methodology

Build a local sandbox with crAPI and, only if time permits, a small second target. Define expected access-control invariants for several accounts/roles. Test a baseline black-box scanner, a schema-aware generator, and a small hand-written role/object test suite. Create a controlled mutation matrix by deliberately removing or weakening authorization checks in an owned test service. Keep “ground truth” in a separate manifest, and do not allow the tool author to tune on the final held-out variants. Report per-flaw and overall results.

### 8. Resources

- [OWASP crAPI](https://owasp.org/projects/crapi) (local intentionally vulnerable application; follow its license and setup docs).
- [OWASP API Security Top 10 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/).
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) for API schemas.
- Candidate tools: OWASP ZAP and Schemathesis; verify the current feature set before locking them in. No paid scanner should be necessary for the minimum viable thesis.
- Hardware: a normal laptop/desktop capable of running Docker locally.

### 9. Evaluation

Ground-truth recall/precision by flaw type, false-positive count, request/time cost, and repeatability. Include negative cases and role/object matrix coverage. Do not equate a tool finding with a confirmed exploitable vulnerability without manually validating it.

### 10–12. Contribution, risk and fallback

Contribution: a small, transparent, reusable benchmark and detailed failure taxonomy. Risks: single-app bias; test corpus encodes the author's assumptions; a scanner may require manual configuration. Fallback: narrow to BOLA plus function-level authorization and compare automated tests against explicit hand-authored tests on one local app.

### 13–15. Timeline and fit

**Semester 1:** weeks 1–3 related work/tools; 4–6 local lab and security invariants; 7–9 pilot suite and ground-truth review; 10–12 baseline runs; 13–14 pre-defence. **Semester 2:** weeks 1–4 held-out test variants; 5–7 repeated runs and manual validation; 8–10 error analysis; 11–13 thesis and code release; 14–15 defence.

Good fit for security-oriented students and strong defensive/backend skills. Key sources: [OWASP API Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/), [crAPI](https://owasp.org/projects/crapi).

---

## Topic 5 — Event-Held-Out Flood Segmentation with Sentinel-1

### 1. Proposed title

**How Well Does Flood Segmentation Transfer to Unseen Events? An Event-Held-Out Evaluation of Sentinel-1 Flood Mapping**

### 2. Domain

Geospatial computing, remote sensing, disaster resilience and computer vision evaluation.

### 3. Problem

A flood map model may perform well on image chips similar to its training set but fail when a new flood event has different geography, weather, land cover, urban density or water conditions. That difference matters if a map is intended to help emergency planning.

### 4–5. Background and gap

Sen1Floods11 includes 4,831 Sentinel-1 chips across 11 flood events and the original paper compares several training-label/model setups with thresholded radar backscatter ([paper](https://ieeexplore.ieee.org/document/9150760)). The dataset repository documents access to a roughly 14 GB archive ([README](https://github.com/cloudtostreet/Sen1Floods11/blob/master/README.md)); Sentinel data are openly accessible through [Copernicus](https://dataspace.copernicus.eu/about).

**Gap hypothesis — moderate and not yet unique:** Event-held-out performance and uncertainty deserve a rigorous evaluation, but remote-sensing literature may already have similar protocols. A targeted citation-chain search is essential.

### 6. RQs

- How much does performance change between random-chip and event-held-out splits?
- Which types of pixels/regions account for the largest error changes?
- How sensitive are results to thresholds or the number of training events?
- Does a simple radar threshold remain competitive for selected flood conditions?

### 7. Methodology

Download only selected data first. Audit the original splits and event IDs. Reproduce the published baseline as closely as possible, then construct an event-held-out protocol where the test event does not contribute training chips. Compare a simple backscatter threshold to one segmentation baseline. Use IoU, F1, precision/recall, false-negative area, and event-wise variability. If adding uncertainty, evaluate whether low-confidence predictions are enriched for errors. Keep event timing and acquisition metadata in the report.

### 8. Resources

- [Sen1Floods11 paper](https://ieeexplore.ieee.org/document/9150760) and [dataset](https://github.com/cloudtostreet/Sen1Floods11).
- [Copernicus Data Space](https://dataspace.copernicus.eu/about).
- Python, rasterio/GDAL, NumPy, scikit-learn, a geospatial visualization tool, PyTorch if using a segmentation model.
- Compute: CPU preprocessing possible; model retraining is better with an available GPU but can be reduced to selected events/subsets. Data download and storage must be checked immediately.

### 9. Evaluation

Compare random-chip vs held-out-event splits; use event-level and global results; IoU/F1/precision/recall and false-negative analysis; repeat seeds where training is stochastic. Avoid treating weak labels as perfect ground truth.

### 10–12. Contribution and risks

Contribution: quantified evidence about split choice and generalization, plus a reproducible protocol. Risks: preprocessing complexity, dataset size, event/label bias, limited external ground truth. Fallback: select fewer events and focus on cross-event testing, or compare thresholding and one published segmentation baseline without retraining many architectures.

### 13–15. Timeline and fit

**Semester 1:** weeks 1–2 download/pilot; weeks 3–5 geospatial and flood literature; 6–8 reproduce a baseline; 9–11 event-split evaluation; 12–14 proposal/pre-defence. **Semester 2:** weeks 1–3 complete controlled experiments; 4–6 error/uncertainty analysis; 7–9 sensitivity; 10–13 thesis; 14–15 defence. This is socially important but less low-risk than IR or package analysis.

---

## Topic 6 — Correctness and Latency Trade-offs in Streaming Data Pipelines

### 1. Proposed title

**Measuring the Correctness–Latency–Resource Trade-off of Streaming Pipelines Under Duplicate, Late, and Out-of-Order Events**

### 2. Domain

Data engineering, distributed systems, reliable data processing.

### 3. Problem

Real event feeds may repeat messages, arrive late or out of order, or change schema. A pipeline that is fast but silently drops or double-counts records can produce misleading analytics.

### 4–5. Background/gap status

These are well-known stream-processing concerns, but the targeted sample did not yet establish a thesis-specific gap in a particular engine/configuration. Treat the gap as **unverified** until a focused 2022–2026 search of exactly-once semantics, event-time windows, watermarks, schema evolution, and data-quality validation is complete.

### 6. RQs

- Under increasing duplicate and late-arrival rates, how do two declared ingestion/validation policies affect final aggregate correctness?
- What is the cost of stronger validation in p95 latency, throughput, CPU and memory?
- How do recovery/retry settings affect lost or duplicated outputs after injected failure?

### 7. Methodology

Use a single local engine first, with synthetic event streams whose correct aggregate is known. Vary only one or two factors at a time: duplicate rate, lateness window, or schema change. Add fault injection and measure final output correctness, p95 latency, throughput and resource usage. Add a second engine only if time allows. Publish input seed/generator, configs and reference results.

### 8. Resources

Apache Kafka or Apache Flink (select one initially), Docker, Python/Java, generated event data, local metrics/logging. No cloud account required. Use synthetic data to avoid restrictions and keep ground truth exact.

### 9. Evaluation

Percentage of missing/duplicated outputs against a reference result; output divergence; p50/p95 latency; throughput; resource footprint; recovery time after crash; sensitivity across fault rates.

### 10–12. Contribution, risk, fallback

Contribution: an empirical map of when each policy remains correct and what it costs. Risk: turns into a system implementation without a novel comparison; too many axes. Fallback: one engine, one aggregate, two fault types and three policies.

### 13–15. Timeline and fit

**Semester 1:** related-work/feature gate weeks 1–3, local baseline weeks 4–6, fault generator weeks 7–9, pilot experiments weeks 10–12, pre-defence weeks 13–14. **Semester 2:** main experiment weeks 1–5, sensitivity weeks 6–8, analysis/write-up weeks 9–13, defence weeks 14–15. It is an attractive systems topic, but novelty and supervisor fit must be checked.

---

## Topic 7 — Missingness and Coverage Bias in Open Air-Quality Data

### 1. Proposed title

**When Missing Air-Quality Measurements Change the Answer: A Coverage and Robustness Audit of OpenAQ Time Series**

### 2. Domain

Environmental data engineering, public-interest computing and time-series evaluation.

### 3. Problem

Open air-quality data is not a perfectly complete view of the atmosphere. Sensors report at different rates, and gaps may occur during the periods or in places where monitoring is most needed. Simple analysis can confuse lack of measurement with a change in pollution.

### 4–5. Background/gap

OpenAQ's API documentation says the platform provides public pollutant measurements but does not represent all monitoring data globally ([overview](https://docs.openaq.org/about/about)). It provides measurements/aggregations and source-specific license metadata ([measurements](https://docs.openaq.org/resources/measurements), [licenses](https://docs.openaq.org/resources/licenses)). This supports the data-quality premise; it does not prove a particular missingness effect is novel. Search current literature on OpenAQ quality, representativeness, and missingness-aware air-quality modeling.

### 6. RQs

- How do missingness rate, outage duration and sensor coverage vary across a preselected group of locations?
- How do complete-case, simple imputation and missingness-aware baselines affect a defined trend/forecast task?
- How sensitive are conclusions when a location/time interval is excluded?

### 7. Methodology

First inspect coverage for a preselected 3–5 stations across two or three cities. Validate API access, units, timestamps and licenses. If stable data exist, choose one pollutant and one task. Quantify missingness and gap lengths, then run simple baselines with time-respecting splits. Use controlled simulated missingness in addition to natural gaps to isolate the effect. Do not overcomplicate by training many model families.

### 8. Resources

[OpenAQ API v3](https://docs.openaq.org/about/about); data measurements and hourly aggregates ([docs](https://docs.openaq.org/resources/measurements)); license endpoint documentation ([docs](https://docs.openaq.org/resources/licenses)). Python/pandas and basic statistical/time-series libraries. Data are public, but individual sources can have different usage conditions.

### 9. Evaluation

Coverage/completeness ratio, missing-gap distribution, forecast MAE/RMSE only for an explicitly declared horizon, bias/uncertainty across masking patterns, and sensitivity of trend estimates. Keep time-based train/test boundaries to avoid leakage.

### 10–12. Contribution and fallback

Contribution: a coverage/quality report and quantitative demonstration of how gaps affect a practical downstream analysis. Risk: no stable station coverage or a too-small number of comparable sensors. Fallback: use a global rather than Bangladesh-only scope, or focus the thesis on missingness mechanisms in public environmental datasets.

### 13–15. Timeline and fit

Semester 1: API/data access check weeks 1–2; literature and data card weeks 3–5; missingness audit weeks 6–9; pilot analysis weeks 10–12; pre-defence weeks 13–14. Semester 2: finalize sites/tasks weeks 1–3; main analysis weeks 4–7; sensitivity weeks 8–9; writing weeks 10–13; defence weeks 14–15. Suitable for data engineering/environmental computing; less risky than a new forecast model, but availability is the major gate.

---

## Topic 8 — Cross-Domain Crop-Disease Reliability with Abstention

### 1. Proposed title

**Beyond Accuracy: Calibration and Selective Prediction for Crop-Disease Recognition Across Controlled and Field Images**

### 2. Domain

Trustworthy computer vision and agricultural computing.

### 3. Problem

An agricultural image model should not confidently diagnose an unfamiliar field image simply because it achieved high performance on clean laboratory images.

### 4–5. Background/gap

Recent work already investigates this problem: a 2024 cross-domain study assesses plant-disease identification moving from same-domain/controlled imagery to field data ([paper](https://doi.org/10.3389/fpls.2024.1434222)); PlantDoc is a more field-like dataset ([repository](https://github.com/ai-agriculture-circuits-and-systems/plant_doc_detection)); a 2025 benchmark compares a broader set of open disease datasets and transfer-learning models ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12125250/)).

**Gap status:** The domain-shift limitation is strongly evidenced, but broad novelty is weak. Only proceed if a current search finds a specific under-addressed calibration/abstention protocol or a relevant dataset/event setting.

### 6. RQs

- How does calibration change between controlled and field datasets when label classes can be aligned?
- Can a selective predictor reduce confident errors by abstaining on uncertain images, and at what coverage cost?
- Are conclusions stable across crops/classes or driven by a few overrepresented categories?

### 7–9. Methodology and evaluation

Align only compatible classes; record incompatible mappings. Train/evaluate a modest baseline on one source dataset and test on a distinct field dataset without leakage. Compare ordinary top-1 predictions to temperature scaling or a simple confidence-based abstention rule. Evaluate macro-F1, per-class recall, expected calibration error with caveats, risk–coverage curves, and cross-dataset performance drop. Do not claim clinical/agronomic efficacy or deployment validity from images alone.

### 8. Resources

[PlantDoc original paper](https://doi.org/10.1145/3371158.3371196); [PlantDoc standardized repository/license](https://github.com/ai-agriculture-circuits-and-systems/plant_doc_detection); [2024 cross-domain study](https://doi.org/10.3389/fpls.2024.1434222); [2025 multi-dataset benchmark](https://pmc.ncbi.nlm.nih.gov/articles/PMC12125250/). Verify the terms of every dataset and weights/checkpoint. Modest GPU recommended; small model or frozen feature extractor can reduce cost.

### 10–12. Risks, contribution, fallback

The contribution could be a carefully controlled reliability evaluation rather than a novel classifier. Risks: recent benchmarks already cover calibration; class mapping is imperfect; data artifacts and duplicates leak across splits; a new architecture absorbs time. Fallback: a two-dataset reproducibility comparison with a limited calibration analysis.

### 13–15. Timeline and fit

Semester 1: novelty search/data audit, class mapping and source baseline, preliminary cross-domain test, proposal. Semester 2: final calibration/abstention experiments, sensitivity/error analysis, thesis and defence. It remains a reserve option only because the area is crowded.

---

## 3. Final choice guidance

Choose **Bengali IR robustness** if you want the safest combination of reproducible evaluation, modest compute and a clear deliverable. Choose **dependency-vulnerability prioritization** if cybersecurity/software supply chain is the stronger interest and the early data intersection is large enough. Choose **software-energy measurement** only after confirming measurement instrumentation. Choose **API authorization testing** if you can get a security-oriented supervisor and want a test-lab thesis. Choose **flood mapping** if geospatial computing is compelling enough to accept the additional data-preprocessing risk.

### Topic-selection rule

Do not lock the thesis title until all four are true:

1. A 1–2 page related-work table shows how the proposed experiment differs from the newest close papers.
2. A small data pilot runs from raw input to at least one baseline result.
3. The main metric and split policy are defined before final evaluation.
4. A fallback version can still answer a meaningful RQ if the most ambitious component fails.
