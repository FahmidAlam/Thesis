# Undergraduate CSE Thesis Topic Shortlist

**Prepared:** 10 October 2026  
**Planning assumption:** two semesters of roughly 14–16 teaching weeks each; replace with the department's real calendar.  
**Scoring note:** The numerical scores are structured judgments from a focused search. They are not measured probabilities of acceptance or publication.

## 1. Shortlist at a glance

The first three are the strongest **non-redundant directions** to investigate deeply: Candidate 1 is the overall recommendation, while Candidates 2 and 3 are different-domain alternatives. The arithmetic matrix is one input; the final ordering also applies a novelty-risk gate. The generic cross-dataset IDS candidate has a high feasibility score but is not selected as a final-three direction because recent papers directly address that broad question. The Bangla data-quality audit is potentially useful but overlaps with Candidate 1 and is better treated as a component of the same research track, not a separate thesis.

| Rank | Candidate title | Main area | Evidence-backed gap | Main feasibility risk | Confidence |
|---:|---|---|---|---|---|
| 1 | **Do Bangla ASR Models Generalize Across Corpora? A Reproducible Robustness and Error Analysis** | Speech / AI evaluation | Multilingual dataset quality is a documented concern; open Bangla and multilingual data exist. Bangla-specific exact gap still needs a final prior-art search. | Compute/time, transcript normalization, avoiding speaker/text leakage. | Moderate |
| 2 | **Stability of RNA-seq Differential-Expression Results Under Technical Replicates and Version-Pinned Workflows** | Bioinformatics / reproducible systems | Genomic reproducibility across technical replicates is explicitly discussed in a 2024 review; public data exist. | Need to avoid duplicating existing technical-replicate studies and get bioinformatics guidance. | Moderate |
| 3 | **Beyond Automated Checks: Accessibility Barriers in Bangla Web Tasks for Screen-Reader Users** | HCI / accessibility | WCAG provides formal baseline; exact Bangla user-study gap unverified in this search. | Ethical approval and participant access; a user-free fallback weakens claims. | Unverified–moderate |
| 4 | **When Does Quantization Help? A Repeated-Measurement Study of TinyML Trade-offs on a Low-Cost Device** | IoT / edge computing | Benchmark measurement methodology remains active; generic comparison already established. | MCU and valid power measurement access. | Moderate |
| 5 | **Which Distribution Shifts Break IoT Intrusion Detectors? A Leakage-Safe Cross-Dataset Evaluation** | Cybersecurity / ML systems | Generalization weakness is real; latest work directly compares multiple datasets, so generic novelty is weak. | Very crowded prior art; inconsistent labels and testbed artifacts. | Weak–moderate for generic version |
| 6 | **Do Public Bangla Speech Benchmarks Contain Evaluation-Quality Problems? A Data-Centric Audit** | NLP / data quality | General multilingual speech dataset quality issues reported in ACL 2025; Bangla-specific audit gap unverified. | Overlaps the recommended ASR study; a standalone topic needs a distinct audit protocol and verified prior-art gap. | Moderate–weak |
| 7 | **Does Dependency-Version Drift Change LLM-Generated Code Correctness? A Reproducible Repository-Level Study** | Software engineering | Real-world benchmark limitations are discussed in a 2026 survey; exact proposed setting needs prior-art check. | Model/API drift, flaky tests, task selection and evaluation cost. | Moderate–weak |

## 2. Scoring framework

Weights follow the research prompt. Every criterion is scored from 0 to 10, where 10 is most favorable. The weighted total, out of 10, is:

\[
\text{Weighted score} = \frac{\sum_i (\text{criterion score}_i \times \text{weight}_i)}{100}
\]

Here, each weight is the percentage shown in the table. Feasibility is judged for completing *both* semesters, not only producing a proposal.

| Criterion | Weight |
|---|---:|
| Strength of evidence-backed gap | 20% |
| Novelty relative to existing research | 15% |
| Academic and future research relevance | 10% |
| Evaluation clarity and reproducibility | 10% |
| Dataset/resource accessibility | 10% |
| Technical feasibility | 10% |
| Two-semester completion feasibility | 15% |
| Potential credible academic contribution/publication | 5% |
| Relevance to future Master's/PhD research | 5% |

## 3. Transparent score matrix

| Criterion | Weight | 1. Bangla ASR | 2. RNA-seq stability | 3. Bangla accessibility | 4. TinyML | 5. IoT IDS | 6. Bangla data audit | 7. LLM code drift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Evidence-backed gap | 20% | 8 | 8 | 5.5 | 6.5 | 7.5 | 6 | 6.5 |
| Novelty | 15% | 7 | 6.5 | 7.5 | 5.5 | 4.5 | 5 | 5.5 |
| Academic relevance | 10% | 9 | 8 | 8.5 | 8 | 8 | 8 | 8.5 |
| Evaluation clarity | 10% | 9 | 8 | 7 | 8.5 | 8 | 8.5 | 7.5 |
| Data/resources | 10% | 8.5 | 8 | 7 | 6.5 | 9 | 8 | 7 |
| Technical feasibility | 10% | 8 | 6.5 | 7 | 6 | 8 | 7.5 | 6 |
| Two-semester feasibility | 15% | 8.5 | 7 | 6.5 | 6.5 | 7.5 | 7 | 6.5 |
| Publication potential | 5% | 7 | 6.5 | 6.5 | 6 | 5.5 | 6 | 6.5 |
| Master's/PhD relevance | 5% | 9 | 8 | 8.5 | 8 | 7.5 | 8.5 | 9 |
| **Weighted total / 10** | **100%** | **8.18** | **7.40** | **6.90** | **6.70** | **7.25** | **6.93** | **6.78** |

### Why the scores should not be over-read

- Candidate 1 scores high because the task is measurable and the resources are public, not because Bangla ASR's exact gap has been proven novel.
- Candidate 2 is strong in academic framing, but direct prior art around technical replicates prevents a high novelty score.
- Candidate 3's impact and novelty potential are good, but the exact local research gap is not verified and participant access can derail the study. It should not be selected until these gates are addressed.
- Candidate 5 scores well on resources and metrics but loses novelty because recent papers directly address generic cross-dataset IoT IDS evaluation.
- Candidate 6 is a credible alternative to model evaluation if the student prefers data-centric research and can build a reliable audit procedure. It overlaps with Candidate 1 and should not be run as two separate full theses unless scope/time permit.

The ordering combines the scores with novelty gates and avoids treating an overlapping data-quality audit as an independent final-three topic. The IoT IDS candidate has a higher arithmetic score than HCI, but its generic version faces a high-impact novelty risk because recent papers directly address the broad cross-dataset question. The highest numerical total does not override fatal prior-art or feasibility risk.

## 4. Topic 1 — recommended: Bangla ASR generalization and error analysis

### Proposed title

**Do Bangla ASR Models Generalize Across Corpora? A Reproducible Robustness and Error Analysis**

### Research problem and background

Automatic speech recognition (ASR) converts speech into text. A model can appear reliable on one test set but make substantially different errors on another corpus or under noisy conditions. FLEURS is a multilingual benchmark covering 102 languages, and an open Bengali Common Voice dataset paper already documents Bangla speech data and benchmark baselines. A peer-reviewed ACL 2025 audit also found quality problems across some multilingual speech datasets, especially at the macro level for less institutionalized languages. That paper's concrete case study is Taiwanese Southern Min, so it is supporting context—not direct evidence that Bangla has the same exact problem.

Sources: [FLEURS (Conneau et al., 2022)](https://arxiv.org/abs/2205.12446); [Bengali Common Voice ASR dataset (2022 preprint)](https://arxiv.org/abs/2206.14053); [Lau et al., ACL 2025](https://aclanthology.org/2025.acl-long.370/); [OpenSLR SLR53](https://www.openslr.org/53/); [Whisper base model card](https://huggingface.co/openai/whisper-base).

### Specific gap and novelty type

The *general problem*—cross-domain model performance and dataset quality—is established. The defensible possible gap is an exact, controlled Bangla-specific evaluation protocol that compares current model checkpoints over distinct corpora and well-defined acoustic stress conditions, with careful normalization and error analysis. This is a **provisional empirical/evaluation contribution**, not a claim of new ASR architecture. A final search may reveal a recent paper that overlaps substantially; if so, change the question before proposal approval.

### Research questions

- **RQ1:** How do WER and CER for selected open multilingual ASR models differ between two Bangla speech corpora under a locked decoding and normalization protocol?
- **RQ2:** Does a controlled range of synthetic noise levels change error rates or model rankings relative to clean audio?
- **RQ3:** Which error categories (e.g., substitutions, insertions, deletions, orthographic variants, named entities) account for most of the observed performance differences?
- **RQ4 (optional):** How sensitive are the conclusions to alternative but defensible Bangla text-normalization policies?

**Hypotheses, if required:** (H1) performance varies across corpora for the same model; (H2) noise increases error rates, possibly at different rates across models. Treat them as hypotheses to test, not expected facts. If no corpus effect appears, that is a meaningful result.

### Method and experimental design

1. Pre-register a small list of two or three models (e.g., Whisper `tiny`/`base` and one independently developed open model if a compatible Bangla checkpoint is verified). Avoid a large leaderboard.
2. Choose two compatible data sources after checking licence, transcript conventions, speaker metadata and download volume. Candidates: Common Voice Bengali, FLEURS Bengali, OpenSLR SLR53. Begin with a small pilot; SLR53 is large, with archive parts around 0.9 GB each.
3. Specify sample size and selection before running the models. Aim for several hundred to about 1,000 test utterances per corpus if runtime and data quality allow; use a speaker-disjoint subset when metadata permits. Do not claim dialect-wise findings without dialect labels.
4. Document language/decoder settings, model revision/hash, inference software version, audio resampling, segmentation, reference transcript, text normalization, hardware and decoding parameters.
5. Evaluate the clean subset, then add controlled noise at pre-specified levels. Do not conflate synthetic noise with field recordings.
6. Compute WER and CER per utterance and corpus, bootstrap confidence intervals, paired comparison where samples are aligned, and model/corpus condition tables. Conduct a human-checked error analysis on a stratified subset.
7. Release scripts, config files, data manifests, run logs and a reproducible analysis notebook. Share audio only if the data licence allows it; otherwise share IDs and scripts.

### Resources, licence and compute

| Resource | Purpose | Access / licence check |
|---|---|---|
| Mozilla Common Voice | Bengali speech/test subset | [Official catalogue](https://commonvoice.mozilla.org/en/datasets); current release lists licence, locale, format and size. Record the exact release and its licence. |
| FLEURS | Independent multilingual benchmark | [Paper](https://arxiv.org/abs/2205.12446), [Google Research](https://research.google/pubs/fleurs-few-shot-learning-evaluation-of-universal-representations-of-speech/); verify current access and terms before download. |
| OpenSLR SLR53 | Alternative large Bengali speech corpus | [Official page](https://www.openslr.org/53/); about 196K utterances, CC BY-SA 4.0, large multi-part archive. Use a bounded subset if appropriate. |
| Whisper base | Initial inference-only model | [Model card](https://huggingface.co/openai/whisper-base); Apache-2.0 listed by repository. Pin revision and software version. |

**Expected hardware:** a normal laptop may run small inference-only models slowly; a university GPU or free/limited notebook GPU is helpful but not strictly assumed. Large `medium`/`large` checkpoints are not required. Keep the initial experiment small enough to complete on available resources. Estimate runtime during Week 2 using 50–100 utterances before finalizing sample size.

### Baselines and evaluation

- Baselines: each model on each corpus with one identical pre-processing/evaluation protocol; a normalized versus minimally normalized transcript comparison; a clean versus noisy condition.
- Primary metrics: WER and CER. Report per-corpus and condition-level values and uncertainty; avoid accuracy alone.
- Secondary measures: inference time per audio minute, failure cases by error type, and memory if practical.
- Quality safeguards: manually inspect references for a sample; remove or flag empty/malformed utterances using a predeclared policy; preserve the exclusion log; check duplicate audio/text and speaker overlap where metadata permits.
- Interpretation: model rank differences are not evidence of demographic bias unless relevant speaker data and a defensible comparison exist.

### Expected contribution

A reproducible empirical map of when model performance changes, plus an auditable Bangla error taxonomy and evaluation protocol. Results can be useful even if the models are similar or the original hypothesis is unsupported. Publication is possible only if the final prior-art search verifies a distinct contribution and the evaluation quality is strong; no outcome is guaranteed.

### Risks and fallback

- **No distinct gap after literature review:** narrow to one clearly untested condition or do not proceed.
- **GPU access unavailable:** use Whisper tiny/base and a smaller sample; no fine-tuning.
- **Dataset license/access is cumbersome:** use another compatible official public corpus and document the decision.
- **Speaker metadata absent:** conduct corpus-level analysis only, avoid dialect/speaker subgroup claims.
- **Reference text quality poor:** build a verified small test set only with a reliable annotation process and supervisor/qualified reviewer.

## 5. Topic 2 — RNA-seq computational reproducibility

### Proposed title

**Stability of RNA-seq Differential-Expression Results Under Technical Replicates and Version-Pinned Workflows**

### Research problem and gap

Baykal et al. (2024) explicitly distinguish repeated execution of the same tools from reproducibility across technical replicates; Lemoine et al. (2023) review workflow systems as support for reproducible and reusable bioinformatics analysis. Yet there is direct prior art on technical replication, including [GSE85806](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85806). This makes the topic credible but means the thesis must clearly state how its measured analysis differs from published studies.

### Research questions

- **RQ1:** How stable are gene-level log-fold-change rankings across a selected set of technical replicates under a locked workflow?
- **RQ2:** How much do a very small number of predeclared workflow/version choices change significant-gene overlap and ranked gene lists?
- **RQ3:** Can containerized/pinned environments reproduce the same pipeline outputs within documented tolerances?

### Method

Use a single, supervisor-approved public dataset with a documented replicate design. First reproduce the dataset's reference analysis if available; then vary only one or two factors chosen from the literature (not arbitrary parameter fishing). Use one or two established analysis packages/workflows, record exact versions, and run differential-expression analysis with consistent design metadata. Report effect-size correlation, rank correlation, significant-list overlap, FDR behavior, and runtime. Separate repeatability of software execution from biological validity.

### Datasets and software

- [GSE85806 on NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85806) is a documented public technical-replication dataset; the record describes Drosophila samples sequenced whole or split. It also has a published prior study, so read that paper before adopting it.
- [recount3 / Bioconductor](https://bioconductor.org/packages/release/bioc/html/recount3.html) provides uniformly processed human/mouse RNA-seq and QC metadata, but not every project will contain the specific technical replicate structure needed for the question.
- Use a reproducible R/Bioconductor environment and pin exact package versions. Re-check package licences and data terms when downloading.

### Evaluation, outcomes and risk

Outcomes may show high stability, low stability, or stability in large effect-size genes but not near the significance threshold. Any of these is interpretable. The work is not a wet-lab thesis and cannot claim new biology without independent domain validation. A supervisor knowledgeable in RNA-seq and experimental design is a mandatory resource. If the closest studies already answer the selected comparison, switch question or candidate.

## 6. Topic 3 — HCI accessibility in Bangla web tasks

### Proposed title

**Beyond Automated Checks: Accessibility Barriers in Bangla Web Tasks for Screen-Reader Users**

### Research problem and gap status

WCAG 2.2 supplies a standards baseline, but the current search did not verify whether the intended Bangla websites/tasks already have high-quality user studies. This is an **unverified gap** until focused HCI literature review. The research value is in testing observed task completion rather than merely counting automated violations.

### Research questions

- **RQ1:** Which accessibility barriers recur across a defined sample of Bangla public-service or education web tasks?
- **RQ2:** Which task failures are missed by automated accessibility tools?
- **RQ3:** Which interface issues are associated with failure in keyboard/screen-reader interaction?
- **RQ4 (optional):** Does one standards-informed redesign improve successful task completion in a second session?

### Method and measures

Select 5–8 websites and no more than 3–4 representative tasks per site. Run automated tests and a documented manual test script on fixed browser/OS/screen-reader combinations. If ethical approval and participant access permit, recruit a small formative cohort of blind/low-vision Bangla users and conduct moderated tasks. Record informed consent, accessible study materials, participant privacy, task success, time, error counts, severity-coded barriers and qualitative observations. A small usability study is not a population-level prevalence estimate.

### Resources, risk and fallback

- Baseline: [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/).
- Tooling: browser accessibility tree/DevTools, automated axe/WAVE-type checks, manual keyboard review and screen reader software; pin versions and document configurations.
- Need: HCI/accessibility supervisor and ethics approval where required. Confirm a genuine recruitment route before proposal approval.
- Fallback: expert audit only, with the conclusion explicitly limited to the audit sample and setup. Do not say “blind users experience…” if no blind users participated.

### Contribution

A task-based comparison of standards/automated violations versus actual interaction blockers, with reproducible remediation examples. A strong contribution requires careful protocol, qualified user involvement if possible, and focused prior-art evidence.

## 7. Attractive topics that are not first choices

| Topic | Why it is attractive | Why it is unsuitable or risky without narrowing |
|---|---|---|
| “An AI-powered chatbot/RAG system for Bangladesh” | Easy to demo, broad application value | Implementation project more than research; RAG is heavily studied; needs a specific testable evaluation gap. |
| “Novel deep learning model for disease detection” | Clear application story | Risk of weak labels, medical validity issues, leakage and exaggerated claims; may require clinical/domain supervision. |
| “A new intrusion detector with 99% accuracy” | Public datasets and metrics available | Single-split aggregate accuracy is weak evidence; data leakage, class imbalance and known dataset artifacts are common concerns; exact cross-dataset question already studied. |
| “Compare every LLM for coding” | Current and easy to explain | API models change, calls cost money, outputs are stochastic, task datasets may leak into pretraining, and the result is quickly outdated. |
| “Build a new TinyML model” | Hands-on engineering | Strongly dependent on hardware and energy measurement; method novelty is hard without a specific resource-constrained hypothesis. |
| “Analyze all human genes and predict disease” | Uses public biological data | Broad, biologically ambitious, risk of multiple-testing and unsupported causal claims; too much scope for two semesters. |
| “Study accessibility for all people with disabilities” | Important social value | Population too broad; requires heterogeneous user recruitment and careful ethics. Narrow to one language, task family and assistive-tech configuration. |
| “Blockchain for healthcare/IoT” | Familiar and fashionable | Often begins with technology selection rather than an evidenced problem; do not choose without a concrete baseline and measurable system property. |

## 8. Before proposal approval: mandatory gates

- [ ] At least 20 close studies logged for the selected domain, prioritizing 2022–2026.
- [ ] The closest five papers have methods, datasets, splits, metrics and limitations documented from full text where possible.
- [ ] Exact proposed question and synonyms searched across relevant academic sources.
- [ ] Data access, licence and dataset versions verified; sample pilot runs successfully.
- [ ] Supervisor confirms research contribution and can validate domain assumptions.
- [ ] Core experiment can run on available hardware within a few days per full evaluation cycle.
- [ ] Evaluation plan includes meaningful baselines, error analysis and uncertainty where appropriate.
- [ ] The minimum viable thesis remains credible if the main hypothesis is false.
- [ ] Participant ethics/recruitment is approved or the topic has a defensible non-user-study design.
- [ ] Stop/change criteria are defined before substantial implementation.
