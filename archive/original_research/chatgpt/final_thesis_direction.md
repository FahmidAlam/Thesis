# Final Thesis Direction: Recommendation and Two-Semester Plan

**Prepared:** 10 October 2026  
**Working recommendation:** Bangla ASR generalization and error analysis  
**Status:** Provisional until a final prior-art and data-access check is complete.

## 1. The final three directions

### Option A — Recommended: Bangla ASR generalization and error analysis

**Working title:** *Do Bangla ASR Models Generalize Across Corpora? A Reproducible Robustness and Error Analysis*

**Why it leads:** the question can be tested with publicly available speech data and open multilingual models; the metrics are interpretable; the project can start with a small inference-only pilot; it is relevant internationally to multilingual speech technology while having a grounded local-language dimension. It does not require building a new neural architecture, recruiting research participants, purchasing specialized hardware, or making medical claims.

**Evidence-backed starting point:**

- [FLEURS (Conneau et al., 2022)](https://arxiv.org/abs/2205.12446) describes a 102-language parallel speech benchmark with approximately 12 hours of speech per language.
- [Bengali Common Voice ASR dataset paper (2022 preprint)](https://arxiv.org/abs/2206.14053) documents a public Bengali sentence-level dataset and baselines; peer-reviewed status is not verified by this scoping search.
- [Lau et al. (ACL 2025)](https://aclanthology.org/2025.acl-long.370/) report data-quality issues in some widely used multilingual speech corpora, with macro-level problems more common in under-resourced languages. Their specific case study is Taiwanese Southern Min, so it must not be misquoted as a Bangla result.
- Open data/model resources include [Common Voice](https://commonvoice.mozilla.org/en/datasets), [OpenSLR SLR53](https://www.openslr.org/53/) and [Whisper base](https://huggingface.co/openai/whisper-base).

**Validated part of the gap:** multilingual speech-data quality and out-of-domain evaluation are real, documented concerns, and suitable resources exist.  
**Unvalidated part:** whether a recent paper already provides an essentially identical Bangla cross-corpus robustness study using the same model families and test conditions. Do not claim novelty until that check is complete.

**Research questions:**

1. How do WER and CER for selected open ASR models differ between two Bangla corpora under the same inference and transcript-normalization protocol?
2. Does controlled synthetic noise alter error rates and model rankings on a predeclared subset?
3. Which transcription errors explain the largest corpus- or condition-level differences?
4. Are conclusions robust to an alternative defensible transcript-normalization policy?

**Method:** select two data sources after a pilot and licence check; create speaker-disjoint splits when metadata supports this; use 2–3 pinned open models; lock audio processing/decoding; evaluate WER/CER; perform stratified manual error analysis; report bootstrap confidence intervals and resource use. If no speaker or dialect metadata is available, do not claim speaker/dialect subgroup effects.

**Resources:** Common Voice Bengali, FLEURS Bengali, or OpenSLR SLR53; Whisper tiny/base to start; Python evaluation scripts, `jiwer` or a documented equivalent, version-pinned environment, and an analysis notebook. OpenSLR SLR53 lists about 196K utterances and CC BY-SA 4.0; each archive is large, so avoid unnecessary bulk download.

**Baselines:** each model on each corpus under a common normalization protocol; clean audio versus controlled noise; raw versus normalized text only if both are defensible and specified in advance.

**Metrics:** WER, CER, per-utterance bootstrap confidence intervals, error counts/types, runtime per audio minute, and peak memory where available.

**Expected contribution:** an auditable, reproducible measurement of corpus/condition sensitivity for Bangla ASR and an error analysis that identifies failure cases. The result remains useful if model rankings do not change or a robustness hypothesis is not supported.

**Main limitations:** available corpora may be imperfect or not representative of all Bangla speakers; corpus identity confounds acoustic, recording, transcript and speaker differences; synthetic noise is not real-world noise; model checkpoints can change; evaluation data may overlap with model pretraining in unknown ways.

**Fallback:** use the smallest model and a few hundred utterances per corpus; drop fine-tuning; reduce to a clean cross-corpus comparison with a carefully checked transcript subset; or change direction if a near-identical recent paper is discovered.

### Option B — Computational biology: result stability, not new biological claims

**Working title:** *Stability of RNA-seq Differential-Expression Results Under Technical Replicates and Version-Pinned Workflows*

**Problem:** gene-expression analysis can vary due to technical variation, software choices, preprocessing and stochasticity. Baykal et al. (2024) explicitly discuss genomic reproducibility across technical replicates; workflow reuse and reproducibility are also reviewed by Lemoine et al. (2023).

**Closest prior art:** [GSE85806](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85806) is a public technical-replication dataset explicitly designed to study sample splitting and technical replication. This exact prior study makes a naive repetition unsuitable. The final topic should be locked only after identifying a narrow, distinct analysis question with a computational-biology supervisor.

**Research questions:** (1) how stable are gene effect-size rankings across a documented replicate structure? (2) how much do one or two predeclared modern workflow/version choices change the result? (3) can a containerized workflow reproduce outputs within specified tolerances?

**Method:** select one public dataset with a defensible experimental design; reproduce a published reference analysis where possible; vary only predeclared software/workflow decisions; compare fold-change correlation, rank correlation, significant-list overlap, FDR behavior and runtime; publish a container/environment file, scripts, checksums and exact versions.

**Resources:** [GSE85806](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85806), [recount3](https://bioconductor.org/packages/release/bioc/html/recount3.html), R/Bioconductor, DESeq2/edgeR/limma only as supervisor-approved alternatives, and containerized environment tooling. Confirm that the chosen data genuinely have the replicate structure the RQs require.

**Potential contribution:** an open, reproducible workflow and quantitative evidence about the stability of a chosen computational result. Stable results do not prove biological truth, and no clinical inference should be made without independent validation.

**Risks/fallback:** the direct prior art may fully cover the proposed question; domain interpretation may require knowledge beyond undergraduate CSE; data processing could consume more time than expected. Fall back to workflow runnability/reproducibility of a specific analysis pipeline, but only if the prior-art review identifies a distinct question and a domain expert agrees.

### Option C — HCI: screen-reader accessibility for Bangla web tasks

**Working title:** *Beyond Automated Checks: Accessibility Barriers in Bangla Web Tasks for Screen-Reader Users*

**Problem:** standards-based conformance and task completion are related but not identical. [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/) provides a formal baseline, but actual tasks can fail through labels, focus order, live-region announcements, language markup, keyboard behavior or mixed Bangla/English content.

**Gap status:** unverified to moderate. This search did not find sufficient direct evidence to say the specific Bangla context has or has not already been studied. A focused HCI/SIGACCESS/ASSETS/CHI/India HCI/local repository search is essential before proposal approval.

**Research questions:** (1) which barriers recur in a defined sample of Bangla education/public-service tasks? (2) which user/task failures are not flagged by automated tools? (3) which interface components are most associated with task failure? (4) does a standards-informed remediation improve task completion in a follow-up test?

**Method:** fix a small category of websites and task set; run automated accessibility checks and manual keyboard/screen-reader tests with locked browser/OS/assistive-technology versions; recruit blind/low-vision Bangla users only after ethics and accessibility arrangements are approved; record task success, completion time, error count and coded barriers. An expert audit without end users is a weaker fallback and must be labelled accordingly.

**Resources:** WCAG 2.2, browser accessibility tree/devtools, automated tools such as axe/WAVE as supporting instruments, screen reader software, test accounts/synthetic data, and an HCI/accessibility supervisor. Do not collect real credentials or personal account data.

**Potential contribution:** empirical evidence comparing automated accessibility findings with observed task blockers, plus reproducible remediation examples. This could provide a strong HCI profile if the method and participant access are sound.

**Main risks/fallback:** no user recruitment, delayed ethics approval, or a prior study that already addresses the exact sample/tasks. Confirm a real participant-access path before choosing it. If that fails, run a manual expert audit but lower the strength of the claims or select another topic.

## 2. Explicit comparison and overall recommendation

| Decision question | Option A: Bangla ASR | Option B: RNA-seq | Option C: Bangla accessibility |
|---|---|---|---|
| Can the core test start early? | Yes; inference-only pilot on a small sample. | Yes after identifying suitable replicate data and workflow. | Only after selecting sites, test protocol and assistive technology; user study requires ethics/access. |
| Is the outcome measurable? | Strong: WER/CER, uncertainty, error types. | Strong but domain-specific: rank/effect stability and overlap. | Strong if user/task study is approved; weaker with expert audit only. |
| Does it require new data collection? | Not for the basic version. | No wet-lab data collection if public datasets suffice. | Recommended for meaningful user-centered claims; expert-only fallback possible. |
| Specialized resources | Modest compute and speech evaluation skill. | Computational biology supervisor and R/statistical workflow skills. | HCI/accessibility supervisor, screen-reader setup, participant access and ethics. |
| Closest novelty risk | Recent Bangla-specific evaluation paper could overlap. | Technical-replicate studies already exist. | Exact local gap currently unverified. |
| Overall call | **Recommend if literature gate passes.** | Select with domain mentor and clear differentiation. | Select only if recruitment/ethics and close prior-art checks pass. |

### Direct answers to the main decision questions

**1. Which topic would I choose for this timeline?**  
Option A, Bangla ASR generalization and error analysis. It balances international relevance, local-language relevance, public data, reproducible measures, and a small pilot that can reveal feasibility before the proposal is locked.

**2. What is the strongest evidence that the gap is real?**  
The strongest evidence is the combination of (a) the existence of multilingual public speech benchmarks such as FLEURS, (b) an established Bengali Common Voice dataset and benchmark paper, and (c) the peer-reviewed ACL 2025 finding that public multilingual speech datasets can have data-quality issues, particularly in less institutionalized/under-resourced settings. This evidence supports the motivation; it does **not** yet prove the exact Bangla cross-corpus gap is novel.

**3. What distinguishes the proposed topic from existing studies?**  
Only a carefully controlled design would distinguish it: a current, specific set of models; at least two independent Bangla corpora; pinned decoding and normalization; speaker-aware splits where possible; controlled stress conditions; error taxonomy; uncertainty estimates; leakage checks; and public scripts/configuration. If recent work already combines these factors, the title must change.

**4. What is the minimum viable academically credible thesis?**  
Two corpora or one corpus with a genuinely justified independent test subset; two open model checkpoints; several hundred held-out utterances per condition; fixed preprocessing/normalization; WER and CER with bootstrap uncertainty; a documented error analysis; a complete reproducible pipeline; limitations grounded in the data. No model fine-tuning is required for the minimum version.

**5. What would make me reject or change the topic after the initial review?**  
Reject or reshape it if (a) a recent study already answers the same Bangla question with comparable models/data/protocol; (b) one of the corpora lacks acceptable access/licence or sufficiently trustworthy references; (c) the pilot takes too long to run at the needed scale; (d) the corpora cannot be compared responsibly; or (e) the proposal cannot explain why the evaluation adds evidence beyond a model leaderboard.

**6. What skills and supervisor support would be required?**  
Python, data handling, audio formats/resampling, use of Hugging Face/Transformers or a stable inference library, metric calculation, basic statistics/bootstrapping, error analysis and reproducible environments. A supervisor with NLP/speech or empirical ML evaluation experience is ideal. A language/domain reviewer can help validate Bangla transcript normalization and error categories.

## 3. Two-semester milestone plan for Option A

Planning uses two 15-week semesters as a provisional schedule. Adjust the dates to the university calendar and pre-defence rules.

### Semester 1 — literature, proposal, pilot, pre-defence

| Weeks | Work | Deliverable / decision gate |
|---|---|---|
| 1–2 | Search 2022–2026 Bangla ASR, Whisper, Common Voice/FLEURS, cross-corpus evaluation, robustness and dataset-quality papers. Inspect closest full papers. | Literature matrix with at least 20 relevant entries and an exact prior-art comparison for the closest five. |
| 3 | Verify corpus releases, licences, transcript conventions, speaker metadata, and download size. Identify model checkpoints and hardware. | Data/model access sheet with official links, hashes/revisions where possible, and constraints. |
| 4 | Define research question and hypotheses, corpus/model selection, sample size, normalization policy, noise conditions, metrics, split rules and exclusions. | One-page frozen experimental protocol, reviewed by supervisor. |
| 5 | Build an inference/evaluation pipeline and test 50–100 utterances on the available machine. Measure runtime/memory and inspect references. | Pilot report with realistic runtime estimate and error examples. **Stop/go gate:** if the scope cannot run, shrink now. |
| 6–7 | Audit a sample of transcripts; validate decoding/normalization; establish repeatable run commands and result schema. | Version-pinned environment, test cases, data manifest and first baseline output. |
| 8–9 | Run the clean baseline on the first corpus/model set; check logs, missing audio and exclusions. | Baseline table; no tuning on test outputs. |
| 10–11 | Run second corpus and compare clean-data outcomes. Draft the main method/result figures. | Preliminary cross-corpus comparison with uncertainty estimates. |
| 12 | Run small controlled-noise experiment if clean pipeline is reliable. | Noise pilot; retain only levels that have an interpretable justification. |
| 13 | Consolidate gap, aim/objectives, method, threats to validity and scope. | Thesis proposal draft and evidence-backed novelty statement. |
| 14 | Supervisor review; repair method risks and verify references, permissions and ethics requirements if any. | Revised proposal and pre-defence slides. |
| 15 | Pre-defence preparation and rehearsal; reproduce the main pilot from a clean environment. | Pre-defence-ready proposal, preliminary results, working pipeline and semester-2 execution plan. |

**Semester-1 success criterion:** by pre-defence, the student has a defensible question, a literature matrix, verified data/model access, a working pilot and preliminary measurements. A polished UI is not required.

### Semester 2 — full evaluation, analysis, writing, final defence

| Weeks | Work | Deliverable / decision gate |
|---|---|---|
| 1–2 | Freeze corpus subset/model versions and execute the full clean benchmark; record hashes, configuration and logs. | Complete clean-run manifest and raw predictions. |
| 3–4 | Execute stress conditions and normalization sensitivity tests within the predeclared plan. | Complete experiment matrix; deviations are logged, not hidden. |
| 5–6 | Calculate WER/CER, intervals, paired comparisons if justified, runtime and error distributions. | Main result tables/plots and statistical-analysis notes. |
| 7 | Human-check a stratified subset of errors, code error categories, resolve annotation disagreements with a documented rule. | Error taxonomy, examples and annotation protocol. |
| 8 | Replicate key results in a clean environment; audit split/data leakage risks and re-run questionable results. | Reproducibility checklist and corrected results. |
| 9 | Discuss outcomes, limitations, threats to validity, and whether hypotheses were supported. | Full results/discussion draft. |
| 10–11 | Write introduction, background, related work, methodology, results, discussion and conclusion. | Complete thesis draft to supervisor. |
| 12 | Supervisor revisions; add any essential baseline or check only if time remains. | Revised thesis and final artifact repository. |
| 13 | Validate citations, formatting, dataset licensing, figure readability and reproducibility. | Submission-ready draft and artifact README. |
| 14 | Build final defence slides focused on the problem, gap, method, strongest evidence, limitations and contribution. | Clear slide deck and backup results. |
| 15 | Practice oral questions, reproduce the key figure/table and prepare concise answers on novelty and validity. | Final defence-ready thesis, slides and reproducibility bundle. |

**Semester-2 success criterion:** results are completed early enough to allow writing and independent reproduction. Do not schedule new model training or a new dataset collection in the final two weeks.

## 4. Main reasons Option A could fail

1. **Novelty fails:** a recent Bangla paper already used the same corpora/models and robust conditions. The remedy is to narrow the scope only where the literature supports an unresolved question, or change the direction.
2. **Data quality undermines evaluation:** reference transcripts or normalization conventions are inconsistent. The remedy is a small manual audit, transparent rules and uncertainty around interpretation.
3. **Compute/runtime is too high:** large models make the experiment infeasible. Use tiny/base checkpoints and a smaller predeclared sample; inference-only work can be academically credible.
4. **Comparison is confounded:** corpus differences are attributed to accent, geography or user characteristics without supporting metadata. Report a corpus effect instead.
5. **Outcome overclaims:** a score improvement is described as a universal solution. State population, datasets, settings and limitations explicitly.

## 5. Minimum viable thesis versus stronger version

| Dimension | Minimum viable version | Stronger version, only if time/resources permit |
|---|---|---|
| Data | Two compatible Bangla corpora, modest fixed sample | Larger held-out sample plus one independent corpus or verified subset |
| Models | Two pinned open multilingual checkpoints | Three checkpoints, only if comparisons stay controlled |
| Experiments | Clean cross-corpus evaluation | Clean + predeclared noise levels + normalization sensitivity |
| Analysis | WER/CER, bootstrap intervals, error categories | Paired tests where valid, inter-rater annotation check, inference cost/resource profile |
| Reproducibility | Scripts, package versions, config and data manifest | One-command rerun, checksums, environment/container, artifact archive |
| Claim | Empirical robustness assessment for sampled Bangla benchmarks | Stronger explanation of which factors predict failures, still limited to the tested data |

## 6. Attractive but unsuitable alternatives to avoid

- **Generic Bangla chatbot/RAG:** too broad and crowded unless a specific retrieval/evaluation problem is defined. The app alone is not a research contribution.
- **New medical diagnosis model:** high risk of data leakage, weak labels and invalid clinical conclusions; select only with appropriate domain supervision and a clear evaluation gap.
- **Generic cross-dataset IDS benchmark:** recent studies directly address this; do not duplicate it with a classifier swap.
- **Generic LLM benchmark-contamination method:** Choi et al. already propose a contamination metric and test it in controlled settings; a new metric needs a clear validation design and may be hard without pretraining data.
- **Full TinyML energy comparison without hardware:** impossible to substantiate energy claims without a real measurement setup.
- **Large participant study across all disability groups:** recruitment, accessibility, ethics and analytic scope exceed a typical two-semester thesis unless there is an established lab/partner.

## 7. Supervisor discussion agenda

Take these five questions to a prospective supervisor:

1. Is the proposed cross-corpus Bangla ASR comparison already covered by a recent thesis or paper in your network?
2. Which two corpora and model checkpoints would you approve after checking licence and compute requirements?
3. What is the smallest experiment that would still count as a research contribution in this department?
4. Can you review the transcript-normalization policy and the limits of the statistical claims?
5. What would be the explicit stop/change criterion at the end of Week 5 if the pilot or literature check fails?

**Final decision rule:** choose Option A only if the literature gate and pilot pass. If the exact ASR question is already occupied, prefer Option B when a computational-biology mentor is available, or Option C when there is a genuine user-access/ethics path and a supervisor with HCI/accessibility expertise. A clear, narrow question with honest limitations is more defensible than a fashionable title with an unverified gap.
