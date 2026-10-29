# Feasibility and methodology

**Scientific-contribution reset, 24 October 2026.** Ten candidates; choose one thesis for three students. Core 16-20 weeks, optional limited buffer. Plans are unexecuted: no datasets/weights downloaded, models run or packages installed. Official pages, abstract/full-text HTML and cheap metadata APIs were checked. No PDFs or PDF rendering intermediates are permitted.

## Separate scientific viability from implementation feasibility

A runnable baseline does not establish a contribution. Each plan must pass two independent gates: (1) the proposed scientific question remains consequential after strong existing methods and correctness controls, and (2) the required data/comparator fits permitted access and the measured resource budget. A high feasibility label cannot promote a weak gap.

The detailed per-topic hypotheses, baselines, controls, metrics and team roles are in [the dossier](THESIS_TOPIC_SHORTLIST.md). The following is the implementation contract; it does not authorize expensive experiments during this research-planning task.

## Dataset access and licensing register

**Access language:** 'Page/card checked' means a description was retrieved; 'metadata verified' means counts/terms or a file listing were inspected; neither means the binary downloaded successfully. Authored data are proposed, not already generated. Code, weights, annotations and source images can have separate licenses.

### T03: Can extraction confidence survive grammar constraints?

[Official route](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct). 600 proposed authored non-personal text records with exact present/absent/contradictory evidence, split 100 development /100 calibration /400 test by template family. Six distinct schema families; generated text should be small (target <10 MB, not measured). No external data access needed. Generator/data can receive a permissive license at release. Natural-text extension needs separate licensed access.

**Model/comparator route:** Required, optional and nullable prompting; prompt-only versus grammar decoding; nullable schema alone; masked/unmasked min and mean field log-probability; temperature/isotonic calibration; evidence-first two-pass extraction. GAD/ASAp is a distribution-alignment comparator where obtainable, not an accuracy oracle. Assay-style aggregation is mandatory.

**Resource plan and fallback:** Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct (Apache-2.0 cards previously checked), inference one at a time, batch 1, 1024 input/256 output cap. Weight storage alone about 3-3.4 GB FP16; cache/runtime add memory. Target T4 <=15 GB; no measured peak. CPU 0.5B fallback tests instrumentation but cannot establish 1.5B transfer.

### N11: Resetting an adapted vision model without mistaking class imbalance for collapse

[Official route](https://zenodo.org/records/2535967). CIFAR-10-C author release: 2.9 GB, 10,000 base test images repeated across corruption/severity conditions; CC BY 4.0 verified by Zenodo metadata API. Construct class-skewed and balanced streams using existing labels only for offline evaluation; IDs remain grouped across variants. No binary download has run.

**Model/comparator route:** Frozen source; Tent/ETA-style adaptation; periodic RDumb-style reset; ASR; source/adapted disagreement; partial-imbalance-aware LATTA where code and weights permit. Author ASR repository links code; runnable adaptation weights not locally checked.

**Resource plan and fallback:** Small or standard CIFAR classifier; adapt only normalization/limited parameters, batch at most 32 initially. Single T4 target <=15 GB, measured fit pending. Frozen source adds inference overhead that must be charged. CPU fallback uses a shorter stream and smaller classifier, with restricted external-validity claims.

### T07: Choosing person masks that preserve the right person's pose

[Official route](https://cocodataset.org/#termsofuse). COCO 2017 validation: 5,000 images, approximately 1 GB plus person masks/keypoints/boxes. Annotation CC BY 4.0 and separate image rights; official dynamic terms body remains unretrieved in this environment. Plan 300 crowded instances from image-disjoint groups; no data downloaded. OCHuman extension requires a separate license/annotation check.

**Model/comparator route:** Original predicted masks, no-mask pose, equal-area erosion, neighbor-box subtraction, BMPv2 mask refinement and PMPose. Official BMP releases/ProbPose code routes checked previously; conditioned checkpoint rights and T4 fit remain gates.

**Resource plan and fallback:** Frozen small conditioned pose model, T4 batch 1 at fixed crop resolution; 300 instances x up to 4 masks. No SAM/pose fine-tuning or 3D reconstruction. CPU can validate coordinates and run reduced inference; an unconditioned CPU model cannot substitute for the central experiment.

### T02: Recovering identities after burst frame loss under non-linear motion

[Official route](https://motchallenge.net/data/MOT17/). MOT17 official 5.5 GB full archive; 9.7 MB labels archive, cached detections/IDs. CC BY-NC-SA 3.0 plus sequence terms. Seven underlying training videos, not 21 independent scenes despite detector replicas. Archive routes checked; no binary download. Offline training evaluation, not closed-server submission.

**Model/comparator route:** Timestamp-aware SORT, ByteTrack and OC-SORT; acceleration/constant-acceleration filter; SORT-LFR where code permits; fixed-lag recovery; Sentinel-style confidence/survival controls. Do not compare only naive unit-step SORT.

**Resource plan and fallback:** CPU association on cached detections, subset then seven videos with three loss schedules and limited retention levels. Appearance costs require cached T4 features and must be charged. SORT-LFR/Sentinel full-code availability remains untested; no claim of hundreds of runs in minutes.

### T01: Spending annotation effort where it changes the model-selection decision

[Official route](https://github.com/easonnie/ChaosNLI). ChaosNLI CC BY-NC 4.0: 4,645 items total, 3,113 three-class SNLI/MNLI items for core, 100 labels/item and released model logits. Archive bytes unverified; textual release should avoid model downloads. Counts can simulate random label draws without assuming annotator IDs or chronological order. Local label/logit alignment untested.

**Model/comparator route:** Uniform, random, entropy-targeted, Neyman variance allocation, correlated-bandit allocation adapted faithfully where compatible, plug-in versus shrinkage estimators, fixed-budget and valid sequential stopping. Do not apply Miller-Madow blindly as a generic divergence debiaser.

**Resource plan and fallback:** CPU vectorized count simulations/cached predictions, initial 200 item groups then all permitted core items; no model training. Runtime unmeasured. Statistical validity, not hardware, is the main workload bottleneck.

### N15: Finding when inferred database rules hide real Text-to-SQL errors

[Official route](https://yale-lily.github.io/spider). Author-created relational worlds: proposed 30 schemas, 300 natural-language/gold SQL templates and controlled mutants, plus outputs of two small open models. Hold out schemas and rule families. SQLite files/text target <100 MB, not measured; authored release can be permissive. Spider 1.0 official source has 10,181 questions/200 databases; external redistribution/access terms were not fully reverified, so it is an extension rather than a core dependency.

**Model/comparator route:** Single-database execution, hard-constraints-only bounded verification, mined-all, SpotIt+-style local-model validation, random relaxation and leave-one-rule-out. Use official SpotIt artifact; no paid validation API. If a faithful essential verifier cannot run, stop the central claim.

**Resource plan and fallback:** CPU SQLite/solver, initial 3-row/table bound and per-pair timeout; do not copy server-scale 600-second/8GB-per-core settings blindly. Small SQL-model inference sequentially on T4; CPU cached/mutant-only fallback restricts LLM conclusions. Solver memory/runtime unmeasured.

### N12: Repairing uncertain table layouts without inventing cell structure

[Official route](https://github.com/ibm-aur-nlp/PubTabNet). PubTabNet PNG/HTML/cell-box data; author README links ajimeno/PubTabNet. HF metadata lists a full 11,244,059,914-byte archive (~11.24 GB), above the preferred 10 GB. Plan 600 document-grouped validation tables plus authored PNG fixtures. Selective access/annotation extraction untested. Author LICENSE says CDLA-Permissive-1.0 annotations with PMC image terms, whereas HF card says CDLA-Sharing-1.0: resolve this discrepancy and honor upstream image terms before redistribution.

**Model/comparator route:** Frozen Microsoft Table Transformer and standard postprocessing, greedy grid repair, minimum-cost feasible projection, max-score rejection, TTA-m-style ensemble uncertainty, and FastTab if released. TATR official code/checkpoint routes exist; local loading not tested. Multi-model training from TTA-m is not required for the cheap proxy, which must be labelled as such.

**Resource plan and fallback:** Frozen DETR-scale parser on T4 batch 1, bounded candidate search on CPU, image-size cap. At most 600 core tables, cache detections. CPU parser inference is slower fallback; missing labels/PNG access blocks the core.

### T06: Knowing when to inspect more image patches before judging quality

[Official route](https://www.colorado.edu/lab/live/live-wild-image-quality-challenge-database). LIVE Challenge: 1,162 authentically distorted images with many opinion scores, author site free research access via a form; no form submitted or data downloaded, archive bytes not verified. Original LIVE copyright notice allows reuse with its notice/acknowledgment; preserve all terms. KADID-10k (~3.1 GB, research use) is a controlled global-distortion comparator, not sufficient evidence of localized perceptual failures. Proposed small authored local corruptions are stress tests without new human truth.

**Model/comparator route:** Uniform/grid/random sampling, fixed-budget saliency, DPSF/ReLIQS where obtainable, simple variance stopping, and full-patch frozen ARNIQA-style scoring. Include a no-adaptation calibrated preference baseline.

**Resource plan and fallback:** Frozen features, T4 batch 1; core at most 600 authentic images, limited patch budgets. CPU BRISQUE-style fallback tests acquisition logic but cannot replace a missing strong neural comparator. Actual runtime and weight terms untested.

### N13: Keeping several plausible depths when stereo images are ambiguous

[Official route](https://www.eth3d.net/datasets#low-res-two-view-training-data). ETH3D official stereo benchmark: 27 low-resolution training pairs with disparity/validity labels for a scene-grouped core. Official indexed license is CC BY-NC-SA 4.0. The dataset page repeatedly timed out and direct HTTPS failed in this environment; binary access/bytes remain unverified. Plan a <1 GB selected-pair cap, not a measured archive size. Authored stereo scenes can test implementation but cannot replace real-data confirmation.

**Model/comparator route:** CPU SGM/census-style cost volume; learned frozen stereo only if cost-volume access and rights permit; variance intervals, possibility-theory alpha cuts and their extrema, top-k/highest-density sets, and a generic calibrated-set baseline.

**Resource plan and fallback:** CPU cost volumes at reduced verified resolution, bounded disparity range and scene-at-a-time processing. Optional T4 inference batch 1; no SceneFlow training. Resolution/disparity caps change the task and must be controlled.

### N14: Asking the smallest useful question when instructions conflict

[Official route](https://github.com/NLPCode/ConInstruct). Proposed 600 authored instructions: satisfiable, intrinsically conflicting and ambiguously worded cases, with canonical constraints, acceptable clarification answers and paraphrase families. Target text <10 MB, not measured; authored license chosen at release. ConInstruct's official code/data route exists; external data license not audited, so no redistribution is assumed.

**Model/comparator route:** Direct clarification prompt; deterministic DSL parser/solver; single-parse minimal unsat core; generic self-refinement; typed/core repair following Sarkar; random question and greedy uncertainty/information-gain choices. Use small local models only.

**Resource plan and fallback:** CPU SAT/constraint solver; Qwen2.5-1.5B or SmolLM2-1.7B inference on T4 sequentially, cap candidate parses at 3. CPU small-model fallback reduces language coverage. No paid judge or user study is presumed approved/performed.

## Essential access and resource gates

| Candidate | First small workload, proposed | Essential gate / bottleneck |
|---|---|---|
| T03 | 30 authored records, one schema and one small model, then 600 records | Capture raw pre-mask logits and grammar masks; retain legal null handling; ordinary confidence gate is baseline |
| N11 | One corruption and prior-only stream, then held-out joint shifts with five orders | Source weights plus faithful ASR/reset comparator; compare full memory and extra source inference |
| T07 | 20 actual crowded instances, then 300 | Obtain a genuinely mask-conditioned checkpoint and real mask candidates; oracle-only pruning fails |
| T02 | One video/time fixture, then seven independent training videos | Strong acceleration/recovery comparator and observed-frame/latency evaluation; no identity GT in policy |
| T01 | 200 item groups and known-distribution simulations, then 3,113 core items | Correct adaptive-sampling/stopping assumptions; no independence fiction from reused label counts |
| N15 | Five authored schemas, bounded 3-row search, then wider family holdout | Essential bounded verifier and independent domain oracle; no proprietary LLM validator |
| N12 | 20 PNG/HTML tables, then 600 article-grouped tables | Resolve author/mirror terms, obtain labels and correct-image candidates; full archive is ~11.24 GB |
| T06 | 50 authentic human-rated images, then at most 600 | Obtain LIVE via form; verify ratings and modern adaptive patch baseline; selector overhead counts |
| N13 | One valid ETH3D pair, then scene-disjoint folds | Current download route unresolved; 27 training pairs cannot establish precise rare-error guarantees |
| N14 | 30 oracle-checked instructions, then 600 | Parsing fidelity, minimal-question comparator and realistic paraphrases; deterministic grammar solving is baseline |

No GPU-hour, CPU-minute or peak-memory estimate is presented as measured. Use a single T4 <=15 GB, batch 1 for neural inference, conservative token/image/disparity limits and cached outputs. For adaptation, start with limited parameter updates and profile before increasing batch size. An FP16 1.5B model's weights alone are about 3 GB; activations, KV cache and libraries add memory. CPU fallbacks can test mechanics, but cannot support claims about omitted stronger models or missing mask conditioning.

For PubTabNet, do not assume the HF viewer supplies all structure labels; verify PNG/HTML alignment and article IDs. The author license is [CDLA-Permissive-1.0 for annotations plus PMC image terms](https://github.com/ibm-aur-nlp/PubTabNet/blob/master/LICENSE.md), while the [HF card](https://huggingface.co/datasets/ajimeno/PubTabNet) labels sharing-1.0. Preserve these as a discrepancy to resolve, not silently choose the more permissive label. Full file size was verified through a metadata API, not a download. PNGs derived by the dataset authors from documents are usable inputs if rights permit; we will never access their source PDFs.

For LIVE, the [current author page](https://www.colorado.edu/lab/live/live-wild-image-quality-challenge-database) requires an access form. It has not been submitted. For ETH3D, official indexed text identifies CC BY-NC-SA 4.0, but current direct page/HTTPS retrieval failed. Do not infer binary accessibility from indexing. For COCO, individual image rights remain distinct from annotation terms; official dynamic terms-body retrieval remains unresolved. These are commitment gates, not claims that the entire datasets are private or unusable.

## Protocol-specific validity requirements

**T03:** Define the primary accepted-field risk as unsupported accepted values / accepted values, alongside supported-field recall and deferral. Withholding every field is not success. Z = sum of pre-mask probabilities over legal tokens; after masking q(v)=p(v)/Z for legal v. This identity is known mathematics, not the discovery. Compare features at the same prefix to isolate masking; separately run full generation. A small Z is not proof of missing source evidence. Only a grammar allowing null may emit it; otherwise abstain through an explicit outer status. Score punctuation separately from value content. Gating must beat simple min/mean confidence and standard calibration.

**N11:** Cross class-prior changes, image corruption changes and update-induced damage. Macro accuracy/minority recall protect against majority-only success. Use labels only for offline truth about harm and delay. Compare with a frozen-source disagreement trigger and imbalance-aware adaptation, not merely periodic reset. Five stream orders are paired across methods; images and corruptions from one base ID must not leak between trigger development and test. Reproducing ASR on CIFAR is not reproducing its full million-image original benchmark.

**T07:** Report target pose accuracy and neighboring-person joint confusion together. Fix the target box and weights and match mask overlap to test error type, then confirm improvement on real masks without overlap matching. Predicted boxes/masks are deployable inputs; perfect neighbor masks are a clearly marked oracle. Pruning a neighbor box is a strong simple baseline, not automatically an invention. Keep all people/variants of an image together. Missing mask-conditioned weights blocks this thesis rather than silently substituting an unrelated pose estimator.

**T02:** Baseline zero fixes actual elapsed-time state transition, covariance and expiry. Strong baselines include acceleration and existing recovery. Evaluate AssA/IDF1 at matched commitment delay and observed detections. A fixed-lag association buffer/MHT is established and must be compared. Use offline GT curvature to analyze mechanisms only; pre-gap observations must drive the method. Seven MOT videos are seven groups regardless of detector replicas or loss seeds. Score interpolated missing frames separately from retained-observation association.

**T01:** Specify whether the target is the finite released 100-label panel or a human-population estimand; do not conflate them. For squared distribution loss between model q and human distribution p, pairwise comparison cancels the p-squared term, leaving ||q_a||^2-||q_b||^2-2(q_a-q_b) dot p. That enables linear label observations but is standard algebra, not a new theorem. Choosing which item to label adaptively can bias the naive mean: use logged nonzero sampling probabilities and a sequential construction whose assumptions actually apply. Without-replacement counts are finite-population draws, not independent persistent annotators. Simulated-known-distribution coverage checks precede claims on actual labels. Do not claim that an entropy correction generically debiases JSD.

**N15:** Separate hard declared database rules from uncertain inferred rules and independently check domain-valid witnesses. Timeouts/unsupported SQL are unknown, not equivalent. Equivalence under a finite row bound is not a universal proof. Existing SpotIt+ already compares mining/validation/strictness variants; the proposed search must add useful witness-sensitive verdicts at equal CPU budget. SQLite duplicate/NULL semantics and dialect limitations need explicit fixtures. Genuine model errors and seeded mutants are reported separately; no result about broad LLM quality from mutants alone.

**N12:** Cell-grid validity is not correct cell placement. Measure structural risk on accepted/repaired tables and damage to originally correct tables. Candidates must be supported by actual image/line/cell evidence; an optimization objective can otherwise manufacture a tidy false grid. Compare strongest feasible always-repair projection, confidence rejection and ensemble/UQ. Group by article. Include blank and spanning cells; do not use their GT boxes as parser input. Exact/candidate-set recall is needed to understand whether the right layout was ever reachable.

**T06:** Human-risk curves, not stability of a frozen model's score, are primary. Uniform/global KADID distortions do not establish a localized-defect phenomenon. LIVE contains authentic mixtures, not guaranteed local labels: validate strata independently. Keep all pairs involving a given source image in one split. Close human-rating pairs need raw-rater/uncertainty checks. Charge saliency computation, sequential passes and maximum-case patches. A patch-mean interval gives no automatic human-preference guarantee.

**N13:** Compare generic/unrestricted alpha-cut sets, their hull interval and budgeted unions at matched actual coverage. Existing possibility methods already note that alpha cuts are sets. Set cardinality is not the same as hull width, and compactness is not accuracy. Keep disparity units/resizing consistent; exclude unlabelled invalid/occluded pixels according to released validity masks. Calibrate by independent scenes, not iid pixels; with few scenes uncertainty is coarse. Stop if real data remain unavailable or generic component compression suffices.

**N14:** Separate genuine inconsistent intent from parsing error and ambiguous language. A solver certificate applies to its input formalization, not automatically to the user's instruction. Maintain satisfiable matched controls and measure unnecessary questions. Inclusion-minimal conflict sets are not minimum-cardinality sets. Scripted user responses supply a controlled oracle, not proof of good real-user interaction. No claims that a new conflict detector or minimal unsat-core algorithm has been invented.

## Reproducibility and statistical analysis

Freeze hypotheses, primary metric and a development-chosen practical effect/cost threshold before examining test results. Do not invent a promised improvement or a saving percentage. Paired effects, error bars and failure examples matter more than an isolated p-value. Use group resampling over source images, documents, videos, scenes, premise families or schemas as appropriate; patches, cells, pixels and synthetic variants are not independent sample units.

Use five perturbation/stream seeds where stochasticity matters; deterministic cached inference does not need five cosmetic repeats. An exact two-sided Wilcoxon test with five nonzero paired observations cannot deliver p < .05, let alone .01. Therefore the local skill's example threshold is not blindly promised: use sufficient independent groups or report appropriately coarse intervals and no significance claim. A nonsignificant difference is not proof of equivalence. Multiple exploratory outcomes are labelled as such.

Ordinary fixed-time intervals cannot be repeatedly inspected as if they were anytime-valid. Conditional calibration or performance guarantees under deployment shift are not implied by in-distribution calibration. Check independence/exchangeability/finite-population and adaptive-policy assumptions before invoking any theorem. A held-out empirical bound with few scenes is not a universal safety guarantee.

Preserve permitted raw outputs, immutable IDs, hashes, split manifests, seeds, model/weight revisions, hardware and environment versions. Pin actual versions only after a running baseline; no imaginary lockfile is supplied. Code and data release must respect rights and use scripts/IDs rather than restricted raw assets. No edits to infrastructure or environments are part of this planning phase.

## Coordinated three-person execution

| Weeks | Scientific milestone | Team coordination |
|---|---|---|
| 1-2 | Exact competitor/rights/baseline gates; select one thesis; profile smallest central experiment | A audits data/oracle; B reproduces strongest baseline; C checks contribution and evaluation assumptions |
| 3-6 | Correct baseline zero; working essential comparator; frozen group split; intervention prototype | Cross-review oracles and raw predictions before optimizing results |
| 7-8 | Minimum experiment tests mechanism and a decision/remedy, not just model loading | All three explain primary outcome and strongest alternative explanation |
| 9-12 | Confirm held-out result; component ablations and equal-cost controls | Independent rerun of key slice; Month-3 baseline checkpoint |
| 13-16 | One essential transfer condition or independent source; stop optional expansion if core weak | A/B/C integrate data, method and statistics into one research claim |
| 17-20 | Thesis writing, allowed artifact release, independent reproduction and defence | Shared technical ownership; each student defends the full protocol |

The roles in each topic are coordinated parts of one contribution, not three independent projects. At week 4, switch if the central issue disappears under a standard correction or comparator. A failed pilot can inform selection, but baseline hygiene is not automatically enough thesis depth. Keep publication extensions subordinate to completing a defensible undergraduate thesis.


---

<details>
<summary>Superseded snapshot before the scientific-contribution reset of 24 October 2026; preserved history</summary>

<!-- SCIENTIFIC_RESET_SNAPSHOT_START -->
# Feasibility and methodology

**Active plan: 24 October 2026.** One thesis, three students, 4-6 months; core completion target 20 weeks. Every candidate remains Conditional. A public page or license check is not a successful local download, runnable checkpoint or verified T4 fit. No experiments, installations or dataset downloads were executed in this research phase.

## Commitment gates

Weeks 1-2 must establish (1) that the nearest work does not already answer the exact question, (2) permitted access to the small data slice, (3) a runnable strongest essential baseline, and (4) a measured CPU/T4 pilot budget. If any central gate fails, stop the candidate and assess another. CPU fallbacks may support preliminary diagnostics but cannot replace a missing central conditioned model or strong comparator while retaining the original claim. Keep a baseline result for the Month-3 checkpoint; the plan aims for week 8, subject to actual departmental dates.

No paid API, large-model training, medical annotation or restricted PDF processing is required. Do not open PDFs or introduce PDF rendering intermediates, including inside formula-metric tools. Use only PNG/SVG/ink and authored plain text. Free Colab capacity is variable; save intermediate caches and make each job resumable.

## Dataset and model access register

All listed routes were investigated via official pages/cards, not downloaded locally. Figures below are published archive estimates or counts, not measured disk use. Check upstream image conditions and code/weight licenses separately. Publish scripts, IDs and configurations where data redistribution is restricted.

### T01: data gate

[Official source](https://github.com/easonnie/ChaosNLI). 4,645 labeled items; core 3,113; archive bytes not verified. Official label/logit links and CC BY-NC 4.0 checked; local access and alignment untested.

ChaosNLI official JSONL and released logits, CC BY-NC 4.0. There are 4,645 items total, including 3,113 three-class SNLI/MNLI items for core. The repository links BERT/RoBERTa/XLNet/BART/ALBERT/DistilBERT predictions. Archive bytes unverified; textual counts/logits avoid model downloads. Annotator identities are not assumed available.

### T02: data gate

[Official source](https://motchallenge.net/data/MOT17/). Full archive 5.5 GB; label archive 9.7 MB. Official archive/terms checked; downloads untested. Seven underlying training videos, despite 21 detector-sequence variants.

MOT17 official archive: 5.5 GB full data and 9.7 MB labels archive; public boxes, IDs and detections. CC BY-NC-SA 3.0 plus upstream sequence terms. Server submissions are closed; offline training evaluation is possible. Twenty-one detector-sequences represent seven underlying training videos, not independent scenes. Links/terms checked, downloads untested.

### T03: data gate

[Official source](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct). 600 proposed authored records; no existing data access required. Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct cards identify Apache-2.0 models. Weights and decoding libraries not installed or tested.

Author-created synthetic records rendered into plain text, with exact field provenance and deliberate omission; no scraped or personal data. Proposed core: 600 independent records, split 100 development / 100 validation / 400 test, six held-out template families. Publish generated data/code under a chosen permissive license; no existing dataset download is required.

### T04: data gate

[Official source](https://github.com/google-research/google-research/tree/master/mathwriting). 2.9 GB archive; 1.5 MB excerpt; pen strokes and formula labels. Official README/license checked, download untested. NC/SA and upstream Wikipedia formula conditions apply.

MathWriting official InkML/normalized LaTeX: 2.9 GB full archive, 1.5 MB excerpt. Data CC BY-NC-SA 4.0 with stated Wikipedia formula terms. Rasterize ink to PNG and add authored expressions/known mutations. No PDF inputs, outputs or rendering intermediates. Author split retained; released writer IDs are not assumed available.

### T05: data gate

[Official source](https://github.com/zalandoresearch/fashion-mnist). 60,000 training / 10,000 test grayscale 28x28 images; approximately 29.45 MiB compressed dataset estimate. MIT release checked; local ingestion untested.

Fashion-MNIST core: MIT-licensed, 60,000 train / 10,000 test, 28x28 grayscale. Use a small CNN trained from scratch so data exposure is known. CIFAR-10 is a stronger extension only after original-image terms and training budget are checked.

### T06: data gate

[Official source](https://database.mmsp-kn.de/kadid-10k-database.html). Approximately 3.1 GB; 81 pristine sources, 10,125 distortions, 30 ratings/image. Site allows research, not verified unrestricted redistribution. Raw rating availability linked, not ingested.

KADID-10k official research download, about 3.1 GB; pristine-source families and human-rating information permit grouped evaluation. Site expressly permits research use but no blanket redistribution license was found; distribute IDs/scripts, not raw images. No new subjective labeling in core.

### T07: data gate

[Official source](https://cocodataset.org/#termsofuse). 5,000 validation images, approximately 1 GB plus annotations. Annotation CC BY 4.0 and separate image rights must be respected; dynamic official terms body was not retrieved in this phase. No image download. Optional CropCOCO card GPL-3.0 does not erase upstream rights.

COCO 2017 validation images, person keypoints, boxes and masks: 5,000 images, approximately 1 GB plus annotations. Annotation CC BY 4.0; individual Flickr-image rights remain separate. Optional CropCOCO card: about 4.11k examples, GPL-3.0 card with inherited image rights. Routes checked; no data downloaded.

### T08: data gate

[Official source](https://huggingface.co/datasets/nikitam/ACES). About 36.5k rows in the official card; contrastive outputs/error categories. CC BY-NC-SA 4.0 checked. Span labels and composability must be validated before selecting the 200-source core.

ACES / Span-ACES official author release, CC BY-NC-SA 4.0; select English-target examples with unambiguous spans and construct only composable, non-overlapping perturbations. Target 200 independent source examples, with 100 double-checked for semantic validity; discard ambiguous combinations. No requirement for fluent Bangla annotation.

### T09: data gate

[Official source](https://www.vcl.fer.hr/comofod/). 200 small-category source sets; 10,400 postprocessed 512x512 images. Academic/scientific use, no redistribution, originals must be preserved. Archive bytes and local download untested. Large contact-only category excluded.

CoMoFoD small category: 200 source sets, 10,400 postprocessed 512x512 images and masks. Official terms: free academic/scientific use, no redistribution, preserve downloaded originals; derived images may be created. Archive bytes unverified; contact-only large category excluded. Authored periodic textures provide separate known-authentic controls.

### T10: data gate

[Official source](https://www.openslr.org/12/). Speech Commands v0.02: 105,829 one-second clips, archive bytes unchecked; LibriSpeech dev-clean/test-clean archives 337/346 MB. Both official cards identify CC BY 4.0. Local audio access/filtering untested.

Speech Commands v0.02 official card: 105,829 labeled one-second clips, CC BY 4.0; archive bytes unverified. LibriSpeech dev-clean/test-clean real speech: 337/346 MB archives, CC BY 4.0. Remove target-word utterances using transcripts and disclose matching limits. Public routes checked, no audio downloaded.

Other official routes needed by the plans: [ChaosNLI license](https://github.com/easonnie/ChaosNLI/blob/master/LICENSE), [SmolLM2 model](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct), [MathWriting archive description](https://github.com/google-research/google-research/blob/master/mathwriting/archive_readme.md), [CropCOCO](https://huggingface.co/datasets/vrg-prague/CropCOCO), [CoMoFoD agreement](https://www.vcl.fer.hr/comofod/release_agreemen.html), and [Speech Commands official dataset card](https://huggingface.co/datasets/google/speech_commands). Code/model weights can have different conditions from these datasets. T07's official dynamic COCO terms body remains a verification gap; do not describe that check as completed.

## Per-candidate experimental contracts

These are proposed workloads, not executed benchmarks. Begin with one group/condition and profile memory, latency and output validity. Freeze the primary comparison before scaling up. A larger extension is optional and cannot replace a missing core result.

### T01: Can a small panel of human labels change which language model looks best?

**Comparison:** With predictions fixed, how does reference-panel size affect model rankings under distribution-based language-inference metrics?

**Baselines:** Majority accuracy, cross-entropy, soft Brier and Jensen-Shannon divergence; raw counts versus Dirichlet smoothing. The released 100-label panel is a finite reference, not population truth.

**Primary measurements:** Pairwise model-rank reversal probability, Kendall agreement, interval width and coverage on controlled count simulations.

**Split and controls:** Split by premise group. Sample disjoint count panels without replacement; repeat with replacement as sensitivity. Separate item and label-count resampling. Fit smoothing/stopping only on development groups; no demographic or persistent-annotator assumptions.

**Workload and hardware:** CPU vectorized NumPy/SciPy on cached predictions; panel sizes 3/5/10/20/50 and 200 resamples proposed. Profile a small slice first. Fresh encoder inference on T4 optional.

**Minimum and checkpoint:** Week 8: audited label/logit alignment and rank curves. Week 20: held-out-model/task and estimator checks.

**Extension:** A second licensed multi-rater task and a stopping policy meeting a declared ranking-confidence target.

**Failure gate:** No new contribution if prior fixed-prediction panel studies answer the comparison or realistic rankings stay stable without a useful uncertainty consequence.

**First unresolved check:** Verify item/logit ordering and distinguish model-ranking uncertainty from Kohli's held-out-annotator analysis.

### T02: Tracking through burst frame loss at the same average frame rate

**Comparison:** Does clustered frame loss hurt identity tracking more than regular thinning at equal retention after timestamp and track-expiry controls?

**Baselines:** SORT, OC-SORT and ByteTrack association using identical detections; elapsed-time covariance and expiration controls; SORT-LFR if code available. No detector training.

**Primary measurements:** HOTA/AssA, IDF1, switches/minute, recovery delay in original time and retained detection coverage.

**Split and controls:** Match regular/random/burst retention and duration. Keep detector replicas together in video splits. Five loss schedules per condition; unit-step versus time-aware controls. Score observed frames first; interpolation is a separate experiment.

**Workload and hardware:** CPU association/TrackEval on cached detections. Initial one video, then seven videos x three retention levels x three schedules x five seeds x three trackers. Runtime unmeasured; T4 embeddings optional.

**Minimum and checkpoint:** Week 8: time fixtures, two trackers and curves. Week 20: strongest comparator, recovery and transfer controls.

**Extension:** Another licensed dataset or irregular capture, with a policy transferring without per-video tuning.

**Failure gate:** No method claim if correctly timestamped standard trackers or SORT-LFR experiments explain the result.

**First unresolved check:** Audit irregular-time coverage in closest methods and confirm public detection fields.

### T03: When output contracts force unsupported values in small-language-model extraction

**Comparison:** Does requiring a value for a field with absent evidence increase unsupported extraction, independently of key wording and constrained decoding?

**Baselines:** Direct free-text extraction; prompt-only JSON; grammar-constrained JSON; required string / required nullable / optional field schemas; evidence-first extraction plus deterministic serializer. Qwen2.5-1.5B-Instruct primary; SmolLM2-1.7B-Instruct second family. A deterministic exact-string extractor is a sanity baseline.

**Primary measurements:** Unsupported non-null field rate among absent fields; present-field exact-match recall; supported-field precision; JSON validity separately; generated tokens and latency.

**Split and controls:** Cross present/absent evidence with three schema contracts and two decoding regimes; hold task instructions, field meanings and input fixed. Rotate neutral keys as a control. Pair by underlying record; report whether null simply suppresses all outputs. Evidence spans must genuinely occur and support the field; string presence alone is not sufficient for arbitrary natural language.

**Workload and hardware:** Inference only, one model at a time, batch 1, input cap 1024 and output cap 256 tokens; FP16 target. Parameter storage alone is about 3.0 GB for 1.5B weights, excluding runtime/cache. CPU fallback: Qwen2.5-0.5B-Instruct and fewer templates, with weaker model-generalization claims. Weeks 1-8: tested generator, two baseline regimes, one model, omission versus supported-recall curves and falsification examples. Complete family/contract controls by weeks 16-20.

**Minimum and checkpoint:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact.

**Extension:** Add a second model family and a small public non-clinical extraction dataset only after its license/field semantics are checked; test unseen schema shapes and naturally missing fields.

**Failure gate:** Reject an algorithmic novelty claim if a direct nullable-schema baseline matches the intervention, or if differences disappear after prompt/token controls. A reproducible negative result remains an empirical thesis only with supervisor agreement.

**First unresolved check:** Check both ExtractBench protocols for the exact factorial; validate decoder contracts in a later pilot. Use authored plain text only; no benchmark PDF inputs.

### T04: Do formula-recognition scores distinguish harmless notation changes from mathematical mistakes?

**Comparison:** Do recognition metrics tolerate harmless LaTeX rewrites while detecting matched-size sign, symbol and attachment errors across renderers?

**Baselines:** Normalized exact match, edit distance, expression-tree comparison and CDM official code; optional pretrained UniMERNet outputs. Symbolic algebra only as a domain-aware diagnostic.

**Primary measurements:** False rejection of equivalent encodings, false acceptance of known errors, per-structure sensitivity, renderer-induced ranking changes.

**Split and controls:** Match benign rewrites and true errors by edit magnitude; keep expression variants together. Declare domains, exclude invalid controls and preserve author splits. Numerical agreement at a few points is not a proof.

**Workload and hardware:** CPU text/tree metrics and PNG/SVG rendering; CDM and optional recognition on T4 batch 1. Proposed 300 expressions x four edits x two renderers, subset first. No recognizer training.

**Minimum and checkpoint:** Week 8: valid fixtures and three metrics. Week 20: strong metric, real prediction pairs and held-out structures.

**Extension:** A small independent human-adjudicated prediction set and useful transcription-selection improvement.

**Failure gate:** No new metric claim if CDM/normalization handles these pairs. Do not manufacture OCR errors from harmless algebraic equivalence.

**First unresolved check:** Check CDM dependencies for PDF intermediates; use PNG/SVG-compatible components or omit them rather than violate the restriction.

### T05: Does splitting deletion requests change what a vision model forgets?

**Comparison:** With the same final forget set and total optimization work, how much does deletion-request fragmentation change forgetting and retained utility beyond ordinary retraining variability?

**Baselines:** Train-from-scratch on retained data; original model; retained-data fine-tuning; gradient ascent with retained-data regularization; SSD official implementation. Include the ordering strategy from B06 if code can be verified, otherwise report that comparator as missing.

**Primary measurements:** Retained test accuracy; forget/retain predictive divergence from retrain distribution; class-conditional error; an attack-validated membership AUC as secondary, not a deletion guarantee; optimizer steps and wall time.

**Split and controls:** Fix the union and distribution of forget IDs before splitting requests. Compare matched total steps and matched examples processed separately. Factor optimizer reset versus carry-over. Use five initial-model seeds and five retrains, held-out validation for tuning; retain all previous-deletion checks after every request.

**Workload and hardware:** Small CNN / Fashion-MNIST on CPU or T4; no pretrained foundation-model training. Core pilot first, then at most 4 methods x 4 fragmentation levels x 5 seeds, with ordering tests on the selected hard condition. Exact runtime and memory unmeasured. By week 8: base model, retrain variability band, two unlearning methods and same-union fragmentation curves. Complete method/order/state controls within 16-20 weeks.

**Minimum and checkpoint:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact.

**Extension:** Second architecture and natural-image dataset, stronger membership attacks, and a mitigation that survives matched-work controls.

**Failure gate:** Reject the novelty claim if B06/B07 already cover the same request-partition/state-controlled experiment, or if observed changes fall inside retrain variability with no consequential utility/privacy effect.

**First unresolved check:** Inspect available HTML/code for B06/B07 sequential settings; run a tiny two-request sanity experiment only in the later pilot phase.

### T06: Patch-sampling uncertainty in blind image-quality rankings

**Comparison:** At equal inference budgets, how often do patch-selection choices change blind-IQA rankings, and can stratified sampling reduce instability without degrading agreement with human ratings?

**Baselines:** Official ARNIQA inference if weight terms permit; a second available blind metric such as BRISQUE; whole-image/resize, random crops, fixed grid and fixed-budget stratified crops. A classical feature-plus-linear regressor is a research-use fallback. Add DPSF/ReLIQS protocols as closest comparisons; disclose unavailable weights.

**Primary measurements:** Spearman/PLCC against human scores; pairwise rank flips across patch seeds; ranking error on pairs separated by human-rating uncertainty; inference calls and latency.

**Split and controls:** Split by pristine source, keep all distortions together. Tune sampling on development sources only; compare equal patch counts and resolutions. Human-rating variance is not automatically a confidence interval: obtain actual rater counts/raw ratings before a significance filter. Synthetic local edits without human ratings are stress tests, not perceptual ground truth.

**Workload and hardware:** Frozen backbones, cached patch scores, one image/batch on T4 or classical CPU features; planned 1000 held-out images x 3 samplers x 3 budgets x 5 sampling seeds, subset first. No IQA-network retraining. By week 8: two baselines, source-disjoint splits and score/rank variability report; finish sampler controls and natural-data extension by week 20.

**Minimum and checkpoint:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact.

**Extension:** Replicate on a second independently licensed authentic-distortion corpus and show a fixed-budget sampler improves human agreement as well as repeatability.

**Failure gate:** Reject a new sampler claim if it duplicates DPSF/ReLIQS; a reliability finding must add human-agreement evidence beyond stable but wrong scores.

**First unresolved check:** Verify weight licenses, inspect existing patch-selection baselines, and confirm raw-rater metadata before uncertainty-based pair filtering.

### T07: When equally accurate person masks cause different pose-estimation errors

**Comparison:** At matched mask overlap, does adding a neighbor's pixels cause more limb/identity errors than removing the same amount of the target mask?

**Baselines:** 2026 PMPose-S/MaskPose with masks; unconditioned ProbPose or small MMPose model; original, eroded and neighbor-inclusion masks at matched overlap.

**Primary measurements:** OKS/AP, wrong-person nearest-joint assignments with ambiguous cases excluded, and presence/visibility error.

**Split and controls:** Split source images, keeping all people/variants together. Hold image, box and weights fixed; match overlap, visible-joint count and crowd density. Tune cleanup on development images only.

**Workload and hardware:** Frozen small models, T4 batch 1, fixed crop resolution; 300 instances x four masks x two models. No SAM tuning/3D reconstruction. Missing conditioned weights blocks the central experiment.

**Minimum and checkpoint:** Week 8: coordinates, mask fixtures and baseline inference. Week 20: paired curves and real-mask transfer.

**Extension:** Another licensed crowded-person set and cleanup preserving identity without suppressing valid keypoints.

**Failure gate:** Reject if prior equal-overlap ablations answer the question or effects vanish with actual predicted masks.

**First unresolved check:** Inspect BBoxMaskPose ablations, weight terms and conditioned T4 memory before commitment.

### T08: Do translation metrics hide one error when another is present?

**Comparison:** When a translation contains two independently verified errors, does a metric detect the added error as reliably as it does in isolation?

**Baselines:** chrF and sentence BLEU via author ACES tooling; COMET and COMET-QE with their individual model terms checked; BERTScore as optional comparator. No paid LLM-as-judge or human gold generated by an LLM.

**Primary measurements:** Pairwise error-detection accuracy, additional-error masking rate, per-phenomenon interaction contrasts and source-stratified bootstrap intervals.

**Split and controls:** Keep four cells in the same source group; control edit distance and location, avoid overlapping errors and cancellation. Do not assume equally sized score drops correspond to equal human severity. Split source families before tuning any score fusion.

**Workload and hardware:** CPU string metrics plus frozen encoder scoring on T4, token-length capped; hundreds of source groups, no translation-model training. CPU-only baseline available. By week 8: valid four-cell set and baseline masking analysis; within 20 weeks add stronger metric versions and a held-out phenomenon family.

**Minimum and checkpoint:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact.

**Extension:** Independently annotated natural multi-error outputs and a second language pair, only if annotation capacity and licenses are confirmed.

**Failure gate:** Reject if prior work already tests the same controlled interactions, or if effects disappear after semantic-validity and edit-overlap controls.

**First unresolved check:** Check recent metric-interaction studies and double-annotate a 20-source composition sample before accepting dataset validity.

### T09: When copy-move forgery detectors mistake repetition for manipulation

**Comparison:** Do nominal false-alarm controls transfer to highly repetitive authentic content at matched image size and tested-match counts?

**Baselines:** SIFT geometry, Ehret a-contrario scoring and Aydin alignment filtering with pretrained R2D2 if reproducible. No forensic-network training.

**Primary measurements:** Authentic-image false-positive rate with source-level intervals; recall at matched false-positive operating points; pixel F1 secondary.

**Split and controls:** Split source sets before calibration; keep variants together. Vary authored texture repetition at fixed size/keypoint count. Declare null assumptions: failure outside them is not a refutation of its theorem.

**Workload and hardware:** CPU SIFT; optional cached descriptors on T4. Core 200 source sets and small texture grid with five calibration resamples. No generated-image detector recycling.

**Minimum and checkpoint:** Week 8: compliant manifest, two baselines and false-alarm curves. Week 20: transfer and strong filtering comparator.

**Extension:** Independent authentic images with verified rights and a transferable preregistered operating-point improvement.

**Failure gate:** No method claim if existing calibration/filtering handles the groups. Small exposure cannot justify extremely rare false-alarm claims.

**First unresolved check:** Locate runnable baseline code, validate authentic-image handling and exclude restricted images from redistribution.

### T10: Does a wake-word detector remain reliable when its listening schedule changes?

**Comparison:** With acoustic weights fixed, how do window hop, state reset and event merging change false activations/hour at matched inference budgets?

**Baselines:** Official Google streaming KWS small convolutional/recurrent models; isolated, sliding-window and stateful scoring; fixed/validation-tuned debounce. CDC/MALEFA are closest methods, not promised full reproductions without weights.

**Primary measurements:** False activation events/hour, recall, delay, duplicate triggers, real-time factor and forward-pass count.

**Split and controls:** Speaker-disjoint splits; validation-only threshold/merging. Match inference work or report a compute curve. Separate real negative speech from synthetic command streams; overlapping windows are not independent negatives.

**Workload and hardware:** Small spectrogram CNN on T4; CPU streaming inference; no speech foundation-model training. Initially ten commands/short negatives, then all permitted test speech. Runtime unmeasured.

**Minimum and checkpoint:** Week 8: baseline/event-count fixtures. Week 20: schedule curves, second architecture and real-speech confirmation.

**Extension:** A second real continuous-speech corpus and a policy improving false activations at matched recall/latency with adequate negative hours.

**Failure gate:** No new contribution if conventional processing removes all differences or earlier schedule studies cover them. Never infer tiny false-alarm rates from minutes of audio.

**First unresolved check:** Check hop/reset/debounce literature, code/weight terms and negative-audio labels before profiling.

## Measurement definitions and validity controls

- **T01:** For each resampled evaluation panel, compare each pair of fixed models using a declared metric. Rank-reversal frequency is the fraction whose sign differs from the disjoint/reference-panel comparison; report ties and reference sampling uncertainty. Jensen-Shannon divergence uses explicit zero handling. The full 100-label distribution is an observed finite panel, not population truth. Count simulations can check interval calibration under known assumptions, not establish human-population coverage.
- **T02:** Use official TrackEval definitions for HOTA, association accuracy (AssA) and IDF1; pin its version before experiments. Identity switches/minute use real elapsed sequence duration. Compare only retained observed frames in the core; report interpolated missing-frame evaluation separately. Identical average retention does not imply identical time gaps.
- **T03:** Unsupported-value rate = unsupported non-null field outputs / absent-field opportunities. Supported-value recall = correctly recovered present fields / present-field opportunities. Also report parse/schema-valid fraction, omitted fields, and abstentions. A model returning null everywhere must fail supported recall. Compare constrained and prompt-only regimes separately; keep serializer/extra-token costs visible.
- **T04:** Measure each metric's ability to distinguish valid display-equivalent transcriptions from verified critical errors using paired accuracy/AUC and effect distributions. Character errors alone are insufficient. Define equivalence conservatively under a stated notation domain; algebraic rearrangements are not automatically valid literal transcriptions. Numerical spot checks cannot prove equivalence. If CDM cannot run without PDF intermediates, exclude it and downgrade the resulting claim rather than claim a complete comparison.
- **T05:** Compare retained accuracy and forget/retain predictive divergence with independently retrained models and their variability band. Use known exposure from scratch. Membership-attack AUC is secondary and does not certify privacy or deletion. Match steps and examples processed as separate analyses where both cannot be identical.
- **T06:** Report SRCC/PLCC with human quality scores, pairwise rank-flip frequency and sampling variance. Stable scores alone do not prove correct perceptual decisions. Count selector overhead in a total-inference-budget comparison, not just the selected patches. Pristine-source families are the split unit.
- **T07:** Report standard keypoint accuracy/OKS and a separately defined nearest-other-person-joint confusion rate, excluding ambiguous matches. Match mask IoU = intersection / union while preserving image/box/weights and stratifying crowding. The model must actually consume the mask; perturbing an unused mask is not an experiment.
- **T08:** Define four cells clean, A, B and A+B with shared source. For a higher-is-better score, interaction I = s(A+B)-s(A)-s(B)+s(clean); report single-error drops alongside I. Nonlinearity alone is not a flaw: human severity, edit validity and cancellation controls are essential. Existing multi-error benchmark coverage precludes claiming that simply adding two errors is new.
- **T09:** Authentic-image false-alarm rate = authentic source images with at least one alarm / authentic source images, at a validation-fixed threshold. Report manipulated-image recall, localization quality and sensitivity to keypoint count. Conditioned calibration transfer is an empirical test, not a refutation of theory outside its assumptions. Two hundred sources cannot support an extremely low false-alarm operating-point claim.
- **T10:** False activations/hour count merged trigger events per actual negative-audio hour. Also report recall, latency and duplicate triggers on positives. Overlapping windows are dependent. Disclose target-word transcript filtering limits, speaker grouping and real versus concatenated speech. Equal forward-pass counts and a compute curve expose scheduling trade-offs.

## Reproducibility and statistical plan

Assign immutable source IDs before generating variants; all variants of an image, expression, record, sentence, video or speaker stay in the same split. Never tune on a test video, original-image family or speaker. Keep detector replicas of the same MOT video together. Use separate development/validation/test groups where scale permits and document uncertainty from only seven underlying MOT videos.

Use five training seeds only when training variability is central (not five cosmetic repeats of deterministic inference). Save explicit perturbation seeds; source-group resampling represents sampling variability and is separate from training-seed uncertainty. Use paired effect sizes and grouped intervals; do not treat patches, frames, windows or synthetic variants as independent subjects. Resampling seven videos cannot establish broad population certainty. With five paired seeds, an exact two-sided signed-rank test cannot attain p < .05 without additional assumptions; do not promise significance by repeating seeds selectively. Declare primary outcome, exclusion rules and practical effect threshold before inspecting test results; mark secondary analyses exploratory.

Record dataset/weight versions, licenses, split manifests, content hashes, code revision, environment lock, hardware, seed list and raw predictions. Pin actual versions only after a runnable baseline; no fabricated environment is supplied here. Save a one-command CPU diagnostic where valid and a resumable T4 configuration. Release no restricted raw images and no personal data. A result failing the hypothesis is useful only if the design, controls and uncertainty make it informative.

## Three-person team and 20-week plan

| Period | Required outcome | Ownership/check |
|---|---|---|
| Weeks 1-2 | Closest-comparison check, licensed slice, baseline smoke run, measured budget; select one thesis | Student A data/baseline; B competitor/protocol; C evaluation/artifacts; cross-review |
| Weeks 3-6 | Reproduce baselines, verify labels/coordinates, freeze source-disjoint split and primary question | Rotate independent checks; preserve raw outputs |
| Weeks 7-8 | Minimum viable paired experiment, uncertainty plots, pre-defence presentation | All explain each baseline and caveat |
| Weeks 9-12 | Confirm core result, strongest comparator, validity and leakage audit | B leads comparator, C independently checks statistics |
| Weeks 13-16 | Required ablations; one stronger extension only if core gates pass | A leads pipeline; B/C replicate key slice |
| Weeks 17-20 | Write thesis, package allowed artifacts, independent rerun and defence preparation | Shared writing with independent evidence checks |
| Weeks 21-24, optional | Buffer for interruptions or advisor-requested replication | No expansion of the central question |

The team should select one direction, not implement ten projects concurrently. If a baseline is not working by week 4, reduce peripheral scope or change candidate while retaining completed artifacts. Do not guarantee a result before data access and measured runtime are established. Publication extensions are subordinate to a rigorous completed undergraduate thesis.


---

<details>
<summary>Superseded snapshot before the 24 October 2026 final-discovery revision; preserved historical evidence</summary>

<!-- SNAPSHOT_START_2026_10_24 -->
# Feasibility and methodology: replacement candidates

**Updated 23 October 2026.** These are proposed protocols, not executed results. Select one project. Seven options have a bounded core; R8 is a gated reserve. Target: 16?20 weeks, with baseline evidence prepared around week 8 and available no later than Month 3.

## Common feasibility contract

CPU/free Colab T4 only; no paid APIs. No training, package installation, model download or dataset ingestion was run in this phase. Proposed batches and case counts are caps to test, not measured performance. Baseline success by Month 3 is mandatory but cannot be guaranteed before a pilot.

First verify data/weight terms and one baseline output; preserve splits and hash manifests; record Python/library/model revisions, precision, device, peak VRAM, failures and repeated latency after warm-up. Use local logging and resumable shards. Profile a tiny batch before scaling. A failed two-week gate means switch to another shortlisted direction.

## Candidate-specific protocols

### R1: When output contracts force unsupported values in small-language-model extraction

- **Data/access:** Author-created synthetic records rendered into plain text, with exact field provenance and deliberate omission; no scraped or personal data. Proposed core: 600 independent records, split 100 development / 100 validation / 400 test, six held-out template families. Publish generated data/code under a chosen permissive license; no existing dataset download is required.
- **Baselines:** Direct free-text extraction; prompt-only JSON; grammar-constrained JSON; required string / required nullable / optional field schemas; evidence-first extraction plus deterministic serializer. Qwen2.5-1.5B-Instruct primary; SmolLM2-1.7B-Instruct second family. A deterministic exact-string extractor is a sanity baseline.
- **Experiment answering the RQ:** Cross present/absent evidence with three schema contracts and two decoding regimes; hold task instructions, field meanings and input fixed. Rotate neutral keys as a control. Pair by underlying record; report whether null simply suppresses all outputs. Evidence spans must genuinely occur and support the field; string presence alone is not sufficient for arbitrary natural language.
- **Endpoints:** Unsupported non-null field rate among absent fields; present-field exact-match recall; supported-field precision; JSON validity separately; generated tokens and latency.
- **Compute and fallback:** Inference only, one model at a time, batch 1, input cap 1024 and output cap 256 tokens; FP16 target. Parameter storage alone is about 3.0 GB for 1.5B weights, excluding runtime/cache. CPU fallback: Qwen2.5-0.5B-Instruct and fewer templates, with weaker model-generalization claims.
- **Minimum deliverable and time:** Weeks 1?8: tested generator, two baseline regimes, one model, omission versus supported-recall curves and falsification examples. Complete family/contract controls by weeks 16?20.
- **Stronger experiment:** Add a second model family and a small public non-clinical extraction dataset only after its license/field semantics are checked; test unseen schema shapes and naturally missing fields.
- **Stop rule:** Reject an algorithmic novelty claim if a direct nullable-schema baseline matches the intervention, or if differences disappear after prompt/token controls. A reproducible negative result remains an empirical thesis only with supervisor agreement.
- **Before implementation:** Audit prior extraction/null benchmarks and run a 30-record pilot later; verify both decoder backends actually enforce identical contracts. No pilot has run.

### R2: Budgeted counterexample search for reliable text-to-SQL evaluation

- **Data/access:** Spider 1.0 public development databases/questions and evaluation scripts; dataset CC BY-SA 4.0 on official task site, code Apache-2.0. Use licensed released predictions if their terms permit; otherwise obtain local outputs from a small model. Start with 100 eligible gold queries plus controlled operator mutations; label these as synthetic query faults, not model error prevalence.
- **Baselines:** Single-database execution; Zhong test-suite evaluation; uniform random row mutation; operator-targeted mutation; SpotIt/VeriEQL on common supported SQL. Existing released outputs or local Qwen2.5-1.5B-Instruct inference are an external-validity extension, not a new parser.
- **Experiment answering the RQ:** Split by database schema, not query. Enforce declared keys and relationships during mutation; document dialect and bag/set semantics. Include equivalent rewrite controls. Treat no witness and SMT timeout as unknown. Never use a bounded solver as an unrestricted equivalence oracle.
- **Endpoints:** Fraction of known non-equivalent mutants witnessed; false rejection of known-equivalent rewrites; time to first witness; timeout/unsupported rates; model-rank changes only on actual released/local predictions.
- **Compute and fallback:** SQLite and mutation scheduling on CPU, with per-pair caps of 1 / 5 / 20 seconds as planned budgets, not measured timings. Core 100 queries x four mutants x three budgets; stop early on witnesses. Small-model inference optional on T4.
- **Minimum deliverable and time:** Weeks 1?8: restricted SQL grammar, mutation generator, equivalent/non-equivalent control suite and budget curves; weeks 9?20 add real parser outputs and verifier comparison.
- **Stronger experiment:** Show that the scheduler predicts or improves verifier scheduling on held-out schemas without sacrificing witness validity; replicate on another licensed SQL benchmark.
- **Stop rule:** Do not retain a method claim unless targeted scheduling beats matched random/test-suite baselines on held-out schemas, or reveals a reproducible coverage/cost trade-off not already reported. If SpotIt cannot run, publication claims must exclude a superiority comparison.
- **Before implementation:** Check SpotIt code/license/dependencies and exact supported grammar; verify a small shared subset before committing to implementation. Compare the newly found CoRE-DB artifact conceptually; its gated data are not a project dependency.

### R3: Does splitting deletion requests change what a vision model forgets?

- **Data/access:** Fashion-MNIST core: MIT-licensed, 60,000 train / 10,000 test, 28x28 grayscale. Use a small CNN trained from scratch so data exposure is known. CIFAR-10 is a stronger extension only after original-image terms and training budget are checked.
- **Baselines:** Train-from-scratch on retained data; original model; retained-data fine-tuning; gradient ascent with retained-data regularization; SSD official implementation. Include the ordering strategy from B06 if code can be verified, otherwise report that comparator as missing.
- **Experiment answering the RQ:** Fix the union and distribution of forget IDs before splitting requests. Compare matched total steps and matched examples processed separately. Factor optimizer reset versus carry-over. Use five initial-model seeds and five retrains, held-out validation for tuning; retain all previous-deletion checks after every request.
- **Endpoints:** Retained test accuracy; forget/retain predictive divergence from retrain distribution; class-conditional error; an attack-validated membership AUC as secondary, not a deletion guarantee; optimizer steps and wall time.
- **Compute and fallback:** Small CNN / Fashion-MNIST on CPU or T4; no pretrained foundation-model training. Core pilot first, then at most 4 methods x 4 fragmentation levels x 5 seeds, with ordering tests on the selected hard condition. Exact runtime and memory unmeasured.
- **Minimum deliverable and time:** By week 8: base model, retrain variability band, two unlearning methods and same-union fragmentation curves. Complete method/order/state controls within 16?20 weeks.
- **Stronger experiment:** Second architecture and natural-image dataset, stronger membership attacks, and a mitigation that survives matched-work controls.
- **Stop rule:** Reject the novelty claim if B06/B07 already cover the same request-partition/state-controlled experiment, or if observed changes fall inside retrain variability with no consequential utility/privacy effect.
- **Before implementation:** Inspect available HTML/code for B06/B07 sequential settings; run a tiny two-request sanity experiment only in the later pilot phase.

### R4: How annotation and mention-matching policies change coreference system rankings

- **Data/access:** LitBank official release: 100 literary works, about 210k tokens, CC BY 4.0. Coreference categories are restricted; evaluate eligible categories consistently. No paid OntoNotes requirement.
- **Baselines:** Official fastcoref FCoref and LingMess inference, plus gold-mention oracle linking controls and controlled span-boundary corruptions. Use UA/CorefUD scorer implementations after version/license inspection.
- **Experiment answering the RQ:** Hold predictions fixed across exact/span-head matching and singleton inclusion policies. Use book-disjoint development/test partitions, freeze conversion rules before final evaluation, and mark head-matching adaptations non-official for LitBank. Do not delete mentions and silently claim an equivalent task.
- **Endpoints:** CoNLL F1 (MUC/B?/CEAF-e average), mention F1, linking scores under gold mentions, rank reversal rate and document-bootstrap intervals.
- **Compute and fallback:** Cached encoder-model predictions on CPU or T4 with token-bounded batches; scoring is CPU-only. No model training in the core. CPU fallback FCoref plus released outputs where permitted; fewer models weakens ranking claims.
- **Minimum deliverable and time:** By week 8: validated format converter, two systems, hand-checked score fixtures and policy effects on held-out books; finish sensitivity and transfer by week 20.
- **Stronger experiment:** A second openly licensed corpus and at least three systems spanning mention representations; show a policy-aware training/evaluation improvement if evidence warrants it.
- **Stop rule:** Reject as a novel method if existing scorer/shared-task work already provides the same crossed-policy analysis; retain only if important reproducible ranking changes and an actionable protocol emerge.
- **Before implementation:** Check scorer policy coverage and fastcoref checkpoint rights; manually validate 20 mention/cluster fixtures before full inference.

### R5: Geometric support versus inlier confidence in homography reliability

- **Data/access:** HPatches full image sequences with ground-truth homographies; official repository links 1.3 GB archive and an MIT repository license. Original sequence citations/rights must also be respected; do not equate repository license with relicensing every upstream image. Procedurally rendered planar textures with exact homographies provide an independently licensed fallback.
- **Baselines:** SIFT matching with RANSAC and OpenCV USAC_MAGSAC; SupeRANSAC if build/terms permit. Inlier ratio, residual quantiles, normalized-DLT condition measures and bootstrap transform spread as reliability baselines.
- **Experiment answering the RQ:** Split by sequence. Factor support area and perturbation while matching inlier count/noise. Keep real matches and synthetic correspondences separate. Preserve identical feature sets across estimators; never use test homography to choose a deployment predictor.
- **Endpoints:** Symmetric transfer error inside/outside support, corner-error AUC at declared pixel thresholds, failure prediction AUROC and reliability curves; latency and number of hypotheses.
- **Compute and fallback:** CPU-first, cached SIFT correspondences; no neural training. Initial 30 sequence pairs x 4 support levels x 5 seeds; expand only after reliability baselines pass fixtures.
- **Minimum deliverable and time:** By week 8: estimator baselines and matched-support error curves; by weeks 16?20: held-out reliability predictor and a second source family.
- **Stronger experiment:** Replicate with a learned matcher and a second licensed real dataset; demonstrate a practical rejection policy that beats numerical-condition and bootstrap baselines.
- **Stop rule:** If a standard condition-number or bootstrap baseline explains the failure completely, do not claim a new method. Retain only an empirically useful protocol with supervisor consent.
- **Before implementation:** Audit geometry uncertainty/conditioning literature more deeply and validate coordinate normalization before building a new predictor.

### R6: Patch-sampling uncertainty in blind image-quality rankings

- **Data/access:** KADID-10k official research download, about 3.1 GB; pristine-source families and human-rating information permit grouped evaluation. Site expressly permits research use but no blanket redistribution license was found; distribute IDs/scripts, not raw images. No new subjective labeling in core.
- **Baselines:** Official ARNIQA inference if weight terms permit; a second available blind metric such as BRISQUE; whole-image/resize, random crops, fixed grid and fixed-budget stratified crops. A classical feature-plus-linear regressor is a research-use fallback.
- **Experiment answering the RQ:** Split by pristine source, keep all distortions together. Tune sampling on development sources only; compare equal patch counts and resolutions. Human-rating variance is not automatically a confidence interval: obtain actual rater counts/raw ratings before a significance filter. Synthetic local edits without human ratings are stress tests, not perceptual ground truth.
- **Endpoints:** Spearman/PLCC against human scores; pairwise rank flips across patch seeds; ranking error on pairs separated by human-rating uncertainty; inference calls and latency.
- **Compute and fallback:** Frozen backbones, cached patch scores, one image/batch on T4 or classical CPU features; planned 1000 held-out images x 3 samplers x 3 budgets x 5 sampling seeds, subset first. No IQA-network retraining.
- **Minimum deliverable and time:** By week 8: two baselines, source-disjoint splits and score/rank variability report; finish sampler controls and natural-data extension by week 20.
- **Stronger experiment:** Replicate on a second independently licensed authentic-distortion corpus and show a fixed-budget sampler improves human agreement as well as repeatability.
- **Stop rule:** No new sampler claim if matched averaging/grid baselines perform equally; no perceptual improvement claim without human-score agreement.
- **Before implementation:** Verify weight licenses, inspect existing patch-selection baselines, and confirm raw-rater metadata before uncertainty-based pair filtering.

### R7: Do translation metrics hide one error when another is present?

- **Data/access:** ACES / Span-ACES official author release, CC BY-NC-SA 4.0; select English-target examples with unambiguous spans and construct only composable, non-overlapping perturbations. Target 200 independent source examples, with 100 double-checked for semantic validity; discard ambiguous combinations. No requirement for fluent Bangla annotation.
- **Baselines:** chrF and sentence BLEU via author ACES tooling; COMET and COMET-QE with their individual model terms checked; BERTScore as optional comparator. No paid LLM-as-judge or human gold generated by an LLM.
- **Experiment answering the RQ:** Keep four cells in the same source group; control edit distance and location, avoid overlapping errors and cancellation. Do not assume equally sized score drops correspond to equal human severity. Split source families before tuning any score fusion.
- **Endpoints:** Pairwise error-detection accuracy, additional-error masking rate, per-phenomenon interaction contrasts and source-stratified bootstrap intervals.
- **Compute and fallback:** CPU string metrics plus frozen encoder scoring on T4, token-length capped; hundreds of source groups, no translation-model training. CPU-only baseline available.
- **Minimum deliverable and time:** By week 8: valid four-cell set and baseline masking analysis; within 20 weeks add stronger metric versions and a held-out phenomenon family.
- **Stronger experiment:** Independently annotated natural multi-error outputs and a second language pair, only if annotation capacity and licenses are confirmed.
- **Stop rule:** Reject if prior work already tests the same controlled interactions, or if effects disappear after semantic-validity and edit-overlap controls.
- **Before implementation:** Check recent metric-interaction studies and double-annotate a 20-source composition sample before accepting dataset validity.

### R8: Does optical-flow confidence remain useful in occluded and corrupted regions?

- **Data/access:** Core fallback: independently authored procedural textures/layered motion with exact flow and occlusion masks, openly licensable by the team. MPI Sintel public training images/flow are the realistic extension; official archive links verified, precise dataset license not verified here. Never infer it from the film license. Natural-data publication claims depend on resolving that access condition.
- **Baselines:** Frozen SEA-RAFT small configuration and RAFT-small; forward?backward consistency; iteration dispersion; U?Flow if runnable weights/terms can be verified. Missing learned-uncertainty comparator must be stated rather than silently omitted.
- **Experiment answering the RQ:** Split by generated scene / Sintel sequence. Pair clean and altered appearances with identical motion, account for resizing vectors and invalid masks, and separate within-domain evaluation from zero-shot claims. Do not interpret synthetic occlusion behavior as real-video generalization.
- **Endpoints:** Endpoint error, area under sparsification-error curve, within-region error-ranking correlation and retained error at fixed coverage; report occluded/non-occluded groups separately.
- **Compute and fallback:** Inference only, batch 1, initially 384x512 generated frames; retain official aspect ratio for real data and resize flow correctly. 100 pairs x 3 appearance settings x 2 backbones planned initially. Profile all-pairs correlation memory before increasing size. CPU Farneback sanity baseline cannot replace neural evidence.
- **Minimum deliverable and time:** By week 8: exact synthetic fixtures and two confidence baselines; retain for a full 20-week thesis only if a licensed real-data test and strong comparator become available.
- **Stronger experiment:** Sequence-disjoint real-video replication, stronger uncertainty method and a region-aware selection policy with valid calibration assumptions.
- **Stop rule:** Do not select if the inaccessible recent paper preempts the design, real-data permissions fail, or required inference cannot fit T4. This is the lowest-priority option, not a validated substitute for a top-three choice.
- **Before implementation:** Resolve the recent trajectory-paper landing-page access through an HTML/source release, verify Sintel terms and benchmark one inference batch later.


## Metric definitions and statistical controls

R1: unsupported-output rate = unsupported non-null predictions on absent fields / absent fields. Always report present-field recall and supported-output precision; returning null everywhere is not success. State zero-denominator handling.

R2: witness yield = eligible non-equivalent pairs with an executed distinguishing database / eligible non-equivalent pairs. Include known-equivalent rewrite controls. Unsupported operators and no witness before timeout mean unknown. Injected mutants do not estimate natural model-error prevalence.

R3: compare unlearned predictions with multiple retained-data retrains, using distributional discrepancy and retained utility. One retrain seed is not an equivalence certificate. Membership AUC needs attack sanity checks and matched nonmembers; failure of one attack does not prove deletion.

R4: CoNLL F1 = mean of MUC, B? and CEAF-e F1 under the declared matching/singleton policy. Add mention F1 and gold-mention linking evaluation. Policy changes may change the task being measured.

R5: symmetric transfer error compares predicted-homography point transfers with true correspondences in both directions. Declare coordinate normalization and measure inside versus outside matched support separately. The planar-scene assumption is part of the contract.

R6: Spearman correlation and Pearson correlation against human scores; any fitted mapping uses development data only. Rank-flip probability is the fraction of repeated patch-sampling comparisons reversing a fixed image pair. Human-rating variance alone is not a confidence interval.

R7: compare error detection for clean versus A with detection for B versus A+B; for higher-is-better metrics the expected inequalities point downward as errors are added. A four-cell interaction is descriptive, not proof of additive human severity. Validate that errors do not overlap or cancel.

R8: endpoint error is Euclidean flow-vector error. Sparsification integrates the retained-error curve's gap from oracle removal; state normalization and integration range. Report within-region coverage/error and sequence-level uncertainty.

Use paired source-group bootstrap intervals: records/template families (R1), schemas (R2), initial-model seeds and forget-set replicates (R3), books (R4), sequences (R5/R8), pristine sources (R6), source sentences/families (R7). Fields, patches, frames and edited variants are not independent replications. Report the group count; few-group intervals remain uncertain.

Use seeds 42, 1337, 2026, 31415 and 99999 where stochastic training/sampling exists. For cached deterministic predictions resample source groups rather than pretending to retrain. Report effect sizes and intervals. With five nonzero independent pairs, the smallest exact two-sided Wilcoxon p is 0.0625; five seeds cannot support a promised p < 0.01. Preregister a small primary comparison set and label exploratory sweeps.

## Schedule for one selected project

| Weeks | Required artifact | Decision |
| --- | --- | --- |
| 1?2 | Verified data/weight terms, closest-method collision check, tiny runnable baseline | Stop if access or feasibility fails |
| 3?4 | Validated fixtures, environment and group-disjoint manifests | Freeze RQ and primary metric |
| 5?6 | Minimal controlled comparison with equal tuning budget | Resolve confounds |
| 7?8 | Baseline predictions and first failure/falsification curves | Prepare proposal evidence |
| 9?12 | Primary finding checked across groups/seeds | Month-3 baseline checkpoint |
| 13?16 | Mechanism/ablation study and strongest feasible competitor | Scope paper to measured evidence |
| 17?18 | Optional transfer experiment after core succeeds | Drop if deadline is threatened |
| 19?20 | Thesis, reproducible artifact and defence rehearsal | No acceptance promise |

For a 16-week deadline, consolidate confirmation/ablation and omit the optional second dataset/model. Preserve the primary comparison. Supervisor approval selects the minimum contribution, including acceptable negative findings, rather than promising improvements.


---

<details>
<summary>Previous critical-audit version ? preserved provenance, superseded for current selection</summary>

# Feasibility and methodology: critical-audit survivor S1

**Date:** 23 October 2026. This is a research plan, not authorization or evidence of model training. One substantially revised empirical option survives: **S1, rare-valid normal coverage versus contamination rejection**. Old topic IDs refer only to the archived 15-topic history. The current planning horizon is 16-20 weeks, with preliminary evidence by week 8 and Month 3 as the latest pre-defence checkpoint. No baseline, archive transfer, installation, or runtime has been reproduced.

## 1. Dataset contract and actual access status

| Dataset | Exact primary route | Approximate size / labels | License / access condition actually checked | Critical limitations |
| --- | --- | --- | --- | --- |
| VisA, mandatory core | [Author repository](https://github.com/amazon-science/spot-diff); [author-listed archive](https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar) | 10,821 images: 9,621 normal, 1,200 anomalous; 12 categories; image labels and anomaly masks. Archive byte size unconfirmed. | README and separate dataset license state CC BY 4.0; public S3 URL exists. A HEAD-only request failed locally with WinError 10013; no archive bytes were read. | No ground-truth semantic normal-mode IDs. Some views contain multiple objects and pose variation. The existence of the URL does not verify a local transfer. |
| MVTec AD, stronger-study extension | [Official provider](https://www.mvtec.com/research-teaching/datasets/mvtec-ad) | 5,354 images, 15 categories; normal training images, image labels, anomaly masks. Archive byte size unconfirmed. | CC BY-NC-SA 4.0 verified on provider page. Current page presents a form; neither form nor download was exercised. | Small category-specific normal-test groups; saturated clean-set aggregate scores. Not paired bright/dark data. |
| MVTec AD 2, optional external stress test | [Official provider](https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2) and [publisher HTML](https://link.springer.com/article/10.1007/s11263-026-02743-0) | More than 8,000 high-resolution images; advanced scenarios and lighting shifts. Storage not measured. | Public description and CC BY-NC-SA terms checked in publisher HTML; some labels are server-held. | Not a core dependency: high-resolution cost and private-label server prevent arbitrary local resplitting. No promise to use it in the undergraduate minimum. |

Do not confuse code licenses with data licenses. Do not rehost MVTec images. Share configurations, split hashes, own annotations, predictions where permitted, and dataset acquisition instructions. Request/verify only the official access route; no mirror is presumed equivalent. Core data access must pass in week 1 before committing to S1. If VisA cannot be secured, this option is blocked; synthetic mock inputs are not an empirical substitute. Dataset sizes in images are source-verified; any GB forecast before archive metadata is available would be invented.

## 2. Executable baseline specification

- **Reference implementation:** [PatchCore author code](https://github.com/amazon-science/patchcore-inspection), Apache-2.0. Use one frozen WideResNet-50-family encoder with declared feature layers and one fixed preprocessing/resolution configuration. Do not train a new backbone.
- **Mandatory selectors:** uniform random selection, approximate-greedy coreset, LOF-based patch filtering as in SoftPatch/SoftPatch+, and [CleanCon author code](https://github.com/jw-chae/cleancon), Apache-2.0. Keep the feature representation, absolute stored-descriptor count, nearest-neighbor scorer, smoothing, and evaluator fixed across the comparable selector experiment. Random and coreset are separate baselines.
- **Implementation boundary:** reference-check each adapted selector on a small saved descriptor set against its author implementation. If a selector is reimplemented, label it an adaptation rather than claiming a paper reproduction. SoftPatch's weighting during inference is separately ablated because it changes the scorer, not just the selected bank.
- **Publication comparator:** MeDS (A17) adds training, distillation, and selection stages. Its full cost is unmeasured and it is not a free CPU substitute. Discuss and, if feasible, reproduce it in the stronger experiment; otherwise narrow claims to fixed-feature selector mechanisms and disclose the omission. EfficientAD is an optional external detector comparator, not a substitute for the density-aware closest baseline.
- **Optional treatment:** a cluster-coverage rescue that adds supported candidates from depleted groups while removing an equal number of other bank entries. It must be compared with ordinary LOF and uniform class/cluster quotas. It is an incremental ablation, not a novel algorithm claim.

No pip installs, checkpoint downloads, commands from repositories, or supplied training scripts were executed during this audit.

## 3. Core experiment and leakage controls

**Initial categories:** VisA Capsules and Macaroni2, motivated by the author's stated variation in pose/location. These are declared starting categories, not known positive results. Keep both if the hypothesis fails. Do not choose categories after seeing treatment improvement.

1. Preserve official split manifests. Within normal training data only, reserve development/calibration images before feature extraction, grouping exact/near duplicates before splitting. Save all original image IDs. Do not use official test images to choose cluster count, thresholds, or augmentation.
2. Define reproducible **feature groups**, not claimed semantic modes. The protocol generator may cluster known-clean nominal development/training descriptors to construct controlled prevalence; selector algorithms receive mixed descriptors without oracle normal/defect/mode labels. Freeze group centroids and group-assignment rules before evaluating test data. Repeat the analysis with an independent grouping rule or backbone; a result that only exists for one clustering is weak evidence.
3. Downsample a designated valid-normal feature group to three preregistered prevalence levels, for example 25%, 10%, and 5% of clean candidate images where counts permit. These values are design choices. State when a group is too small; do not duplicate images to manufacture independent samples. Keep a matched total clean candidate count by replacing removed images from other normal groups without using test images.
4. Independently inject defects at 0% and 5% **final mixed-training image prevalence**. Use separate benchmark anomaly images, remove injected IDs and related duplicates from all evaluation sets, and keep the exact injected set fixed across normal-prevalence comparisons. Integer rounding and the denominator are logged. Pixel-level contaminated-descriptor prevalence is a separate quantity measured from masks; do not equate image and pixel contamination rates.
5. Select a fixed absolute bank size that every regime can support. Three contamination/resampling folds with fixed source identity controls form the initial repeatability study. Three prevalence levels x two contamination levels x four selectors x three folds x two categories gives **144 bank/evaluation configurations** before rescue ablations. Features are extracted once per unique image; selection changes use caches. If this exceeds measured resources, first reduce the optional rescue/second budget, not the mandatory competing selectors.
6. Keep anomaly evaluation membership fixed within paired comparisons; never compare selectors on different test images. Test labels/masks are used only for evaluation. Mode labels, anomaly masks, and clean/noisy membership are hidden from deployable selection methods; oracle masks may appear only in clearly labeled diagnostic upper bounds.
7. Normal-only threshold calibration requires a small known-normal reference set and is therefore an explicit protocol assumption. Report both threshold-free metrics and calibration-dependent false alarms. Do not advertise this as fully label-free deployment. For categories/groups with too few independent normal-test images, show wide uncertainty or omit group inference; do not replace missing units with patches.

**Scope limit:** Artificially changing the frequency of observed real normal groups creates a controlled training distribution, not measured factory prevalence. Results establish behavior within this protocol. A real deployment claim requires acquisition-mode metadata or expert-validated normal variations.

## 4. RQ-to-experiment and falsification map

| Question | Controlled experiment | Primary endpoint | What falsifies the proposed benefit |
| --- | --- | --- | --- |
| RQ1: rarity interaction | Hold contamination, bank size, encoder, scorer, and test IDs fixed; vary normal-group prevalence | Rare-group normal-image false-positive rate with fixed calibration rule; report overall normal FPR | No selector-by-prevalence effect with useful precision, or effects disappearing under independent grouping |
| RQ2: competitor sufficiency | Compare coreset/random/LOF/CleanCon at matched banks and matched regime | Rare-group coverage/false alarms with contamination rejection and defect pixel AP as preservation constraints | Existing LOF/CleanCon already preserve the same frontier; new rule adds no useful evidence |
| RQ3: rescue trade-off | Add supported-group rescue; ablate group quotas and support requirement | Change in rare-group FPR alongside change in pixel AP and contaminated-bank fraction | Gains arise only by admitting defects, disappear versus LOF, or depend on oracle masks |

**Primary null:** After matching the protocol, differences are explained by ordinary density effects/known selectors; no additional useful preservation-localization trade-off is exposed. The alternative is an interpretable and replicated interaction, not a required positive method gain.

**Thesis minimum:** Baseline/configuration verification, frozen manifests, transparent grouping limitations, one complete controlled comparison, paired uncertainty, and a coherent explanation of negative results. An already-reported interaction or a grouping artifact does not become a research contribution by being reproduced. Stop or reframe by week 4 if that is all the evidence supports.

**Publication extension:** Expand to predeclared diverse categories on both datasets, a second feature backbone, multiple bank sizes, independent group definitions, support/coverage ablations, and closest-method comparisons. Make the inference robust to the method used to define groups; otherwise the paper is a benchmark-specific diagnostic. No category or sample size is retrospectively selected for a favorable p-value.

## 5. Metrics, inference, and sample adequacy

- **Rare-normal false-positive rate:** fraction of independent normal images in a declared held-out group whose calibrated image score is flagged. Report numerator/denominator, calibration size, and overall normal FPR alongside it.
- **Coverage:** specify either valid-group image-source representation or a declared feature-space nearest-reference radius. These are distinct measures; neither by itself proves defect-detection quality.
- **Contaminated-bank fraction:** mask-positive selected descriptors / all selected descriptors, with exact feature-grid/mask mapping. Pixel overlap thresholds and interpolation are fixed and sensitivity-tested.
- **Defect preservation:** pixel average precision plus image AUROC, pixel AUROC, and AUPRO with its integration range declared. Grouped macro aggregation and per-category values accompany pooled scores. Patch/pixel observations do not supply independent sample size.
- **Resource endpoints:** actual serialized bank bytes, host RAM, peak GPU memory, preprocessing/feature/selection/scoring time separately. Report both cached and uncached runtime.

Prespecify RQ1's interaction and RQ2's primary contrast; avoid testing every combination as a separate discovery. Use paired bootstrap over original image IDs, retaining all versions together; report 95% intervals and Wilson/binomial intervals for sparse group FPR where appropriate. Report fold-to-fold variation separately. Reusing the same images across folds does not multiply independent sample size. With only two categories, restrict category-level generalization claims. For publication, use more categories and hierarchical/group-aware resampling.

Five exact paired seed observations cannot support a two-sided Wilcoxon p < .01; the earlier blanket rule is withdrawn. Use sufficient independent units, declared multiplicity correction if making multiple inferential claims, effect sizes, and intervals. A wide interval is an inconclusive outcome, not a reason to add transformations as pseudoreplicates. Determine required normal-group sample counts from an interval-width/power calculation in week 2 before choosing the final prevalence levels. The audit has not computed or met that sample requirement.

## 6. Compute estimates with an explicit basis

**Measured runtime: none.** No claim of a two-hour training job or a fixed VRAM footprint is supported. Frozen feature extraction and bounded nearest-neighbor banks make this materially smaller than training a foundation model, but exact cost depends on image resolution, extracted feature grids, and number of comparisons.

Use a batch-one 256-pixel pilot initially. Profile 50 distinct images, cache extraction throughput, peak host/GPU memory, one selector build, and one complete evaluation. Forecast the 144-config study from those measured components, accounting for shared feature extraction; add interruption/retry allowance. Initial GPU planning cap is 20 T4-hours for the core after caching; this is a cap, not an estimated runtime. If the forecast exceeds it, reduce optional components or explicitly reduce the scope before commitment.

For budgeting only, a cache with 500 images x 16 x 16 patches x 256 projected coordinates x 4 bytes is 131,072,000 bytes (125 MiB), excluding IDs, arrays, and framework overhead. A 2,000-descriptor bank at that dimension is 2,048,000 bytes (about 1.95 MiB). These are arithmetic examples, not measured model sizes. Dimension projection is an adaptation that must be fixed across selectors and separately checked against the unprojected representation. Do not materialize full candidate-by-candidate distance matrices; use blocked nearest-neighbor operations and memory-mapped caches.

**No-GPU fallback:** CPU frozen-feature extraction on a declared smaller image set, then blocked CPU nearest-neighbor selection/evaluation. This is the same empirical question at smaller scale, not a toy random-feature substitute. If CPU throughput cannot finish mandatory controls, do not claim guaranteed feasibility; secure free GPU sessions or reject the topic. Cache/checkpoint every independent stage so session loss does not invalidate the protocol.

## 7. Weekly plan for 16-20 weeks

| Week | Deliverable / decision |
| --- | --- |
| 1 | Verify archive transfer/license files, code installation, encoder weights; run a small baseline and resource pilot. No experiment was run during this audit. |
| 2 | Freeze duplicate grouping, split IDs, group definitions; calculate group sample adequacy and forecast runtime/storage. Reject infeasible design. |
| 3 | Verify adapted selectors against author implementations; reproduce one declared reference configuration or explain mismatch. |
| 4 | Conduct closest-work collision check and small controlled rarity/contamination comparison. Stop if contribution is a known result or grouping artifact. |
| 5 | Freeze main protocol, calibration rules, primary endpoints, and analysis code. |
| 6 | Complete first-category baseline factorial study. |
| 7 | Complete second-category study and paired error analysis. |
| 8 | Proposal/pre-defence packet: working baseline, raw predictions, failure curves, uncertainty, and negative results. |
| 9 | Repeat contamination/resampling folds and audit source-ID leakage. |
| 10 | Optional rescue ablation; compare against LOF/quotas rather than naive rejection alone. |
| 11 | Independent group definition / clustering sensitivity. |
| 12 | Write methods and limits; satisfy formal Month-3 checkpoint if scheduled. |
| 13 | Stronger study: more predeclared categories if measured budget allows. |
| 14 | Second backbone / bank-size sensitivity, only if resources permit. |
| 15 | Final grouped inference, independent reproduction from saved configuration, complete failure cases. |
| 16 | Minimum thesis draft and clean reproducibility artifact. |
| 17 | Optional second-dataset completion and nearest-method extension. |
| 18 | Supervisor revisions; reassess publication venue from actual contribution. |
| 19 | Defensive review of novelty, data rights, metrics, and artifact documentation. |
| 20 | Final thesis/defence; submission is optional and acceptance is not a milestone promise. |

## 8. Risk and recovery contract

| Risk | Recovery | When it becomes a stop condition |
| --- | --- | --- |
| Rare groups are arbitrary clusters | Independent grouping rule and explicit diagnostic-only terminology | Result vanishes under reasonable grouping changes or no adequate independent test units |
| Existing LOF already solves the trade-off | Report competitor sufficiency and why aggregate findings were misleading | No new empirical insight remains beyond reproducing the paper |
| Whole-image filtering removes useful normal regions in defective images | Patch-level comparison and oracle diagnostic only | Claimed deployable improvement uses oracle defect masks |
| CleanCon/MeDS replication cost | Reference-check the light fixed-feature comparison; label full MeDS omission | Strongest relevant simple baseline cannot be implemented or compared fairly |
| Data transfer or CPU/GPU bottleneck | Public VisA core; checkpointed extraction; smaller declared pilot | Mandatory study cannot fit measured 4-5 month resources |
| Q1 aspiration distorts scope | Finish a rigorous undergraduate study before venue escalation | Do not keep adding datasets/models to compensate for absent contribution |

After a successful pilot, pin actual library/model/data revisions and preserve source IDs, masks, manifests, descriptor caches, configs, predictions, calibration thresholds, timings, failure logs, and analysis commands. No infrastructure or environment files were changed here.


</details>

<!-- SNAPSHOT_END_2026_10_24 -->
</details>

<!-- SCIENTIFIC_RESET_SNAPSHOT_END -->
</details>
