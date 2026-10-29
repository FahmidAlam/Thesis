# Thesis topic shortlist

**Scientific-contribution reset | 24 October 2026**

Ten ranked research candidates: five substantially strengthened existing directions, four new task families and one reopened SQL direction with a different central question. The previous rankings are superseded. One candidate has **Better supported** evidence for its research path; nine remain **Conditional**. These labels concern checked evidence, not proof of worldwide originality or of an untested algorithm. None has experimental results yet.

The team should choose **one** thesis. Three students have 16-20 core weeks, CPU/free T4, no paid APIs and a working-baseline target before Month-3 pre-defence. No dataset/model downloads, installations, training or inference ran in this phase. Cheap HTML/metadata requests were used. No PDF was opened, downloaded, extracted or analyzed.

Read the independent [student guide](THESIS_TOPICS_SIMPLE_GUIDE.md), [evidence and search record](LITERATURE_EVIDENCE_MATRIX.md), [feasibility plan](FEASIBILITY_AND_METHODOLOGY.md) and [decision audit](THESIS_RESEARCH_AUDIT_AND_DECISIONS.md). The external critique is treated as hypotheses, not authority.

## Contribution standard and ranking

Engineering correctness is **baseline zero**: fix timestamps, implement legal nullable outputs, align labels, honor geometry and evaluate valid human judgments. The thesis starts only if an important limitation remains and the proposed method, decision procedure or controlled scientific explanation survives strong comparisons.

Order reflects contribution defensibility and gap importance first, followed by feasible evidence, supervisor fit, publication development and research ownership. It is a reasoned advisory order, not a measured score; the old 75/100-style precision is retired. Feasibility describes a plausible four-to-five-month implementation, not demonstrated runtime or scientific success. The top three are a provisional discussion group, not a protected choice.

| Rank | ID and topic | Domain | Feasibility | Novelty evidence | Core contribution to test |
|---|---|---|---|---|---|
| 1 | T03: Can extraction confidence survive grammar constraints? | LLM / NLP reliability | Moderate | Better supported | Grammar-aware confidence mechanism and calibrated extraction |
| 2 | N11: Resetting an adapted vision model without mistaking class imbalance for collapse | CV / test-time adaptation | Moderate | Conditional | Prior-aware adaptation reset decision |
| 3 | T07: Choosing person masks that preserve the right person's pose | CV / instance segmentation and pose | Moderate | Conditional | Real-mask selection preserving person identity |
| 4 | T02: Recovering identities after burst frame loss under non-linear motion | CV / video tracking | Moderate | Conditional | Bounded-delay recovery under observation ambiguity |
| 5 | T01: Spending annotation effort where it changes the model-selection decision | NLP / statistical evaluation | High | Conditional | Decision-targeted, bias-aware label allocation |
| 6 | N15: Finding when inferred database rules hide real Text-to-SQL errors | NLP / LLM evaluation / databases | Moderate | Conditional | Witness sensitivity to uncertain inferred specifications |
| 7 | N12: Repairing uncertain table layouts without inventing cell structure | CV / Document AI | Moderate | Conditional | Image-grounded structural repair or deferral |
| 8 | T06: Knowing when to inspect more image patches before judging quality | IP / perceptual image quality | Moderate | Conditional | Human-risk-aware adaptive patch acquisition |
| 9 | N13: Keeping several plausible depths when stereo images are ambiguous | CV / stereo vision and uncertainty | Moderate | Conditional | Component-budget uncertainty representation |
| 10 | N14: Asking the smallest useful question when instructions conflict | NLP / LLM instruction reasoning | Moderate | Conditional | Clarification choice under parse uncertainty |

## Why these recommendations changed

**T03 leads** because grammar-alignment theory and an existing confidence-gating implementation identify a concrete mechanism and a realistic failure boundary. Its contribution is the controlled explanation and a transferable calibrated remedy; a null prompt or generic logit gate alone fails the standard. **N11 is the strongest new alternative:** the checked reset method measures concentration, motivating a controlled distinction between real prior change and model collapse, followed by a decision intervention. **T07 ranks third** because the geometric mechanism can lead to useful real-mask selection, provided conditioned checkpoints and natural-error validation succeed.

T02 moves to fourth because acceleration, adaptive association and survival strategies already exist; correct time handling and generic gap expansion cannot anchor the thesis. T01 moves to fifth because classical statistics and new adaptive-ranking work substantially raise the comparator bar. The other five address different scientific decisions, rather than minor variations of extraction/tracking. The four new families are adaptation state management, table-layout structure, stereo depth representation and instruction-conflict interaction. N15 is explicitly a reconsideration of SQL evaluation, not counted as an untouched new family.

**Better supported** means closest work examined supports a differentiated research question and credible contribution path. **Conditional** means the path is substantive but important exact comparisons remain unresolved. **Weak** means no adequate current contribution; such ideas are excluded rather than padded into ten. Even T03's exact gate originality and improvement are unverified. A failed essential comparison or access gate overrides this order.

## Detailed research dossier

### 1. Can extraction confidence survive grammar constraints?

**Identity:** T03 | Strengthened T03 | LLM / NLP reliability  
**Feasibility:** Moderate | **Novelty status:** Better supported

**Problem:** A syntactically valid value may be unsupported, while grammar masking changes the confidence scores used to accept it.

**Central hypothesis:** After controlling for syntax and field length, pre-mask evidence at value decisions can help distinguish unsupported values and improve selective extraction on unseen schema families.

**Closest competing work:** [C01](LITERATURE_EVIDENCE_MATRIX.md#c01), [C02](LITERATURE_EVIDENCE_MATRIX.md#c02), [C03](LITERATURE_EVIDENCE_MATRIX.md#c03), [D01](LITERATURE_EVIDENCE_MATRIX.md#d01), [D02](LITERATURE_EVIDENCE_MATRIX.md#d02). StructHallu-Drift and both ExtractBench projects study structured reliability/missing values. GAD establishes distribution distortion; Assay already implements field-confidence gating. None of those broad ideas is our invention.

**Specific opportunity and evidence boundary:** The investigated sources motivate testing whether grammar-state-matched pre-mask features add reliable information beyond ordinary field log-probabilities. Assay's README does not establish its internal logit provenance; that is a remaining collision check. Better supported refers to the mechanism and differentiated empirical question, not a certified new gate.

**Proposed contribution:** Instrument a frozen decoder before and after masks. At matched prefixes log legal probability mass Z, entropy, value-token log-probabilities and field boundaries. Fit a small held-out calibrator with and without grammar-state/length controls; accept a field only at a validation-selected risk/coverage operating point. Compare a nullable grammar throughout. The gate is a proposed heuristic, not a theorem.

**Why this exceeds implementation hygiene:** The contribution would be a transferable account of when decoder confidence ceases to reflect evidence, plus a validated remedy. Merely plotting entropy collapse or adding null is insufficient.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** 600 proposed authored non-personal text records with exact present/absent/contradictory evidence, split 100 development /100 calibration /400 test by template family. Six distinct schema families; generated text should be small (target <10 MB, not measured). No external data access needed. Generator/data can receive a permissive license at release. Natural-text extension needs separate licensed access. [Official source](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct).

**Baselines and obtainability:** Required, optional and nullable prompting; prompt-only versus grammar decoding; nullable schema alone; masked/unmasked min and mean field log-probability; temperature/isotonic calibration; evidence-first two-pass extraction. GAD/ASAp is a distribution-alignment comparator where obtainable, not an accuracy oracle. Assay-style aggregation is mandatory.

**Primary and secondary metrics:** Primary: unsupported accepted fields / accepted fields, paired with accepted supported-field recall. Secondary: absent-field invention rate, AURC, calibration, schema validity and measured end-to-end cost.

**Experimental protocol and leakage controls:** Hold evidence and semantic field fixed across contracts; separate syntax tokens from value tokens. Matched-prefix teacher-forced probes isolate local masking; free-running trials measure downstream effects without claiming identical trajectories. Randomized evidence removal controls length. Test on unseen schema families and a second model. A required string grammar cannot legally emit null: use the same nullable union or abstain outside the record with explicit contract status.

**Minimum viable experiment:** Week 8: one model, provenance-checked logits, simple calibrated baselines, held-out schema risk/recall curves and a mechanism ablation. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Two model families, naturally missing fields from a separately licensed non-clinical text source, and improvement at matched utility/cost after syntax and length controls.

**Compute, memory and fallback:** Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct (Apache-2.0 cards previously checked), inference one at a time, batch 1, 1024 input/256 output cap. Weight storage alone about 3-3.4 GB FP16; cache/runtime add memory. Target T4 <=15 GB; no measured peak. CPU 0.5B fallback tests instrumentation but cannot establish 1.5B transfer. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A builds provenance-controlled data; B instruments decoder and reproduces comparators; C develops/calibrates the decision rule and independently audits risk estimates.

**Strongest reviewer objection / main risk:** A conventional nullable gate, or existing code with the same features, may already deliver the full benefit. Z may measure syntax difficulty rather than truth.

**Success criterion:** Held-out risk/coverage improvement beyond the strongest simple calibrator, with evidence-dependence surviving matched syntax and a second schema/model setting. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if features add no useful held-out value, the effect is only deterministic renormalization, or exact prior work already establishes the comparison. Do not rename a basic gate.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** NLP reliability/structured-generation workshop or short paper; Findings-level ambition needs transfer and causal controls. Q1 ambition premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Decoder instrumentation, causal controls and calibration demonstrate technical ownership beyond prompting. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Inspect Assay's scoring internals and current selective structured-generation work; validate logit access and grammar states. Pre-mask Z is not semantic abstention probability; attention is not accepted as a confidence oracle.

**Ranking judgment:** First discussion choice because checked work supplies both a concrete failure mechanism and a demanding comparator. The upgrade is not simply the critique's generic confidence gate.

### 2. Resetting an adapted vision model without mistaking class imbalance for collapse

**Identity:** N11 | New family | CV / test-time adaptation  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** A deployed image classifier can predict mostly one class either because it has collapsed or because that class really dominates the stream. Resetting for the wrong reason discards useful adaptation.

**Central hypothesis:** A reset trigger conditioned on frozen-source predictions and within-class change can distinguish prior shifts from harmful adaptation better than prediction concentration alone.

**Closest competing work:** [D06](LITERATURE_EVIDENCE_MATRIX.md#d06), [D07](LITERATURE_EVIDENCE_MATRIX.md#d07), [D16](LITERATURE_EVIDENCE_MATRIX.md#d16). ASR already chooses when/where to reset and discusses abrupt domain changes. LATTA already addresses partial class imbalance. Resetting, class reweighting and entropy-based monitoring are established.

**Specific opportunity and evidence boundary:** ASR Section 3.3 ties reset to prediction concentration; Appendix A.10 discusses corruption transitions. This motivates an independent factorial test of class-prior change versus parameter-induced collapse. A search did not locate a definitive prior-invariant reset comparison, but absence is not proof and LATTA's full experiments remain unchecked.

**Proposed contribution:** Compare adapted and frozen-source outputs, estimate prior change on a separate rolling buffer, and condition a change detector on predicted classes rather than global diversity alone. The proposed trigger chooses continue, freeze or partial reset. Calibrate thresholds without target test labels; compare with ASR and a simple source/adapted-disagreement trigger.

**Why this exceeds implementation hygiene:** The scientific contribution is an identifiable failure mechanism and a decision procedure that preserves useful adaptation while still detecting true collapse; correcting a reset counter or sweeping intervals is not enough.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** CIFAR-10-C author release: 2.9 GB, 10,000 base test images repeated across corruption/severity conditions; CC BY 4.0 verified by Zenodo metadata API. Construct class-skewed and balanced streams using existing labels only for offline evaluation; IDs remain grouped across variants. No binary download has run. [Official source](https://zenodo.org/records/2535967).

**Baselines and obtainability:** Frozen source; Tent/ETA-style adaptation; periodic RDumb-style reset; ASR; source/adapted disagreement; partial-imbalance-aware LATTA where code and weights permit. Author ASR repository links code; runnable adaptation weights not locally checked.

**Primary and secondary metrics:** Primary: macro accuracy over the full stream at matched adaptation work. Secondary: unnecessary resets during prior-only changes, collapse-detection delay, minority recall, recovery regret, extra forward passes and peak memory.

**Experimental protocol and leakage controls:** Cross balanced/skewed class priors with fixed/changing corruptions and benign/harmful update regimes; include repeated-domain returns. Ground-truth labels score events offline only. Withhold base-image IDs and corruption families from trigger tuning; use five stream seeds. A balanced shadow buffer sampled using true test labels is an oracle control, never the deployable method. Harmful adaptation must occur at reasonable published settings; arbitrary weight damage or deliberately unstable learning rates are diagnostic controls, not evidence of natural collapse.

**Minimum viable experiment:** Week 8: one source model and one adaptation baseline, controlled prior/corruption factorial, ASR-like trigger plus proposed detector. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Full ASR comparator, a second source architecture and held-out corruption/imbalance schedules with matched memory/compute.

**Compute, memory and fallback:** Small or standard CIFAR classifier; adapt only normalization/limited parameters, batch at most 32 initially. Single T4 target <=15 GB, measured fit pending. Frozen source adds inference overhead that must be charged. CPU fallback uses a shorter stream and smaller classifier, with restricted external-validity claims. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A constructs source-disjoint streams; B reproduces adaptation/reset methods; C develops the trigger and audits delay/regret statistics.

**Strongest reviewer objection / main risk:** Existing imbalance-aware adaptation or a simple frozen-source disagreement rule may remove the entire advantage.

**Success criterion:** Fewer harmful resets at matched actual-collapse sensitivity and lower stream error on held-out joint shifts, not merely fewer resets overall. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if ASR/LATTA already implements the same mechanism, if class-prior controls eliminate the effect, or if the method hides collapse by never resetting.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** Test-time adaptation/reliable-vision workshop; a full CV paper needs joint-shift transfer and a useful reset policy. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Controlled online learning, confound identification, stateful algorithms and reproducibility are valuable research evidence. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Check LATTA's full available HTML/code and recent selective-reset baselines; obtain source weights and profile rolling-buffer costs.

**Ranking judgment:** Second because its contribution targets a specific ambiguity in a checked current method, rather than a predictable corruption-accuracy drop. It is not a memory-replay or anomaly-detection revival.

### 3. Choosing person masks that preserve the right person's pose

**Identity:** T07 | Strengthened T07 | CV / instance segmentation and pose  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** A mask with good overall overlap can include a neighbor's limb or remove the target's limb; the two errors need not have the same downstream cost.

**Central hypothesis:** Contact-region contamination predicts identity errors beyond mask IoU, and a conservative pose-aware mask-selection policy can improve target identity without discarding valid limbs.

**Closest competing work:** [C15](LITERATURE_EVIDENCE_MATRIX.md#c15), [C16](LITERATURE_EVIDENCE_MATRIX.md#c16), [D20](LITERATURE_EVIDENCE_MATRIX.md#d20). BMPv2/PMPose already condition pose on masks, refine masks with pose and explicitly address over-segmentation. Its component/visibility ablations are substantial prior work.

**Specific opportunity and evidence boundary:** The differentiated study compares real mask-error patterns matched for overlap, isolates neighbor intrusion from target deletion, and validates a policy against BMPv2 refinement. It does not claim that over-segmentation matters for the first time.

**Proposed contribution:** Start with actual detector/segmenter masks. Create matched contact-boundary perturbations for causal controls. Rank original and conservatively cleaned candidates using predicted joint support and neighbor contamination; allow unchanged-mask selection when pruning is uncertain. Ground-truth neighbor masks are oracle ablations, not inference inputs.

**Why this exceeds implementation hygiene:** The contribution must connect a controlled mechanism to improved held-out pose/identity decisions on real masks. A higher correlation than IoU or uniform erosion alone is insufficient.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** COCO 2017 validation: 5,000 images, approximately 1 GB plus person masks/keypoints/boxes. Annotation CC BY 4.0 and separate image rights; official dynamic terms body remains unretrieved in this environment. Plan 300 crowded instances from image-disjoint groups; no data downloaded. OCHuman extension requires a separate license/annotation check. [Official source](https://cocodataset.org/#termsofuse).

**Baselines and obtainability:** Original predicted masks, no-mask pose, equal-area erosion, neighbor-box subtraction, BMPv2 mask refinement and PMPose. Official BMP releases/ProbPose code routes checked previously; conditioned checkpoint rights and T4 fit remain gates.

**Primary and secondary metrics:** Primary: target-person pose OKS/AP and neighbor-joint confusion at matched retained-keypoint recall. Secondary: mask IoU, visible/occluded-joint accuracy, performance by person size, runtime and pruning harm.

**Experimental protocol and leakage controls:** Keep image, target box and pose weights fixed; group all people/variants by source image. Tune on development images only. Match overlap, crowd density and visible joints. Confirm synthetic intrusion patterns resemble real errors; do not claim identical distributions. Exclude ambiguous joint ownership under a declared rule.

**Minimum viable experiment:** Week 8: conditioned inference and actual mask failures, matched-overlap fixtures, one simple policy and held-out pose/identity results. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Second segmenter and crowd dataset, real-mask-only confirmation, comparison with full BMPv2 at matched cost and evidence the policy does not erase legitimate overlap.

**Compute, memory and fallback:** Frozen small conditioned pose model, T4 batch 1 at fixed crop resolution; 300 instances x up to 4 masks. No SAM/pose fine-tuning or 3D reconstruction. CPU can validate coordinates and run reduced inference; an unconditioned CPU model cannot substitute for the central experiment. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A handles masks/coordinates and real-error validation; B runs pose/refinement baselines; C develops the selector and checks paired identity/recall trade-offs.

**Strongest reviewer objection / main risk:** Simple box subtraction may delete valid target anatomy, and BMPv2 refinement may already dominate.

**Success criterion:** Real-mask pose/identity improvement beyond generic pruning and BMP refinement on held-out images at matched recall, supported by a matched-IoU causal analysis. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if gains occur only with oracle neighbor masks or synthetic perturbations, or if conditioned weights cannot be obtained/run.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** Pose/segmentation CV workshops; a full vision paper needs real-crowd transfer and a strong refinement comparator. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Geometry, coordinate auditing, causal controls and responsible use of ground-truth oracles demonstrate depth. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Verify conditioned checkpoints/licenses, actual mask error distribution and image-use terms before commitment.

**Ranking judgment:** Third for a clear geometric mechanism and potential actionable intervention. Real-mask validity and conditioned-model access keep it Conditional.

### 4. Recovering identities after burst frame loss under non-linear motion

**Identity:** T02 | Strengthened T02 | CV / video tracking  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** Even correctly timestamped trackers can face several plausible identities after a long observation gap, especially during turns or camera motion.

**Central hypothesis:** The value of briefly delaying ambiguous identity commitment depends on pre-gap motion uncertainty and association competition, beyond gap length or elapsed-time scaling.

**Closest competing work:** [C10](LITERATURE_EVIDENCE_MATRIX.md#c10), [C11](LITERATURE_EVIDENCE_MATRIX.md#c11), [D03](LITERATURE_EVIDENCE_MATRIX.md#d03), [D04](LITERATURE_EVIDENCE_MATRIX.md#d04). SORT-LFR includes acceleration, feature-prior association and covariance threshold tuning. OC-SORT repairs observation gaps; Sentinel manages per-track uncertainty/survival. Fixed-lag and multiple-hypothesis association are classical, not our invention.

**Specific opportunity and evidence boundary:** The proposed contribution is a bounded-delay decision rule and controlled observability study under matched burst/regular observation schedules. Generic gate widening and velocity decay from Gemini are not enough against those comparators.

**Proposed contribution:** After baseline time/covariance/expiry correctness, fit a lightweight rule deciding immediate association versus a fixed small recovery buffer. Keep at most a few candidate associations for 1-3 subsequent observations and score trajectory consistency; compare with fixed-delay multi-hypothesis and immediate policies. No learned motion backbone required.

**Why this exceeds implementation hygiene:** A useful contribution must identify when extra observations resolve identity ambiguity and improve the identity/latency trade-off on unseen videos, not simply fix delta-t handling or rediscover non-linear motion.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** MOT17 official 5.5 GB full archive; 9.7 MB labels archive, cached detections/IDs. CC BY-NC-SA 3.0 plus sequence terms. Seven underlying training videos, not 21 independent scenes despite detector replicas. Archive routes checked; no binary download. Offline training evaluation, not closed-server submission. [Official source](https://motchallenge.net/data/MOT17/).

**Baselines and obtainability:** Timestamp-aware SORT, ByteTrack and OC-SORT; acceleration/constant-acceleration filter; SORT-LFR where code permits; fixed-lag recovery; Sentinel-style confidence/survival controls. Do not compare only naive unit-step SORT.

**Primary and secondary metrics:** Primary: AssA/IDF1 at a declared maximum identity-decision delay. Secondary: HOTA, identity switches per real minute, recovery delay, runtime and false reassociations.

**Experimental protocol and leakage controls:** Match retained observations and sequence duration across regular/random/burst schedules. Tune by underlying video, keeping detector replicas together. Offline ground-truth curvature may stratify mechanisms but cannot control the deployed policy. Report camera-motion strata and no-appearance/optional appearance variants. Five schedule seeds; video is the unit of generalization.

**Minimum viable experiment:** Week 8: correct timestamps, two strong baselines, ambiguity/curvature stratification and a fixed-delay comparator. Include a simple ambiguity-conditioned delay rule so the minimum pilot compares a proposed decision with fixed delay. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** A validated adaptive delay rule, strongest low-frame-rate comparator and another licensed video source at matched detection inputs and latency.

**Compute, memory and fallback:** CPU association on cached detections, subset then seven videos with three loss schedules and limited retention levels. Appearance costs require cached T4 features and must be charged. SORT-LFR/Sentinel full-code availability remains untested; no claim of hundreds of runs in minutes. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A constructs loss schedules/time fixtures; B reproduces trackers; C develops recovery decisions and audits sequence-level uncertainty.

**Strongest reviewer objection / main risk:** Established recovery strategies may already capture the benefit; few independent videos limit generalization.

**Success criterion:** Better held-out association accuracy at matched delay/work than fixed-lag and acceleration-aware controls, with a reproducible ambiguity mechanism. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if correct timestamp/acceleration handling resolves the failures, if only oracle curvature improves recovery, or if the method just rebrands classical multiple-hypothesis tracking.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** Video-tracking workshop; a full CV paper needs transfer and a defensible latency-aware policy. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** State estimation, association algorithms and causal latency evaluation provide strong technical ownership. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Audit modern recovery code, detector-field compatibility and irregular-time experiments in closest methods.

**Ranking judgment:** Fourth, below the new reset candidate because acceleration and uncertainty-aware recovery overlap is stronger than the critique's verdict implied.

### 5. Spending annotation effort where it changes the model-selection decision

**Identity:** T01 | Strengthened T01 | NLP / statistical evaluation  
**Feasibility:** High | **Novelty status:** Conditional

**Problem:** Uniformly collecting many labels can waste annotation effort, but adapting collection to observed labels can bias the resulting model comparison.

**Central hypothesis:** An allocation rule based on uncertainty in paired model-score differences can reduce reference-label cost at matched selection error, while correcting for adaptive sampling.

**Closest competing work:** [C08](LITERATURE_EVIDENCE_MATRIX.md#c08), [C09](LITERATURE_EVIDENCE_MATRIX.md#c09), [D05](LITERATURE_EVIDENCE_MATRIX.md#d05), [D21](LITERATURE_EVIDENCE_MATRIX.md#d21). ChaosNLI establishes disagreement; Kohli studies training annotation saturation. Zouhar et al. already allocate model-evaluation effort using correlated bandits. Confidence sequences, Neyman allocation and inverse-probability weighting are established statistics.

**Specific opportunity and evidence boundary:** This candidate targets repeated labels per fixed item and the estimand of a paired distributional score difference, rather than a generic new adaptive leaderboard algorithm. Exact overlap with recent allocation/stopping methods remains a decisive check; the newest paper's HTML was unavailable, so only official abstract/author repository were inspected.

**Proposed contribution:** Begin with an exploration budget for every item. Allocate additional labels using estimated variance in unresolved model-pair differences, retaining positive exploration probability. Use logged sampling probabilities and an appropriate existing sequential confidence construction; compare entropy targeting and classical variance allocation. For squared distribution distance, the common unknown sum of squared human probabilities cancels between models, giving a linear paired contrast; this algebra is not claimed novel.

**Why this exceeds implementation hygiene:** The contribution would be a decision-targeted procedure with demonstrated error/cost control under adaptive sampling, not curves showing small panels are noisy.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** ChaosNLI CC BY-NC 4.0: 4,645 items total, 3,113 three-class SNLI/MNLI items for core, 100 labels/item and released model logits. Archive bytes unverified; textual release should avoid model downloads. Counts can simulate random label draws without assuming annotator IDs or chronological order. Local label/logit alignment untested. [Official source](https://github.com/easonnie/ChaosNLI).

**Baselines and obtainability:** Uniform, random, entropy-targeted, Neyman variance allocation, correlated-bandit allocation adapted faithfully where compatible, plug-in versus shrinkage estimators, fixed-budget and valid sequential stopping. Do not apply Miller-Madow blindly as a generic divergence debiaser.

**Primary and secondary metrics:** Primary: labels consumed at matched wrong-winner probability against a declared finite reference. Secondary: paired contrast bias/coverage, top-set recall, unresolved ties and allocation overhead.

**Experimental protocol and leakage controls:** Fix model predictions; group by premise. Hold out item/task/model groups for policy tuning. Reference panels and sampled labels must not be treated as independent if shared; report finite-population and independent simulated-human analyses separately. Alpha-spending/CS assumptions must match the adaptive design; repeatedly checking ordinary bootstrap intervals is invalid.

**Minimum viable experiment:** Week 8: aligned counts/logits, uniform and variance policies, known-distribution simulations demonstrating unbiasedness and coverage before real ranking claims. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Held-out task/models plus an independent multi-rater dataset with checked rights, showing saved labels at the same decision error. No 25% cost result is promised.

**Compute, memory and fallback:** CPU vectorized count simulations/cached predictions, initial 200 item groups then all permitted core items; no model training. Runtime unmeasured. Statistical validity, not hardware, is the main workload bottleneck. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A audits labels/prediction alignment; B reproduces allocation baselines; C owns inference validity and independent simulations.

**Strongest reviewer objection / main risk:** Existing best-arm/annotation algorithms may already solve the estimand; an adaptive policy can overfit the finite 100-rater reference.

**Success criterion:** Lower label cost than uniform and variance baselines at matched actual selection error, with correctly calibrated stopping under the tested assumptions. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if the apparent advantage is estimator bias, reference reuse or optional-stopping error, or a current method answers the same question.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** NLP evaluation/annotation workshop; major NLP venue needs methodological transfer and credible validity. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Sequential inference, estimand design and adaptive data collection are substantive research skills. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Check the full available author code and newest allocation protocols; validate sequential assumptions instead of claiming population truth from 100 labels.

**Ranking judgment:** Fifth: CPU feasibility is strong, but existing adaptive evaluation work and the statistical burden invalidate the former ease-driven #1 recommendation.

### 6. Finding when inferred database rules hide real Text-to-SQL errors

**Identity:** N15 | Reopened R2 with a different central question | NLP / LLM evaluation / databases  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** An evaluator may infer that a column never contains null or never exceeds an observed range, then incorrectly exclude the very database that exposes a model's SQL error.

**Central hypothesis:** Separating declared integrity rules from uncertain mined rules, and tracing which rules suppress a witness, can recover domain-valid errors without admitting unrealistic counterexamples.

**Closest competing work:** [C04](LITERATURE_EVIDENCE_MATRIX.md#c04), [C05](LITERATURE_EVIDENCE_MATRIX.md#c05), [D19](LITERATURE_EVIDENCE_MATRIX.md#d19). SpotIt already produces bounded counterexamples. SpotIt+ mines five constraint types, validates/repairs them with an LLM and leaves strictness configurable. Constraint validation, NULL mutation and changing strictness are not new.

**Specific opportunity and evidence boundary:** The candidate investigates false confidence from uncertain inferred specifications and a systematic witness-sensitivity procedure. SpotIt+ compares strictness variants, so reporting different verdicts alone would be redundant.

**Proposed contribution:** Keep hard PK/FK/type rules fixed. On bounded-equivalent or unknown cases, selectively weaken uncertain rule groups, find minimal rule sets responsible for suppressing a witness, and label verdicts as specification-sensitive. Require witness validity under an independently authored domain oracle; tune a budgeted search order against random/leave-one-rule-out relaxation.

**Why this exceeds implementation hygiene:** The contribution must improve reliable evaluator decisions under uncertain specifications and explain their failure, not invent another counterexample generator. Minimal relaxation/provenance is established formal-methods machinery.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** Author-created relational worlds: proposed 30 schemas, 300 natural-language/gold SQL templates and controlled mutants, plus outputs of two small open models. Hold out schemas and rule families. SQLite files/text target <100 MB, not measured; authored release can be permissive. Spider 1.0 official source has 10,181 questions/200 databases; external redistribution/access terms were not fully reverified, so it is an extension rather than a core dependency. [Official source](https://yale-lily.github.io/spider).

**Baselines and obtainability:** Single-database execution, hard-constraints-only bounded verification, mined-all, SpotIt+-style local-model validation, random relaxation and leave-one-rule-out. Use official SpotIt artifact; no paid validation API. If a faithful essential verifier cannot run, stop the central claim.

**Primary and secondary metrics:** Primary: domain-valid incorrect-query detection at a fixed CPU budget and false accusation rate on equivalent pairs. Secondary: specification-sensitive-verdict precision, witness size, search coverage/timeouts and effect on model comparisons.

**Experimental protocol and leakage controls:** Use bag semantics, duplicates, NULLs and explicit SQL dialect restrictions. Distinguish equivalence within a row bound, timeout/unsupported syntax and global equivalence. A mutant is not assumed incorrect until independently witnessed. Oracle domain rules never enter deployable search. Separate generated faults from genuine model outputs in reporting.

**Minimum viable experiment:** Week 8: 5 schemas, a runnable bounded comparator, known-valid witnesses and a rule-sensitivity search; two small-model SQL output sets when fit permits. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** 30 held-out schema families, actual model errors and a licensed natural benchmark subset, beating configurable SpotIt+ and simple relaxation at equal budget.

**Compute, memory and fallback:** CPU SQLite/solver, initial 3-row/table bound and per-pair timeout; do not copy server-scale 600-second/8GB-per-core settings blindly. Small SQL-model inference sequentially on T4; CPU cached/mutant-only fallback restricts LLM conclusions. Solver memory/runtime unmeasured. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A authors independently checked relational worlds; B reproduces SQL/verifier baselines; C develops search and audits witness validity.

**Strongest reviewer objection / main risk:** The paper already acknowledges over-constraint; the proposal may add only a standard provenance tool or find unrealistic witnesses.

**Success criterion:** Useful errors recovered under independent domain validity, with better cost/false-accusation trade-offs than simple configurable strictness and random relaxation. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if SpotIt+ or a provenance method covers the complete procedure, or gains require weakening true hard rules.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** Semantic-parsing evaluation or database/ML workshop; wider venues need genuine model-output evidence. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Formal semantics, bounded verification, experimental oracles and algorithmic search provide technical depth. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Check artifact license/solver dependencies and specification-debugging literature; validate the independent domain oracle and local-model comparator.

**Ranking judgment:** Sixth: reopening is justified by uncertainty in the evaluator's specification, not by the critique's claim that SQL is inherently impressive.

### 7. Repairing uncertain table layouts without inventing cell structure

**Identity:** N12 | New family | CV / Document AI  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** A table parser can produce a legal grid that assigns values to the wrong merged cells. Automatically repairing every suspicious layout can make a plausible mistake look more trustworthy.

**Central hypothesis:** Ambiguity between feasible cell partitions predicts harmful repairs better than detector confidence alone; using it to repair or defer can improve structural accuracy at matched review effort.

**Closest competing work:** [D08](LITERATURE_EVIDENCE_MATRIX.md#d08), [D09](LITERATURE_EVIDENCE_MATRIX.md#d09), [D18](LITERATURE_EVIDENCE_MATRIX.md#d18), [D20](LITERATURE_EVIDENCE_MATRIX.md#d20). TATR/grid postprocessing, split-and-merge methods and FastTab already reconstruct table layouts. TTA-m quantifies cell uncertainty using augmented-model ensembles. Layout constraints or confidence alone are not novel.

**Specific opportunity and evidence boundary:** The proposed decision is whether a bounded structural correction is supported by the image, not whether valid HTML can be generated. Recent diagnosis-to-correction table work was found as a lead but not fully verified; it is an explicit remaining collision risk.

**Proposed contribution:** Generate a small set of legal rectangular partitions from one frozen parser's row/column/cell scores, with penalties for edits and unsupported separators. Compare always-repair minimum-cost projection with a calibrated accept/repair/defer policy using the margin between plausible partitions and local visual support. Score on known structure, not just validity.

**Why this exceeds implementation hygiene:** The contribution would be controlled evidence about confident wrong repairs and a validated structural decision procedure that reduces them. A standard HTML sanitizer is baseline hygiene.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** PubTabNet PNG/HTML/cell-box data; author README links ajimeno/PubTabNet. HF metadata lists a full 11,244,059,914-byte archive (~11.24 GB), above the preferred 10 GB. Plan 600 document-grouped validation tables plus authored PNG fixtures. Selective access/annotation extraction untested. Author LICENSE says CDLA-Permissive-1.0 annotations with PMC image terms, whereas HF card says CDLA-Sharing-1.0: resolve this discrepancy and honor upstream image terms before redistribution. [Official source](https://github.com/ibm-aur-nlp/PubTabNet).

**Baselines and obtainability:** Frozen Microsoft Table Transformer and standard postprocessing, greedy grid repair, minimum-cost feasible projection, max-score rejection, TTA-m-style ensemble uncertainty, and FastTab if released. TATR official code/checkpoint routes exist; local loading not tested. Multi-model training from TTA-m is not required for the cheap proxy, which must be labelled as such.

**Primary and secondary metrics:** Primary: structural error among automatically accepted/repaired tables at matched table-level coverage. Secondary: GriTS topology, TEDS-Struct, merged-cell exactness, fraction of originally correct tables harmed, solver/inference cost.

**Experimental protocol and leakage controls:** Split by originating article/document ID, not cells; retain blank and spanning cells. Fix parser outputs across policies. Use real parser errors for confirmation; injected split/merge errors are controlled stress tests. Do not infer header truth from mathematical feasibility. No PDF input, output or intermediary.

**Minimum viable experiment:** Week 8: permitted PNG/HTML slice, parser, legal-partition fixtures and always-repair versus confidence-defer curves. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Held-out layouts/styles, real-error comparisons with TTA-m and a second parser, and a policy reducing harmful repairs at equal review budget.

**Compute, memory and fallback:** Frozen DETR-scale parser on T4 batch 1, bounded candidate search on CPU, image-size cap. At most 600 core tables, cache detections. CPU parser inference is slower fallback; missing labels/PNG access blocks the core. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A audits PNG/HTML rights and cell ground truth; B runs parsers/UQ; C develops constrained decisions and independently measures harmful repair.

**Strongest reviewer objection / main risk:** Existing table correction/UQ may cover the decision, or legal candidates may contain no correct layout.

**Success criterion:** Fewer incorrect structural repairs at equal automatic coverage than confidence thresholding and always-repair, with real-image transfer. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if validity improves but correct-cell placement does not, if only synthetic faults improve, or the required data/closest comparator cannot be obtained.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** ICDAR/Document AI workshops; full paper needs natural-error transfer. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Structured optimization, image-grounded constraints and evaluation under abstention show more than an extraction wrapper. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Resolve dataset/card terms and small-slice route, inspect recent table-correction competitors and quantify candidate-set recall.

**Ranking judgment:** Seventh: a substantive structured-output decision, with more access and comparator uncertainty than the leading directions.

### 8. Knowing when to inspect more image patches before judging quality

**Identity:** T06 | Strengthened T06 | IP / perceptual image quality  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** A few image patches may miss a localized defect. Spending the same patch budget everywhere also wastes work on easy quality comparisons.

**Central hypothesis:** A sequential policy targeting uncertainty in human-preference decisions can save computation without increasing confidently wrong quality comparisons on authentic distortions.

**Closest competing work:** [C06](LITERATURE_EVIDENCE_MATRIX.md#c06), [C07](LITERATURE_EVIDENCE_MATRIX.md#c07), [D15](LITERATURE_EVIDENCE_MATRIX.md#d15), [D22](LITERATURE_EVIDENCE_MATRIX.md#d22). DPSF and ReLIQS already select useful patches; ReLIQS is budget-adaptive and now independently verified in CVPR 2026 proceedings. A new fixed-budget patch selector or generic early stopping is insufficient.

**Specific opportunity and evidence boundary:** The proposed contribution couples patch acquisition to calibrated pairwise decision risk and verifies human agreement, not just sampled-score stability. Exact overlap with current adaptive stopping policies is unresolved. ReLIQS Section 4.4 selects top-k patches according to available budget; the proposed additional decision is when a particular human-preference comparison warrants more observations or deferral.

**Proposed contribution:** Cache frozen patch features, use an exploration-plus-distortion/uncertainty acquisition rule, and stop only when a development-calibrated preference decision is sufficiently reliable; otherwise spend more patches or defer. Compare entropy/variance and saliency policies at matched total selector-plus-backbone cost. Never treat a confidence interval for the patch mean as a guarantee about human judgment.

**Why this exceeds implementation hygiene:** An actionable quality-decision policy must improve the cost versus human-error frontier, with demonstrated detection of missed local defects. Stable but perceptually wrong scores are failure.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** LIVE Challenge: 1,162 authentically distorted images with many opinion scores, author site free research access via a form; no form submitted or data downloaded, archive bytes not verified. Original LIVE copyright notice allows reuse with its notice/acknowledgment; preserve all terms. KADID-10k (~3.1 GB, research use) is a controlled global-distortion comparator, not sufficient evidence of localized perceptual failures. Proposed small authored local corruptions are stress tests without new human truth. [Official source](https://www.colorado.edu/lab/live/live-wild-image-quality-challenge-database).

**Baselines and obtainability:** Uniform/grid/random sampling, fixed-budget saliency, DPSF/ReLIQS where obtainable, simple variance stopping, and full-patch frozen ARNIQA-style scoring. Include a no-adaptation calibrated preference baseline.

**Primary and secondary metrics:** Primary: human-preference error versus total patch/selector work and deferral rate. Secondary: SRCC/PLCC, missed-defect strata, calibration, worst-case patch cost and decision stability.

**Experimental protocol and leakage controls:** Group image pairs by source images to prevent pair leakage; split pristine families in KADID. Use actual rating uncertainty/rater counts for ambiguous-pair exclusions. Predefine authentic-local-defect strata with blinded checks; do not label all LIVE images spatially localized. Keep added-corruption tests separate from human-rated conclusions.

**Minimum viable experiment:** Week 8: licensed authentic slice, uniform/saliency baselines, validated human-pair labels and a simple sequential policy. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** A second human-rated corpus with checked rights and a held-out distortion family, beating ReLIQS-style fixed and adaptive-budget comparisons.

**Compute, memory and fallback:** Frozen features, T4 batch 1; core at most 600 authentic images, limited patch budgets. CPU BRISQUE-style fallback tests acquisition logic but cannot replace a missing strong neural comparator. Actual runtime and weight terms untested. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A validates authentic distortions/ratings; B reproduces IQA/saliency baselines; C develops stopping and audits human-risk/cost curves.

**Strongest reviewer objection / main risk:** Existing budget-adaptive methods may already dominate; full-image human scores may not support decisive close-pair labels.

**Success criterion:** Lower measured work at matched human-preference error on held-out authentic images, including difficult local-defect strata. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if savings only preserve an incorrect full-patch model decision, if authentic access fails, or benefit disappears against modern selectors.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** QoMEX/image-quality workshop; stronger perceptual journal study requires independent human-rated transfer. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Sequential decisions, perceptual validation and careful compute accounting support a substantive IP research profile. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Obtain LIVE access without assuming form completion; inspect current adaptive stopping, patch-score weight rights and raw rater metadata.

**Ranking judgment:** Eighth: scientifically stronger than the old repeatability audit, but rated-data access and powerful adaptive competitors remain material risks.

### 9. Keeping several plausible depths when stereo images are ambiguous

**Identity:** N13 | New family | CV / stereo vision and uncertainty  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** Repeated texture or depth boundaries can support separated depth hypotheses. A single wide interval includes implausible depths, while choosing one narrow answer may hide the ambiguity.

**Central hypothesis:** A small, calibrated union of disparity intervals can represent useful ambiguity more compactly than a single interval without sacrificing observed coverage.

**Closest competing work:** [D12](LITERATURE_EVIDENCE_MATRIX.md#d12), [D13](LITERATURE_EVIDENCE_MATRIX.md#d13), [D17](LITERATURE_EVIDENCE_MATRIX.md#d17). Existing stereo UQ estimates full disparity distributions and uncertainty; possibility-theory intervals already start with alpha-cut sets and take their extrema. Preserving disjoint alpha cuts or predicting multiple modes alone is not new.

**Specific opportunity and evidence boundary:** Investigate the cost of constraining the number of reported depth components while calibrating scene-level error and preserving boundary ambiguity. Generic highest-density sets are a required baseline; whether this creates enough stereo-specific contribution remains conditional.

**Proposed contribution:** From a fixed cost volume, compare one interval, unrestricted score-threshold sets, and at most K intervals. Develop a dynamic-programming or greedy budgeted cover minimizing set size with a component penalty; calibrate held-out risk using independent scene groups and allow deferral when the representation budget is inadequate. Standard interval-cover algorithms are not claimed invented.

**Why this exceeds implementation hygiene:** The contribution must produce a useful coverage/representation-cost trade-off and reveal when compact representations lose physical ambiguity, not merely show that repeated texture is difficult.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** ETH3D official stereo benchmark: a reported 27 low-resolution training pairs (release-manifest count still needs current verification) with disparity/validity labels for a scene-grouped core. Official indexed license is CC BY-NC-SA 4.0. The dataset page repeatedly timed out and direct HTTPS failed in this environment; binary access/bytes remain unverified. Plan a <1 GB selected-pair cap, not a measured archive size. Authored stereo scenes can test implementation but cannot replace real-data confirmation. [Official source](https://www.eth3d.net/datasets#low-res-two-view-training-data).

**Baselines and obtainability:** CPU SGM/census-style cost volume; learned frozen stereo only if cost-volume access and rights permit; variance intervals, possibility-theory alpha cuts and their extrema, top-k/highest-density sets, and a generic calibrated-set baseline.

**Primary and secondary metrics:** Primary: empirical ground-truth disparity coverage versus set cardinality and number of components. Secondary: scene-tail coverage, boundary/repetition strata, depth-selection downstream error, invalid-pixel deferral and runtime.

**Experimental protocol and leakage controls:** Group pixels by underlying capture/location, not merely pair ID; several pairs may share a scene. Calibration/test scene groups are disjoint. Use only pixels with released valid depth; do not score unlabelled occluded regions as failures. Synthetic ambiguity is separate mechanism evidence. No pixel-IID confidence guarantee from millions of dependent pixels; with at most 27 released pairs and fewer independent scene groups, report coarse uncertainty and limited transfer.

**Minimum viable experiment:** Week 8: permitted real slice, CPU cost-volume baseline, interval/set comparisons and component-budget algorithm on held-out scenes. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Another independently licensed stereo dataset and frozen learned cost volumes, showing a useful scene-calibrated representation frontier.

**Compute, memory and fallback:** CPU cost volumes at reduced verified resolution, bounded disparity range and scene-at-a-time processing. Optional T4 inference batch 1; no SceneFlow training. Resolution/disparity caps change the task and must be controlled. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A audits rectification/valid depth and scene grouping; B reproduces uncertainty methods; C develops component-budget selection and scene-level evaluation.

**Strongest reviewer objection / main risk:** The proposal may be generic set compression applied to stereo, and insufficient real scenes can undermine calibration.

**Success criterion:** Smaller reported sets or fewer components at matched held-out coverage than direct alpha cuts/HPD baselines, with meaningful behavior at depth discontinuities. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if existing interval/set methods already achieve the frontier, if benefits require unlabelled occlusion truth, or if real-data access remains unavailable.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** Stereo/uncertainty CV workshop; a full paper needs independent scene transfer and stronger methodological evidence. Q1 unsupported at this stage. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Cost-volume geometry, structured algorithms and dependence-aware calibration provide technical research skills. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Resolve actual ETH3D download access/size and check prediction-set compression literature before treating the algorithm as differentiated.

**Ranking judgment:** Ninth: a distinct estimator/representation problem, but more overlap and access uncertainty than the other CV candidates.

### 10. Asking the smallest useful question when instructions conflict

**Identity:** N14 | New family | NLP / LLM instruction reasoning  
**Feasibility:** Moderate | **Novelty status:** Conditional

**Problem:** A model can silently ignore incompatible requirements or ask for clarification when the request is already consistent. A solver can also confidently analyze a mistranslation of the user's intent.

**Central hypothesis:** A clarification policy that accounts for alternative parses and minimal conflicting requirement sets can reduce unresolved conflicts with fewer unnecessary questions.

**Closest competing work:** [D10](LITERATURE_EVIDENCE_MATRIX.md#d10), [D11](LITERATURE_EVIDENCE_MATRIX.md#d11). ConInstruct already evaluates conflicts and prompting for clarification, including false alarms on consistent instructions. Minimal-core-guided neuro-symbolic repair already localizes inconsistent formalizations. Conflict detection, an unsat core or 'please clarify' prompting is not new.

**Specific opportunity and evidence boundary:** The differentiated target is the utility/cost of the clarification chosen under parsing uncertainty, rather than repairing any unsatisfiable program or detecting conflict alone. Existing clarification/constraint-diagnosis methods could still preempt this scope.

**Proposed contribution:** Use a restricted, explicitly documented constraint language for counts, allowed words, order and formatting. Generate several candidate parses; compute minimal conflict/repair sets with an ordinary solver. Choose a question that separates the remaining interpretations or competing repairs, and defer when the source cannot be faithfully parsed. Evaluate against an independent scripted intent oracle.

**Why this exceeds implementation hygiene:** A useful contribution is a validated decision procedure connecting parse uncertainty, user-question cost and correct final execution. It must beat a deterministic parser/solver on genuinely variable language, not just wrap one in chat.

**Research questions:** (1) Does the stated mechanism remain after strong baseline controls? (2) Does the proposed decision/intervention improve the primary outcome against the named simpler alternatives? (3) Does it transfer to the held-out conditions below without test tuning?

**Data and access:** Proposed 600 authored instructions: satisfiable, intrinsically conflicting and ambiguously worded cases, with canonical constraints, acceptable clarification answers and paraphrase families. Target text <10 MB, not measured; authored license chosen at release. ConInstruct's official code/data route exists; external data license not audited, so no redistribution is assumed. [Official source](https://github.com/NLPCode/ConInstruct).

**Baselines and obtainability:** Direct clarification prompt; deterministic DSL parser/solver; single-parse minimal unsat core; generic self-refinement; typed/core repair following Sarkar; random question and greedy uncertainty/information-gain choices. Use small local models only.

**Primary and secondary metrics:** Primary: correctly resolved/executed intent per total clarification turns. Secondary: unnecessary questions on satisfiable cases, wrong-constraint deletion, parse faithfulness, unresolved conflicts and solver/model cost.

**Experimental protocol and leakage controls:** Hold out paraphrase/template families and constraint combinations. Keep a consistent variant of every conflict. No oracle constraints in the model input except the declared schema; an oracle parser is an upper bound only. Distinguish minimal-by-inclusion cores from minimum-cardinality cores, which cost more. Scripted user responses establish controlled efficacy, not real user satisfaction.

**Minimum viable experiment:** Week 8: verified oracle/generator, small-model parsing, single-core and direct-prompt baselines, initial multi-parse question policy. This is a test of the central hypothesis, not merely a model-loading demonstration.

**Stronger extension:** Blinded human checks of language/intent and an independently licensed natural instruction set, at matched interaction budget.

**Compute, memory and fallback:** CPU SAT/constraint solver; Qwen2.5-1.5B or SmolLM2-1.7B inference on T4 sequentially, cap candidate parses at 3. CPU small-model fallback reduces language coverage. No paid judge or user study is presumed approved/performed. All runtime/memory claims remain estimates or workload caps until a measured pilot. No free-Colab availability guarantee is assumed.

**Timeline and team:** Weeks 1-2 establish exact competitor/access/implementation gates; weeks 3-6 reproduce baselines and freeze controls; weeks 7-8 produce the minimum comparison; weeks 9-12 confirm/ablate; weeks 13-16 test essential transfer; weeks 17-20 write and reproduce. A authors independently validated intents/paraphrases; B implements solver/parsing comparators; C develops clarification decisions and measures interaction trade-offs.

**Strongest reviewer objection / main risk:** The method may duplicate existing clarification planning, or its success may depend on an unrealistically easy formal grammar.

**Success criterion:** Better intent resolution at the same question budget than prompting and single-core diagnosis, without excessive clarification on consistent instructions; transfer to held-out paraphrases. Predeclare a practical effect threshold and allowed cost increase on development data; do not invent a target improvement from an unrun experiment.

**Falsification and stop:** Stop if a simple grammar parser solves the language cases, if improvements rely on oracle parses, or if existing minimal-question diagnosis covers the full policy.

**What a negative result can establish:** Test whether the stated failure persists and whether the proposed remedy adds value. A well-controlled failure can delimit the method's applicability, but baseline hygiene or an inconclusive pilot alone is not the promised scientific contribution. If no substantive result remains, switch candidate rather than inflate the title.

**Publication development:** NLP reasoning/interactive-language workshop; a full paper needs natural-language and interaction validation. Q1 premature. Prospective venue fit only; no current call, acceptance or authoritative journal database/category/year quartile is verified. A new heuristic is not proof of publishability.

**Graduate-school research value:** Semantic parsing, formal reasoning, decision design and rigorous intent oracles offer meaningful technical ownership. This describes demonstrable skills, not any promise of admission, funding or scholarships.

**Unresolved checks:** Audit minimal-question/constraint-diagnosis work and recent core-repair methods; independently verify authored ambiguities and avoid claiming broad natural-language safety.

**Ranking judgment:** Tenth: a meaningful interactive decision problem, with substantial natural-language validity and prior-method risks; it is not accepted as a new generic chatbot.

## Selection gates

Do not choose solely by rank. In the first two weeks require an obtainable essential comparator, rights-cleared data slice, measured CPU/T4 profile and confirmation that the contribution survives the nearest methods. At week 4, stop if only an ordinary implementation correction remains. By week 8, retain a working baseline and a pilot testing the contribution. Use [the methodology plan](FEASIBILITY_AND_METHODOLOGY.md) for statistical assumptions, independent units and the three-person coordination contract.


---

<details>
<summary>Superseded snapshot before the scientific-contribution reset of 24 October 2026; preserved history</summary>

<!-- SCIENTIFIC_RESET_SNAPSHOT_START -->
# Thesis topic shortlist

**Current decision: 24 October 2026.** Ten distinct candidate plans: six new directions and four substantially narrowed R-series replacements. All have **Conditional** novelty evidence. They are defensible questions for gated pilots, not ten established novel algorithms or publication-ready proposals. No experiment, model run or dataset download has been completed. These plans are for one thesis selected by a three-person team.

Read [the simple guide](THESIS_TOPICS_SIMPLE_GUIDE.md) first, [methods and data](FEASIBILITY_AND_METHODOLOGY.md) for implementation, and [the evidence matrix](LITERATURE_EVIDENCE_MATRIX.md) for competing work. Original topics, anomaly-memory S1, flood mapping and protein AI remain excluded. New directions change the task and scientific question; they do not rename those proposals.

## Weighted ranking

Scores are explicitly provisional advisor judgments, not measurements or probabilities. Contribution defensibility C /30, gap importance and evidence G /20, feasibility F /20, supervisor fit A /10, publication-development potential P /10, graduate-research value V /10. Total = C+G+F+A+P+V. Scores already include weights. A score cannot override a failed literature, access or baseline gate. All have unresolved comparisons; none merits Stronger evidence yet. No Weak topic is included just to reach ten.

| Rank | Candidate | Origin | Domain | Feasibility | C/G/F/A/P/V | Total |
|---|---|---|---|---|---|---|
| 1 | T01: Can a small panel of human labels change which language model looks best? | New | NLP / evaluation statistics | High | 18/16/19/9/5/8 | 75/100 |
| 2 | T02: Tracking through burst frame loss at the same average frame rate | New | CV / video systems | High | 18/16/18/10/5/7 | 74/100 |
| 3 | T03: When output contracts force unsupported values in small-language-model extraction | Revised R1 | LLM / NLP | High | 16/16/18/10/4/8 | 72/100 |
| 4 | T04: Do formula-recognition scores distinguish harmless notation changes from mathematical mistakes? | New | CV + NLP / mathematical image processing | Moderate | 17/15/17/10/4/8 | 71/100 |
| 5 | T05: Does splitting deletion requests change what a vision model forgets? | Revised R3 | CV / machine unlearning | High | 15/16/16/10/5/8 | 70/100 |
| 6 | T06: Patch-sampling uncertainty in blind image-quality rankings | Revised R6 | Image Processing / perceptual evaluation | Moderate | 14/15/17/10/4/8 | 68/100 |
| 7 | T07: When equally accurate person masks cause different pose-estimation errors | New | CV / crowded-scene perception | Moderate | 15/16/15/10/4/8 | 68/100 |
| 8 | T08: Do translation metrics hide one error when another is present? | Retained R7, narrowed | NLP / machine-translation evaluation | High | 13/15/17/10/4/8 | 67/100 |
| 9 | T09: When copy-move forgery detectors mistake repetition for manipulation | New | Image Processing / image forensics | Moderate | 13/15/16/10/4/8 | 66/100 |
| 10 | T10: Does a wake-word detector remain reliable when its listening schedule changes? | New | NLP / speech and embedded inference | Moderate | 13/14/16/9/5/8 | 65/100 |

## Why these three lead provisionally

T01 isolates evaluation-label sampling while holding predictions fixed; checked training-budget work provides a concrete comparison rather than an invented unsolved problem. Its main unresolved issue is earlier fixed-reference ranking statistics. T02 has an identifiable physical failure mechanism and cached-detection experiment that can separate frame-loss pattern from timestamp bugs; low-frame-rate tracking remains a strong competitor. T03 has an unusually clean causal intervention with exact source facts, but its contribution score is lower because StructHallu-Drift and both ExtractBench projects directly threaten broad extraction novelty.

These lead the other seven on a combination of explicit estimands, interpretable falsification and accessible baseline routes. They are not proven more novel. T04/T07 require difficult strong-comparator and data/weight checks; T05's mechanism is closer to established path dependence; T06/T08/T09/T10 face stronger overlap or validity limits. T06 wins the 68-point tie through a simpler existing-image-quality pipeline; the tie is not a meaningful measured distinction. The supervisor may choose any candidate whose evidence gate survives.

## Detailed candidate briefs

### 1. Can a small panel of human labels change which language model looks best?

**Candidate:** T01 | **Origin:** New | **Domain:** NLP / evaluation statistics | **Feasibility:** High | **Novelty evidence:** Conditional

**Research question:** With predictions fixed, how does reference-panel size affect model rankings under distribution-based language-inference metrics?

**Possible contribution:** Paired reference-panel resampling, model-rank uncertainty intervals and a validation-tested annotation stopping rule. Bootstrap and soft labels are not new inventions.

**Closest work and gap:** [C08](LITERATURE_EVIDENCE_MATRIX.md#c08), [C09](LITERATURE_EVIDENCE_MATRIX.md#c09). ChaosNLI establishes disagreement. Kohli varies training-annotation counts and tests held-out annotators. Our estimand fixes predictions and changes only evaluation-panel size to study pairwise model rankings; earlier finite-reference ranking analyses remain a final check.

**Why it matters:** Reference-label sampling may change benchmark winners independently of model capability.

**Data and rights:** ChaosNLI official JSONL and released logits, CC BY-NC 4.0. There are 4,645 items total, including 3,113 three-class SNLI/MNLI items for core. The repository links BERT/RoBERTa/XLNet/BART/ALBERT/DistilBERT predictions. Archive bytes unverified; textual counts/logits avoid model downloads. Annotator identities are not assumed available. [Official source](https://github.com/easonnie/ChaosNLI). 4,645 labeled items; core 3,113; archive bytes not verified. Official label/logit links and CC BY-NC 4.0 checked; local access and alignment untested.

**Baselines:** Majority accuracy, cross-entropy, soft Brier and Jensen-Shannon divergence; raw counts versus Dirichlet smoothing. The released 100-label panel is a finite reference, not population truth.

**Metrics:** Pairwise model-rank reversal probability, Kendall agreement, interval width and coverage on controlled count simulations.

**Protocol and leakage controls:** Split by premise group. Sample disjoint count panels without replacement; repeat with replacement as sensitivity. Separate item and label-count resampling. Fit smoothing/stopping only on development groups; no demographic or persistent-annotator assumptions.

**Compute and fallback:** CPU vectorized NumPy/SciPy on cached predictions; panel sizes 3/5/10/20/50 and 200 resamples proposed. Profile a small slice first. Fresh encoder inference on T4 optional. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: audited label/logit alignment and rank curves. Week 20: held-out-model/task and estimator checks. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** A second licensed multi-rater task and a stopping policy meeting a declared ranking-confidence target.

**Strongest reviewer objection:** Finite-label uncertainty is established statistics; the NLP findings may already be in held-out-panel work.

**Falsification / stop condition:** No new contribution if prior fixed-prediction panel studies answer the comparison or realistic rankings stay stable without a useful uncertainty consequence.

**Useful negative result:** Stable rankings would bound when small panels suffice, provided intervals and reference-panel limitations are reported. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective NLP evaluation/annotation paper; external-task replication needed. Q1 ambition premature; no quartile verified. NLP evaluation workshops or an annotation-focused short paper; Findings-level ambition needs independent-task replication. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Independent measurement design, uncertainty analysis and reproducible artifacts on CPU. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Verify item/logit ordering and distinguish model-ranking uncertainty from Kohli's held-out-annotator analysis.

### 2. Tracking through burst frame loss at the same average frame rate

**Candidate:** T02 | **Origin:** New | **Domain:** CV / video systems | **Feasibility:** High | **Novelty evidence:** Conditional

**Research question:** Does clustered frame loss hurt identity tracking more than regular thinning at equal retention after timestamp and track-expiry controls?

**Possible contribution:** A matched-retention protocol and time-aware association/reset baseline separating lost evidence from unit-time bugs.

**Closest work and gap:** [C10](LITERATURE_EVIDENCE_MATRIX.md#c10), [C11](LITERATURE_EVIDENCE_MATRIX.md#c11). SORT-LFR handles low-rate tracking; OC-SORT addresses motion-error accumulation. The proposed distinction is uniform versus burst loss at matched duration/count, with correct elapsed-time baselines. Irregular-sampling competitors remain a final check.

**Why it matters:** Average frame rate can conceal long processing/transmission gaps that break identities.

**Data and rights:** MOT17 official archive: 5.5 GB full data and 9.7 MB labels archive; public boxes, IDs and detections. CC BY-NC-SA 3.0 plus upstream sequence terms. Server submissions are closed; offline training evaluation is possible. Twenty-one detector-sequences represent seven underlying training videos, not independent scenes. Links/terms checked, downloads untested. [Official source](https://motchallenge.net/data/MOT17/). Full archive 5.5 GB; label archive 9.7 MB. Official archive/terms checked; downloads untested. Seven underlying training videos, despite 21 detector-sequence variants.

**Baselines:** SORT, OC-SORT and ByteTrack association using identical detections; elapsed-time covariance and expiration controls; SORT-LFR if code available. No detector training.

**Metrics:** HOTA/AssA, IDF1, switches/minute, recovery delay in original time and retained detection coverage.

**Protocol and leakage controls:** Match regular/random/burst retention and duration. Keep detector replicas together in video splits. Five loss schedules per condition; unit-step versus time-aware controls. Score observed frames first; interpolation is a separate experiment.

**Compute and fallback:** CPU association/TrackEval on cached detections. Initial one video, then seven videos x three retention levels x three schedules x five seeds x three trackers. Runtime unmeasured; T4 embeddings optional. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: time fixtures, two trackers and curves. Week 20: strongest comparator, recovery and transfer controls. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Another licensed dataset or irregular capture, with a policy transferring without per-video tuning.

**Strongest reviewer objection:** Ordinary delta-time and expiry corrections may remove all differences.

**Falsification / stop condition:** No method claim if correctly timestamped standard trackers or SORT-LFR experiments explain the result.

**Useful negative result:** If timestamp-aware standard trackers remove the effect, publish reproducible controls and a bounded benchmark correction rather than a new tracker claim. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective CV/video evaluation paper; transfer and consequential identity findings required. Q1 ambition premature. Video understanding/CV evaluation workshops; a full vision paper requires transfer and a defensible method or consequential finding. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Filtering, geometry and reproducible systems measurement with a CPU core. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Audit irregular-time coverage in closest methods and confirm public detection fields.

### 3. When output contracts force unsupported values in small-language-model extraction

**Candidate:** T03 | **Origin:** Revised R1 | **Domain:** LLM / NLP | **Feasibility:** High | **Novelty evidence:** Conditional

**Research question:** Does requiring a value for a field with absent evidence increase unsupported extraction, independently of key wording and constrained decoding?

**Possible contribution:** A paired causal benchmark separating evidence availability, schema requiredness and decoder masking; an evidence-first extractor that emits source spans before deterministic schema serialization. The contribution is the controlled diagnosis and measured trade-off, not nullable JSON or a two-pass prompt.

**Closest work and gap:** [B01](LITERATURE_EVIDENCE_MATRIX.md#b01), [B02](LITERATURE_EVIDENCE_MATRIX.md#b02), [C01](LITERATURE_EVIDENCE_MATRIX.md#c01), [C02](LITERATURE_EVIDENCE_MATRIX.md#c02), [C03](LITERATURE_EVIDENCE_MATRIX.md#c03). StructHallu-Drift studies schema drift and semantic hallucinations. Both ExtractBench projects already score missing/invented values; one explicitly uses nulls and evidence. The remaining proposed question is a paired requiredness x evidence x decoder intervention with input facts fixed. It is not a new null policy, taxonomy or extraction benchmark.

**Why it matters:** Syntactically valid records can feed unsupported values into downstream software; separating these errors from parser failures makes model comparisons useful.

**Data and rights:** Author-created synthetic records rendered into plain text, with exact field provenance and deliberate omission; no scraped or personal data. Proposed core: 600 independent records, split 100 development / 100 validation / 400 test, six held-out template families. Publish generated data/code under a chosen permissive license; no existing dataset download is required. [Official source](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct). 600 proposed authored records; no existing data access required. Qwen2.5-1.5B-Instruct and SmolLM2-1.7B-Instruct cards identify Apache-2.0 models. Weights and decoding libraries not installed or tested.

**Baselines:** Direct free-text extraction; prompt-only JSON; grammar-constrained JSON; required string / required nullable / optional field schemas; evidence-first extraction plus deterministic serializer. Qwen2.5-1.5B-Instruct primary; SmolLM2-1.7B-Instruct second family. A deterministic exact-string extractor is a sanity baseline.

**Metrics:** Unsupported non-null field rate among absent fields; present-field exact-match recall; supported-field precision; JSON validity separately; generated tokens and latency.

**Protocol and leakage controls:** Cross present/absent evidence with three schema contracts and two decoding regimes; hold task instructions, field meanings and input fixed. Rotate neutral keys as a control. Pair by underlying record; report whether null simply suppresses all outputs. Evidence spans must genuinely occur and support the field; string presence alone is not sufficient for arbitrary natural language.

**Compute and fallback:** Inference only, one model at a time, batch 1, input cap 1024 and output cap 256 tokens; FP16 target. Parameter storage alone is about 3.0 GB for 1.5B weights, excluding runtime/cache. CPU fallback: Qwen2.5-0.5B-Instruct and fewer templates, with weaker model-generalization claims. Weeks 1-8: tested generator, two baseline regimes, one model, omission versus supported-recall curves and falsification examples. Complete family/contract controls by weeks 16-20. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Add a second model family and a small public non-clinical extraction dataset only after its license/field semantics are checked; test unseen schema shapes and naturally missing fields.

**Strongest reviewer objection:** This may reduce to the familiar instruction to return null, or to general format-tax effects.

**Falsification / stop condition:** Reject an algorithmic novelty claim if a direct nullable-schema baseline matches the intervention, or if differences disappear after prompt/token controls. A reproducible negative result remains an empirical thesis only with supervisor agreement.

**Useful negative result:** A simple nullable-field baseline winning would quantify when schema design suffices; do not market the serializer as a novel algorithm. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective empirical contribution; workshop or short-paper ambition. Findings/major NLP venues require a transferable mechanism and natural-data replication; no current submission or quartile verified. Structured-generation/NLP reliability workshops; Findings requires natural-data replication and a transferable mechanism. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Demonstrates factorial experiments, exact ground truth, local inference and causal confound analysis; weaker if presented as prompt engineering. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Check both ExtractBench protocols for the exact factorial; validate decoder contracts in a later pilot. Use authored plain text only; no benchmark PDF inputs.

### 4. Do formula-recognition scores distinguish harmless notation changes from mathematical mistakes?

**Candidate:** T04 | **Origin:** New | **Domain:** CV + NLP / mathematical image processing | **Feasibility:** Moderate | **Novelty evidence:** Conditional

**Research question:** Do recognition metrics tolerate harmless LaTeX rewrites while detecting matched-size sign, symbol and attachment errors across renderers?

**Possible contribution:** A controlled equivalence-versus-error suite and sensitivity report; no new image-level metric is presumed.

**Closest work and gap:** [C12](LITERATURE_EVIDENCE_MATRIX.md#c12), [C13](LITERATURE_EVIDENCE_MATRIX.md#c13), [C14](LITERATURE_EVIDENCE_MATRIX.md#c14). CDM already matches rendered characters to handle LaTeX variability; 2026 image-reward work uses visual similarity. The proposed narrower audit crosses rendering variation with known structure-changing edits. Algebraically equal but visually different expressions are not automatically valid transcriptions.

**Why it matters:** A similar-looking formula can be mathematically wrong; a correct alternative encoding can be unfairly penalized.

**Data and rights:** MathWriting official InkML/normalized LaTeX: 2.9 GB full archive, 1.5 MB excerpt. Data CC BY-NC-SA 4.0 with stated Wikipedia formula terms. Rasterize ink to PNG and add authored expressions/known mutations. No PDF inputs, outputs or rendering intermediates. Author split retained; released writer IDs are not assumed available. [Official source](https://github.com/google-research/google-research/tree/master/mathwriting). 2.9 GB archive; 1.5 MB excerpt; pen strokes and formula labels. Official README/license checked, download untested. NC/SA and upstream Wikipedia formula conditions apply.

**Baselines:** Normalized exact match, edit distance, expression-tree comparison and CDM official code; optional pretrained UniMERNet outputs. Symbolic algebra only as a domain-aware diagnostic.

**Metrics:** False rejection of equivalent encodings, false acceptance of known errors, per-structure sensitivity, renderer-induced ranking changes.

**Protocol and leakage controls:** Match benign rewrites and true errors by edit magnitude; keep expression variants together. Declare domains, exclude invalid controls and preserve author splits. Numerical agreement at a few points is not a proof.

**Compute and fallback:** CPU text/tree metrics and PNG/SVG rendering; CDM and optional recognition on T4 batch 1. Proposed 300 expressions x four edits x two renderers, subset first. No recognizer training. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: valid fixtures and three metrics. Week 20: strong metric, real prediction pairs and held-out structures. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** A small independent human-adjudicated prediction set and useful transcription-selection improvement.

**Strongest reviewer objection:** CDM may already solve the intended distinction; rendering artifacts may be irrelevant in practice.

**Falsification / stop condition:** No new metric claim if CDM/normalization handles these pairs. Do not manufacture OCR errors from harmless algebraic equivalence.

**Useful negative result:** If CDM already handles all valid pairs, document metric agreement and retire the new-metric claim; a thesis needs additional independent empirical value. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective pattern-recognition/Document AI evaluation study; external predictions and strong metrics required. Q1 ambition premature. Document analysis/recognition workshops or ICDAR-related research; future call and acceptance fit not verified. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Image measurement, language structure and exact oracles without large-model training. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Check CDM dependencies for PDF intermediates; use PNG/SVG-compatible components or omit them rather than violate the restriction.

### 5. Does splitting deletion requests change what a vision model forgets?

**Candidate:** T05 | **Origin:** Revised R3 | **Domain:** CV / machine unlearning | **Feasibility:** High | **Novelty evidence:** Conditional

**Research question:** With the same final forget set and total optimization work, how much does deletion-request fragmentation change forgetting and retained utility beyond ordinary retraining variability?

**Possible contribution:** A matched-union, matched-work protocol comparing one request with 2 / 5 / 10 disjoint requests and different request orders; evaluate discrepancy relative to a distribution of retrained models, rather than treating a single retrain seed as exact truth.

**Closest work and gap:** [B06](LITERATURE_EVIDENCE_MATRIX.md#b06), [B07](LITERATURE_EVIDENCE_MATRIX.md#b07), [B08](LITERATURE_EVIDENCE_MATRIX.md#b08). B06 establishes sample-order path dependence and B07 broad evaluation. The narrower question crosses request fragmentation with optimizer-state handling at fixed forgotten union and work, against retrain variability. Prior sequential-setting coverage remains unresolved; ordering sensitivity itself is not novel.

**Why it matters:** A deletion system should not look successful merely because requests were batched favorably or compared with a lucky retrain.

**Data and rights:** Fashion-MNIST core: MIT-licensed, 60,000 train / 10,000 test, 28x28 grayscale. Use a small CNN trained from scratch so data exposure is known. CIFAR-10 is a stronger extension only after original-image terms and training budget are checked. [Official source](https://github.com/zalandoresearch/fashion-mnist). 60,000 training / 10,000 test grayscale 28x28 images; approximately 29.45 MiB compressed dataset estimate. MIT release checked; local ingestion untested.

**Baselines:** Train-from-scratch on retained data; original model; retained-data fine-tuning; gradient ascent with retained-data regularization; SSD official implementation. Include the ordering strategy from B06 if code can be verified, otherwise report that comparator as missing.

**Metrics:** Retained test accuracy; forget/retain predictive divergence from retrain distribution; class-conditional error; an attack-validated membership AUC as secondary, not a deletion guarantee; optimizer steps and wall time.

**Protocol and leakage controls:** Fix the union and distribution of forget IDs before splitting requests. Compare matched total steps and matched examples processed separately. Factor optimizer reset versus carry-over. Use five initial-model seeds and five retrains, held-out validation for tuning; retain all previous-deletion checks after every request.

**Compute and fallback:** Small CNN / Fashion-MNIST on CPU or T4; no pretrained foundation-model training. Core pilot first, then at most 4 methods x 4 fragmentation levels x 5 seeds, with ordering tests on the selected hard condition. Exact runtime and memory unmeasured. By week 8: base model, retrain variability band, two unlearning methods and same-union fragmentation curves. Complete method/order/state controls within 16-20 weeks. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Second architecture and natural-image dataset, stronger membership attacks, and a mitigation that survives matched-work controls.

**Strongest reviewer objection:** Fragmentation may be an unsurprising restatement of optimizer path dependence already studied in B06.

**Falsification / stop condition:** Reject the novelty claim if B06/B07 already cover the same request-partition/state-controlled experiment, or if observed changes fall inside retrain variability with no consequential utility/privacy effect.

**Useful negative result:** Effects inside retraining variability would constrain claims about fragmentation; provide matched-work artifacts without asserting certified deletion. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective empirical protocol, not certified forgetting or a privacy theorem. Workshop-level realistic ambition; stronger paper needs a reproducible failure mechanism across datasets. Machine unlearning/reliable-ML workshops; full ML publication requires evidence beyond established optimization dependence. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Teaches retraining controls, distributional comparisons and privacy-evaluation limits; valuable for trustworthy-ML research when supported by code and negative controls. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Inspect available HTML/code for B06/B07 sequential settings; run a tiny two-request sanity experiment only in the later pilot phase.

### 6. Patch-sampling uncertainty in blind image-quality rankings

**Candidate:** T06 | **Origin:** Revised R6 | **Domain:** Image Processing / perceptual evaluation | **Feasibility:** Moderate | **Novelty evidence:** Conditional

**Research question:** At equal inference budgets, how often do patch-selection choices change blind-IQA rankings, and can stratified sampling reduce instability without degrading agreement with human ratings?

**Possible contribution:** A fixed-backbone comparison of random, spatially stratified and distortion-prior patch sampling, with uncertainty-aware pairwise ranking. The proposed contribution is reproducible ranking stability under a budget, not another local-distortion network.

**Closest work and gap:** [B13](LITERATURE_EVIDENCE_MATRIX.md#b13), [B14](LITERATURE_EVIDENCE_MATRIX.md#b14), [C06](LITERATURE_EVIDENCE_MATRIX.md#c06), [C07](LITERATURE_EVIDENCE_MATRIX.md#c07). DPSF already selects distorted patches; ReLIQS Section 4.4 and supplemental 5.1 explicitly study compute-adaptive selection. The narrowed question is fixed-model pairwise decision instability across patch seeds relative to human-rating uncertainty at equal total compute. Sampling efficiency alone is preempted.

**Why it matters:** An image-quality model used to select a restoration/compression result should not change its choice because a different crop was sampled.

**Data and rights:** KADID-10k official research download, about 3.1 GB; pristine-source families and human-rating information permit grouped evaluation. Site expressly permits research use but no blanket redistribution license was found; distribute IDs/scripts, not raw images. No new subjective labeling in core. [Official source](https://database.mmsp-kn.de/kadid-10k-database.html). Approximately 3.1 GB; 81 pristine sources, 10,125 distortions, 30 ratings/image. Site allows research, not verified unrestricted redistribution. Raw rating availability linked, not ingested.

**Baselines:** Official ARNIQA inference if weight terms permit; a second available blind metric such as BRISQUE; whole-image/resize, random crops, fixed grid and fixed-budget stratified crops. A classical feature-plus-linear regressor is a research-use fallback. Add DPSF/ReLIQS protocols as closest comparisons; disclose unavailable weights.

**Metrics:** Spearman/PLCC against human scores; pairwise rank flips across patch seeds; ranking error on pairs separated by human-rating uncertainty; inference calls and latency.

**Protocol and leakage controls:** Split by pristine source, keep all distortions together. Tune sampling on development sources only; compare equal patch counts and resolutions. Human-rating variance is not automatically a confidence interval: obtain actual rater counts/raw ratings before a significance filter. Synthetic local edits without human ratings are stress tests, not perceptual ground truth.

**Compute and fallback:** Frozen backbones, cached patch scores, one image/batch on T4 or classical CPU features; planned 1000 held-out images x 3 samplers x 3 budgets x 5 sampling seeds, subset first. No IQA-network retraining. By week 8: two baselines, source-disjoint splits and score/rank variability report; finish sampler controls and natural-data extension by week 20. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Replicate on a second independently licensed authentic-distortion corpus and show a fixed-budget sampler improves human agreement as well as repeatability.

**Strongest reviewer objection:** Stable predictions may be consistently wrong; multi-crop averaging and distorted-patch selection are longstanding techniques.

**Falsification / stop condition:** Reject a new sampler claim if it duplicates DPSF/ReLIQS; a reliability finding must add human-agreement evidence beyond stable but wrong scores.

**Useful negative result:** Unstable but human-equivalent rankings, or stable but incorrect rankings, distinguish repeatability from perceptual validity. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective evaluation study; QoMEX or an image-quality workshop is a plausible fit, not verified future availability. Full paper needs genuine generalization and a useful budget?accuracy trade-off. QoMEX/image-quality research workshops; future call not checked. A journal study needs human-agreement transfer. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Demonstrates perceptual measurement, hierarchical data splits and variance analysis; strongest with open scoring artifacts and careful human-label interpretation. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Verify weight licenses, inspect existing patch-selection baselines, and confirm raw-rater metadata before uncertainty-based pair filtering.

### 7. When equally accurate person masks cause different pose-estimation errors

**Candidate:** T07 | **Origin:** New | **Domain:** CV / crowded-scene perception | **Feasibility:** Moderate | **Novelty evidence:** Conditional

**Research question:** At matched mask overlap, does adding a neighbor's pixels cause more limb/identity errors than removing the same amount of the target mask?

**Possible contribution:** A paired mask-error benchmark separating overlap from location and identity intrusion, plus a conservative cleanup comparator.

**Closest work and gap:** [C15](LITERATURE_EVIDENCE_MATRIX.md#c15), [C16](LITERATURE_EVIDENCE_MATRIX.md#c16). ProbPose models presence; BBoxMaskPose v2 combines mask conditioning/refinement and discusses over-segmentation. The proposed experiment matches aggregate overlap while varying whose pixels are wrong. Existing ablation coverage remains unresolved.

**Why it matters:** Equal mask-quality scores can conceal errors attaching another person's limbs.

**Data and rights:** COCO 2017 validation images, person keypoints, boxes and masks: 5,000 images, approximately 1 GB plus annotations. Annotation CC BY 4.0; individual Flickr-image rights remain separate. Optional CropCOCO card: about 4.11k examples, GPL-3.0 card with inherited image rights. Routes checked; no data downloaded. [Official source](https://cocodataset.org/#termsofuse). 5,000 validation images, approximately 1 GB plus annotations. Annotation CC BY 4.0 and separate image rights must be respected; dynamic official terms body was not retrieved in this phase. No image download. Optional CropCOCO card GPL-3.0 does not erase upstream rights.

**Baselines:** 2026 PMPose-S/MaskPose with masks; unconditioned ProbPose or small MMPose model; original, eroded and neighbor-inclusion masks at matched overlap.

**Metrics:** OKS/AP, wrong-person nearest-joint assignments with ambiguous cases excluded, and presence/visibility error.

**Protocol and leakage controls:** Split source images, keeping all people/variants together. Hold image, box and weights fixed; match overlap, visible-joint count and crowd density. Tune cleanup on development images only.

**Compute and fallback:** Frozen small models, T4 batch 1, fixed crop resolution; 300 instances x four masks x two models. No SAM tuning/3D reconstruction. Missing conditioned weights blocks the central experiment. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: coordinates, mask fixtures and baseline inference. Week 20: paired curves and real-mask transfer. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Another licensed crowded-person set and cleanup preserving identity without suppressing valid keypoints.

**Strongest reviewer objection:** Existing conditioned models may already address the errors; synthetic effects may not transfer.

**Falsification / stop condition:** Reject if prior equal-overlap ablations answer the question or effects vanish with actual predicted masks.

**Useful negative result:** No difference after matched-overlap controls would restrict the proposed mechanism; release permitted perturbation scripts rather than claim an improved pose model. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective controlled CV study; current conditioned comparator and real-mask transfer required. Q1 ambition premature. Human-pose/CV workshops; a full paper needs real predicted masks and a strong conditioned comparator. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Segmentation-to-pose error analysis and coordinate control without clinical labels. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Inspect BBoxMaskPose ablations, weight terms and conditioned T4 memory before commitment.

### 8. Do translation metrics hide one error when another is present?

**Candidate:** T08 | **Origin:** Retained R7, narrowed | **Domain:** NLP / machine-translation evaluation | **Feasibility:** High | **Novelty evidence:** Conditional

**Research question:** When a translation contains two independently verified errors, does a metric detect the added error as reliably as it does in isolation?

**Possible contribution:** A four-cell contrastive protocol (clean, error A, error B, A+B) measuring error masking, plus a validation-only fusion baseline if complementary sensitivities exist. Focus on compositional response, not claiming metrics should be additive or inventing another error taxonomy.

**Closest work and gap:** [B11](LITERATURE_EVIDENCE_MATRIX.md#b11), [B12](LITERATURE_EVIDENCE_MATRIX.md#b12). ACES and DEMETR already diagnose many sensitivities; ACES can contain multiple errors. The proposed missing piece is controlled interaction with matched edit positions and lexical overlap. It is not established that existing 2025?2026 work lacks this design. Closest evidence: [B11](LITERATURE_EVIDENCE_MATRIX.md#b11), [B12](LITERATURE_EVIDENCE_MATRIX.md#b12).

**Why it matters:** A metric useful for choosing a translation should not become insensitive to an extra factual or omission error merely because another error is present.

**Data and rights:** ACES / Span-ACES official author release, CC BY-NC-SA 4.0; select English-target examples with unambiguous spans and construct only composable, non-overlapping perturbations. Target 200 independent source examples, with 100 double-checked for semantic validity; discard ambiguous combinations. No requirement for fluent Bangla annotation. [Official source](https://huggingface.co/datasets/nikitam/ACES). About 36.5k rows in the official card; contrastive outputs/error categories. CC BY-NC-SA 4.0 checked. Span labels and composability must be validated before selecting the 200-source core.

**Baselines:** chrF and sentence BLEU via author ACES tooling; COMET and COMET-QE with their individual model terms checked; BERTScore as optional comparator. No paid LLM-as-judge or human gold generated by an LLM.

**Metrics:** Pairwise error-detection accuracy, additional-error masking rate, per-phenomenon interaction contrasts and source-stratified bootstrap intervals.

**Protocol and leakage controls:** Keep four cells in the same source group; control edit distance and location, avoid overlapping errors and cancellation. Do not assume equally sized score drops correspond to equal human severity. Split source families before tuning any score fusion.

**Compute and fallback:** CPU string metrics plus frozen encoder scoring on T4, token-length capped; hundreds of source groups, no translation-model training. CPU-only baseline available. By week 8: valid four-cell set and baseline masking analysis; within 20 weeks add stronger metric versions and a held-out phenomenon family. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: runnable baselines and primary controlled comparison. Weeks 9-20: confirmation, strongest competitor, ablations and artifact. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Independently annotated natural multi-error outputs and a second language pair, only if annotation capacity and licenses are confirmed.

**Strongest reviewer objection:** Synthetic double errors can be unnatural, severity changes can explain apparent interactions, and metric challenge sets are already extensive.

**Falsification / stop condition:** Reject if prior work already tests the same controlled interactions, or if effects disappear after semantic-validity and edit-overlap controls.

**Useful negative result:** No robust interaction after validity controls would show where existing metrics suffice; invalid synthetic pairs are a design failure, not a positive result. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective diagnostic study; WMT metrics-related workshop fit, with future task/call unverified. Major venue needs consequential new findings or a validated metric improvement. WMT metrics-related workshops; future task/call unverified. Full NLP paper needs natural multi-error validation. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Strong evaluation design and linguistic error analysis; less valuable if reduced to a table of metric scores without controlled hypotheses. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Check recent metric-interaction studies and double-annotate a 20-source composition sample before accepting dataset validity.

### 9. When copy-move forgery detectors mistake repetition for manipulation

**Candidate:** T09 | **Origin:** New | **Domain:** Image Processing / image forensics | **Feasibility:** Moderate | **Novelty evidence:** Conditional

**Research question:** Do nominal false-alarm controls transfer to highly repetitive authentic content at matched image size and tested-match counts?

**Possible contribution:** A null-model stress protocol separating natural repetition, search multiplicity and manipulation; calibration-transfer evidence, not invented false-alarm control.

**Closest work and gap:** [C17](LITERATURE_EVIDENCE_MATRIX.md#c17), [C18](LITERATURE_EVIDENCE_MATRIX.md#c18). Ehret already gives a-contrario control; Aydin already filters false matches by alignment. A useful result must establish an actionable transfer boundary, not rediscover repetitive-image false positives.

**Why it matters:** Authentic-image accusations can be hidden by aggregate localization scores.

**Data and rights:** CoMoFoD small category: 200 source sets, 10,400 postprocessed 512x512 images and masks. Official terms: free academic/scientific use, no redistribution, preserve downloaded originals; derived images may be created. Archive bytes unverified; contact-only large category excluded. Authored periodic textures provide separate known-authentic controls. [Official source](https://www.vcl.fer.hr/comofod/). 200 small-category source sets; 10,400 postprocessed 512x512 images. Academic/scientific use, no redistribution, originals must be preserved. Archive bytes and local download untested. Large contact-only category excluded.

**Baselines:** SIFT geometry, Ehret a-contrario scoring and Aydin alignment filtering with pretrained R2D2 if reproducible. No forensic-network training.

**Metrics:** Authentic-image false-positive rate with source-level intervals; recall at matched false-positive operating points; pixel F1 secondary.

**Protocol and leakage controls:** Split source sets before calibration; keep variants together. Vary authored texture repetition at fixed size/keypoint count. Declare null assumptions: failure outside them is not a refutation of its theorem.

**Compute and fallback:** CPU SIFT; optional cached descriptors on T4. Core 200 source sets and small texture grid with five calibration resamples. No generated-image detector recycling. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: compliant manifest, two baselines and false-alarm curves. Week 20: transfer and strong filtering comparator. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** Independent authentic images with verified rights and a transferable preregistered operating-point improvement.

**Strongest reviewer objection:** The outcome may just restate a-contrario assumptions or alignment filtering's purpose.

**Falsification / stop condition:** No method claim if existing calibration/filtering handles the groups. Small exposure cannot justify extremely rare false-alarm claims.

**Useful negative result:** Existing filters succeeding would delimit a useful deployment regime; no rare-event generalization from 200 source sets. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective forensic evaluation study. Q1 ambition unsupported until external replication; no quartile verified. Image-forensics workshops or a pattern-recognition evaluation paper; external authentic-image replication required. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Classical vision, statistical detection and data-rights discipline, with strong negative controls. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Locate runnable baseline code, validate authentic-image handling and exclude restricted images from redistribution.

### 10. Does a wake-word detector remain reliable when its listening schedule changes?

**Candidate:** T10 | **Origin:** New | **Domain:** NLP / speech and embedded inference | **Feasibility:** Moderate | **Novelty evidence:** Conditional

**Research question:** With acoustic weights fixed, how do window hop, state reset and event merging change false activations/hour at matched inference budgets?

**Possible contribution:** An event-level schedule comparison and held-out threshold/merging policy, not a new wake-word model or false-alarm metric.

**Closest work and gap:** [C19](LITERATURE_EVIDENCE_MATRIX.md#c19), [C20](LITERATURE_EVIDENCE_MATRIX.md#c20), [C21](LITERATURE_EVIDENCE_MATRIX.md#c21). Streaming conversion, CDC and MALEFA already address latency and false alarms. The narrower proposed study fixes model weights and isolates inference scheduling/accounting; prior matched-budget hop/reset coverage remains a check.

**Why it matters:** Isolated-command accuracy does not establish reliable continuous listening.

**Data and rights:** Speech Commands v0.02 official card: 105,829 labeled one-second clips, CC BY 4.0; archive bytes unverified. LibriSpeech dev-clean/test-clean real speech: 337/346 MB archives, CC BY 4.0. Remove target-word utterances using transcripts and disclose matching limits. Public routes checked, no audio downloaded. [Official source](https://www.openslr.org/12/). Speech Commands v0.02: 105,829 one-second clips, archive bytes unchecked; LibriSpeech dev-clean/test-clean archives 337/346 MB. Both official cards identify CC BY 4.0. Local audio access/filtering untested.

**Baselines:** Official Google streaming KWS small convolutional/recurrent models; isolated, sliding-window and stateful scoring; fixed/validation-tuned debounce. CDC/MALEFA are closest methods, not promised full reproductions without weights.

**Metrics:** False activation events/hour, recall, delay, duplicate triggers, real-time factor and forward-pass count.

**Protocol and leakage controls:** Speaker-disjoint splits; validation-only threshold/merging. Match inference work or report a compute curve. Separate real negative speech from synthetic command streams; overlapping windows are not independent negatives.

**Compute and fallback:** Small spectrogram CNN on T4; CPU streaming inference; no speech foundation-model training. Initially ten commands/short negatives, then all permitted test speech. Runtime unmeasured. No measured runtime or guaranteed free-Colab availability is claimed. Profile the smallest slice before expanding.

**Minimum viable experiment and timeline:** Week 8: baseline/event-count fixtures. Week 20: schedule curves, second architecture and real-speech confirmation. Use the common 20-week plan; weeks 21-24 are optional buffer, not required additional experiments.

**Stronger publication-oriented extension:** A second real continuous-speech corpus and a policy improving false activations at matched recall/latency with adequate negative hours.

**Strongest reviewer objection:** Standard debounce, state handling or corrected counting may explain every gain.

**Falsification / stop condition:** No new contribution if conventional processing removes all differences or earlier schedule studies cover them. Never infer tiny false-alarm rates from minutes of audio.

**Useful negative result:** Conventional state/debounce handling succeeding would establish the practical baseline and a reproducible evaluation, subject to supervisor approval of thesis depth. An inconclusive pilot alone is not guaranteed adequate thesis depth.

**Publication development:** Prospective speech/embedded evaluation study; supervisor must accept speech within NLP. Q1 ambition premature. Speech/embedded-ML workshops or an Interspeech-related study; supervisor fit and future calls must be checked. No venue acceptance, current call or journal quartile has been established. Q1 ambition remains premature.

**Graduate-school value:** Streaming inference and dependent-event statistics with full technical ownership and no paid services. Value comes from independent protocol design, defensible analysis and technical ownership; no admission or funding outcome is promised.

**Unresolved check before commitment:** Check hop/reset/debounce literature, code/weight terms and negative-audio labels before profiling.


---

<details>
<summary>Superseded snapshot before the 24 October 2026 final-discovery revision; preserved historical evidence</summary>

<!-- SNAPSHOT_START_2026_10_24 -->
# Replacement thesis candidates: comparative research shortlist

**Updated: 23 October 2026.** This phase investigates new directions after the critical audit; it does not reopen the rejected fifteen. **Seven conditional candidates and one explicitly gated reserve** are compared below. None has experimentally demonstrated a contribution yet. ?New? means conceptually different from the workspace's excluded directions, not proven globally novel. The eighth option is not disguised as a validated survivor.

The research question and closest competitors have been investigated for every option. Evidence supports asking these questions; it does not establish that every proposed intervention is new or effective. The provisional contribution level is **N2: a controlled empirical finding/protocol if the proposed experiments succeed**. An N3 methodological claim requires evidence not currently available. Ordinary baseline replication alone is N0/N1.

## Ranking and interpretation

Scores are advisor judgments, not measurements or acceptance probabilities. Weights: contribution/gap defensibility C 30, importance I 20, feasibility F 20, supervisor fit S 10, publication development P 10, research-development value G 10. Novelty uncertainty lowers C/P. A score never overrides a failed access or duplication gate. R8 remains outside the admitted seven despite its score.

| Rank | ID and distinct research problem | Domain | C/I/F/S/P/G | Total | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | R1: When output contracts force unsupported values in small-language-model extraction | LLM / NLP | 18/16/18/10/5/9 | 76 | Conditional candidate |
| 2 | R2: Budgeted counterexample search for reliable text-to-SQL evaluation | NLP / LLM evaluation + program semantics | 17/17/17/10/5/9 | 75 | Conditional candidate |
| 3 | R3: Does splitting deletion requests change what a vision model forgets? | CV / machine unlearning | 16/16/17/10/5/9 | 73 | Conditional candidate |
| 4 | R4: How annotation and mention-matching policies change coreference system rankings | NLP / evaluation reliability | 15/15/18/10/4/9 | 71 | Conditional candidate |
| 5 | R5: Geometric support versus inlier confidence in homography reliability | CV / geometric image processing | 13/15/19/10/4/8 | 69 | Conditional candidate |
| 6 | R6: Patch-sampling uncertainty in blind image-quality rankings | Image Processing / perceptual evaluation | 14/15/17/10/4/8 | 68 | Conditional candidate |
| 7 | R7: Do translation metrics hide one error when another is present? | NLP / machine-translation evaluation | 14/15/17/10/4/8 | 68 | Conditional candidate |
| 8 | R8: Does optical-flow confidence remain useful in occluded and corrupted regions? | CV / motion estimation | 12/15/15/10/3/8 | 63 | Reserve; unresolved gates |

Ties are broken by the narrower required experiment and lower annotation burden. R1 has the clearest explicit author-acknowledged untested design dimension. R2 has executable failure witnesses and a CPU core, but must distinguish itself from both fuzzing and bounded verification. R3 supplies a CV option with known training exposure and retrain controls; request fragmentation must add beyond recent sample-order research. These three have measurable falsification conditions and do not depend on new large-model training. R4?R7 have greater risk of repeating known evaluation practice. R8 has unresolved recent-work and realistic-data gates.

This replaces the earlier preference for anomaly detection. S1 is **not in the new shortlist**: its related CleanCon/MeDS/SoftPatch evidence remains useful provenance, but it does not establish a stronger new contribution than the alternatives. No domain is padded with an old idea. Semantic segmentation/conformal boundary calibration was excluded because it overlaps historical work. Bangla-only localization, flood mapping and protein AI remain excluded.

## Candidate profiles

### R1: When output contracts force unsupported values in small-language-model extraction

**Domain:** LLM / NLP. **Confidence:** Moderate; strongest documented limitation, proposed effect untested. **Score:** 76/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** Does requiring a value for a field with absent evidence increase unsupported extraction, independently of key wording and constrained decoding?
- **Proposed contribution:** A paired causal benchmark separating evidence availability, schema requiredness and decoder masking; an evidence-first extractor that emits source spans before deterministic schema serialization. The contribution is the controlled diagnosis and measured trade-off, not nullable JSON or a two-pass prompt.
- **Verified context and proposed gap:** Le explicitly leaves optional fields and richer schemas untested; The Format Tax supplies a competing prompt-level explanation. Neither inspected source establishes the proposed missing-evidence effect in extraction. That is a defensible question, not proof that nobody has studied it. Closest evidence: [B01](LITERATURE_EVIDENCE_MATRIX.md#b01), [B02](LITERATURE_EVIDENCE_MATRIX.md#b02), [B03](LITERATURE_EVIDENCE_MATRIX.md#b03).
- **Why it matters:** Syntactically valid records can feed unsupported values into downstream software; separating these errors from parser failures makes model comparisons useful.
- **Dataset and access:** Author-created synthetic records rendered into plain text, with exact field provenance and deliberate omission; no scraped or personal data. Proposed core: 600 independent records, split 100 development / 100 validation / 400 test, six held-out template families. Publish generated data/code under a chosen permissive license; no existing dataset download is required.
- **Baselines:** Direct free-text extraction; prompt-only JSON; grammar-constrained JSON; required string / required nullable / optional field schemas; evidence-first extraction plus deterministic serializer. Qwen2.5-1.5B-Instruct primary; SmolLM2-1.7B-Instruct second family. A deterministic exact-string extractor is a sanity baseline.
- **Primary evaluation:** Unsupported non-null field rate among absent fields; present-field exact-match recall; supported-field precision; JSON validity separately; generated tokens and latency.
- **Controlled design:** Cross present/absent evidence with three schema contracts and two decoding regimes; hold task instructions, field meanings and input fixed. Rotate neutral keys as a control. Pair by underlying record; report whether null simply suppresses all outputs. Evidence spans must genuinely occur and support the field; string presence alone is not sufficient for arbitrary natural language.
- **Compute and time:** Inference only, one model at a time, batch 1, input cap 1024 and output cap 256 tokens; FP16 target. Parameter storage alone is about 3.0 GB for 1.5B weights, excluding runtime/cache. CPU fallback: Qwen2.5-0.5B-Instruct and fewer templates, with weaker model-generalization claims. Weeks 1?8: tested generator, two baseline regimes, one model, omission versus supported-recall curves and falsification examples. Complete family/contract controls by weeks 16?20.
- **Stronger paper experiment:** Add a second model family and a small public non-clinical extraction dataset only after its license/field semantics are checked; test unseen schema shapes and naturally missing fields.
- **Strongest criticism:** This may reduce to the familiar instruction to return null, or to general format-tax effects.
- **Evidence that would make it incremental:** Reject an algorithmic novelty claim if a direct nullable-schema baseline matches the intervention, or if differences disappear after prompt/token controls. A reproducible negative result remains an empirical thesis only with supervisor agreement.
- **Publication assessment:** Prospective N2 empirical contribution; workshop or short-paper ambition. Findings/major NLP venues require a transferable mechanism and natural-data replication; no current submission or quartile verified.
- **Graduate-research value:** Demonstrates factorial experiments, exact ground truth, local inference and causal confound analysis; weaker if presented as prompt engineering.
- **Unresolved check before commitment:** Audit prior extraction/null benchmarks and run a 30-record pilot later; verify both decoder backends actually enforce identical contracts. No pilot has run.

### R2: Budgeted counterexample search for reliable text-to-SQL evaluation

**Domain:** NLP / LLM evaluation + program semantics. **Confidence:** Moderate; strong problem evidence, narrower novelty still conditional. **Score:** 75/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** Under equal CPU budgets, when does targeted SQL counterexample generation catch errors missed by static/test-suite execution, and where does bounded verification remain necessary?
- **Proposed contribution:** A semantics-aware mutation scheduler for NULLs, duplicate rows and join multiplicities, with a three-way verdict: witnessed mismatch / no witness within budget / unsupported. Compare witness yield and cost against random mutation, distilled test suites and SpotIt on its supported subset. Add a separately labeled executable-SQL track for window functions and recursive CTEs that SpotIt explicitly does not support; it must not be conflated with parser outputs on Spider.
- **Verified context and proposed gap:** SpotIt already searches distinguishing databases and documents unsupported SQL constructs. Test-suite evaluation is established. The remaining proposed question concerns the cost/coverage frontier of a restricted executable scheduler, not a new discovery that execution accuracy is optimistic. Appendix C specifically identifies RANK/LAG and recursive CTEs as unsupported. A recent gated CoRE-DB artifact also performs query-mutation/counterexample enrichment, so novelty cannot rest on that mechanism. Closest evidence: [B04](LITERATURE_EVIDENCE_MATRIX.md#b04), [B05](LITERATURE_EVIDENCE_MATRIX.md#b05).
- **Why it matters:** Incorrect evaluation labels can reverse which semantic parser appears better. Concrete executable witnesses make errors reviewable.
- **Dataset and access:** Spider 1.0 public development databases/questions and evaluation scripts; dataset CC BY-SA 4.0 on official task site, code Apache-2.0. Use licensed released predictions if their terms permit; otherwise obtain local outputs from a small model. Start with 100 eligible gold queries plus controlled operator mutations; label these as synthetic query faults, not model error prevalence.
- **Baselines:** Single-database execution; Zhong test-suite evaluation; uniform random row mutation; operator-targeted mutation; SpotIt/VeriEQL on common supported SQL. Existing released outputs or local Qwen2.5-1.5B-Instruct inference are an external-validity extension, not a new parser.
- **Primary evaluation:** Fraction of known non-equivalent mutants witnessed; false rejection of known-equivalent rewrites; time to first witness; timeout/unsupported rates; model-rank changes only on actual released/local predictions.
- **Controlled design:** Split by database schema, not query. Enforce declared keys and relationships during mutation; document dialect and bag/set semantics. Include equivalent rewrite controls. Treat no witness and SMT timeout as unknown. Never use a bounded solver as an unrestricted equivalence oracle.
- **Compute and time:** SQLite and mutation scheduling on CPU, with per-pair caps of 1 / 5 / 20 seconds as planned budgets, not measured timings. Core 100 queries x four mutants x three budgets; stop early on witnesses. Small-model inference optional on T4. Weeks 1?8: restricted SQL grammar, mutation generator, equivalent/non-equivalent control suite and budget curves; weeks 9?20 add real parser outputs and verifier comparison.
- **Stronger paper experiment:** Show that the scheduler predicts or improves verifier scheduling on held-out schemas without sacrificing witness validity; replicate on another licensed SQL benchmark.
- **Strongest criticism:** SpotIt and distilled suites already solve the central evaluation problem; this could be a weaker fuzzer.
- **Evidence that would make it incremental:** Do not retain a method claim unless targeted scheduling beats matched random/test-suite baselines on held-out schemas, or reveals a reproducible coverage/cost trade-off not already reported. If SpotIt cannot run, publication claims must exclude a superiority comparison.
- **Publication assessment:** Prospective N2 benchmark/method comparison; an NLP evaluation or software-testing workshop first. A substantial algorithmic paper requires a new scheduler with generalization evidence.
- **Graduate-research value:** Strong artifact for NLP evaluation plus formal-methods skills, including executable counterexamples and honest uncertainty; subject fit requires supervisor approval of the NLP?systems boundary.
- **Unresolved check before commitment:** Check SpotIt code/license/dependencies and exact supported grammar; verify a small shared subset before committing to implementation. Compare the newly found CoRE-DB artifact conceptually; its gated data are not a project dependency.

### R3: Does splitting deletion requests change what a vision model forgets?

**Domain:** CV / machine unlearning. **Confidence:** Moderate?low; direct ordering competitor is a serious restriction. **Score:** 73/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** With the same final forget set and total optimization work, how much does deletion-request fragmentation change forgetting and retained utility beyond ordinary retraining variability?
- **Proposed contribution:** A matched-union, matched-work protocol comparing one request with 2 / 5 / 10 disjoint requests and different request orders; evaluate discrepancy relative to a distribution of retrained models, rather than treating a single retrain seed as exact truth.
- **Verified context and proposed gap:** UAI 2026 establishes within-forget-set ordering effects; the 2026 classification benchmark makes generic evaluation crowded. Request partitioning, persistent optimizer state and fixed work must be separated. Their joint effect is a proposed scoped question; full coverage in the benchmark is not yet excluded. Closest evidence: [B06](LITERATURE_EVIDENCE_MATRIX.md#b06), [B07](LITERATURE_EVIDENCE_MATRIX.md#b07), [B08](LITERATURE_EVIDENCE_MATRIX.md#b08).
- **Why it matters:** A deletion system should not look successful merely because requests were batched favorably or compared with a lucky retrain.
- **Dataset and access:** Fashion-MNIST core: MIT-licensed, 60,000 train / 10,000 test, 28x28 grayscale. Use a small CNN trained from scratch so data exposure is known. CIFAR-10 is a stronger extension only after original-image terms and training budget are checked.
- **Baselines:** Train-from-scratch on retained data; original model; retained-data fine-tuning; gradient ascent with retained-data regularization; SSD official implementation. Include the ordering strategy from B06 if code can be verified, otherwise report that comparator as missing.
- **Primary evaluation:** Retained test accuracy; forget/retain predictive divergence from retrain distribution; class-conditional error; an attack-validated membership AUC as secondary, not a deletion guarantee; optimizer steps and wall time.
- **Controlled design:** Fix the union and distribution of forget IDs before splitting requests. Compare matched total steps and matched examples processed separately. Factor optimizer reset versus carry-over. Use five initial-model seeds and five retrains, held-out validation for tuning; retain all previous-deletion checks after every request.
- **Compute and time:** Small CNN / Fashion-MNIST on CPU or T4; no pretrained foundation-model training. Core pilot first, then at most 4 methods x 4 fragmentation levels x 5 seeds, with ordering tests on the selected hard condition. Exact runtime and memory unmeasured. By week 8: base model, retrain variability band, two unlearning methods and same-union fragmentation curves. Complete method/order/state controls within 16?20 weeks.
- **Stronger paper experiment:** Second architecture and natural-image dataset, stronger membership attacks, and a mitigation that survives matched-work controls.
- **Strongest criticism:** Fragmentation may be an unsurprising restatement of optimizer path dependence already studied in B06.
- **Evidence that would make it incremental:** Reject the novelty claim if B06/B07 already cover the same request-partition/state-controlled experiment, or if observed changes fall inside retrain variability with no consequential utility/privacy effect.
- **Publication assessment:** Prospective N2 empirical protocol, not certified forgetting or a privacy theorem. Workshop-level realistic ambition; stronger paper needs a reproducible failure mechanism across datasets.
- **Graduate-research value:** Teaches retraining controls, distributional comparisons and privacy-evaluation limits; valuable for trustworthy-ML research when supported by code and negative controls.
- **Unresolved check before commitment:** Inspect available HTML/code for B06/B07 sequential settings; run a tiny two-request sanity experiment only in the later pilot phase.

### R4: How annotation and mention-matching policies change coreference system rankings

**Domain:** NLP / evaluation reliability. **Confidence:** Moderate?low; controlled reevaluation is established. **Score:** 71/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** Keeping coreference predictions fixed, do mention-boundary matching and singleton policies change system conclusions more than model differences on the same documents?
- **Proposed contribution:** A policy-factorial evaluation separating mention extraction from cluster linking, with rank-stability intervals and an explicit mapping of which annotation transformations preserve the task. This is neither Bangla NER nor spelling-noise consistency.
- **Verified context and proposed gap:** Prior controlled reevaluation isolates model/backbone confounds; 2026 work already adds semantic diagnostics. The proposed contribution isolates scorer/annotation-policy interactions, rather than adding another semantic slice. Exact overlap with shared-task scorer analyses remains a check. Closest evidence: [B09](LITERATURE_EVIDENCE_MATRIX.md#b09), [B10](LITERATURE_EVIDENCE_MATRIX.md#b10).
- **Why it matters:** A method can appear better because its mention representation matches a scorer's convention; this affects reproducible comparisons across corpora.
- **Dataset and access:** LitBank official release: 100 literary works, about 210k tokens, CC BY 4.0. Coreference categories are restricted; evaluate eligible categories consistently. No paid OntoNotes requirement.
- **Baselines:** Official fastcoref FCoref and LingMess inference, plus gold-mention oracle linking controls and controlled span-boundary corruptions. Use UA/CorefUD scorer implementations after version/license inspection.
- **Primary evaluation:** CoNLL F1 (MUC/B?/CEAF-e average), mention F1, linking scores under gold mentions, rank reversal rate and document-bootstrap intervals.
- **Controlled design:** Hold predictions fixed across exact/span-head matching and singleton inclusion policies. Use book-disjoint development/test partitions, freeze conversion rules before final evaluation, and mark head-matching adaptations non-official for LitBank. Do not delete mentions and silently claim an equivalent task.
- **Compute and time:** Cached encoder-model predictions on CPU or T4 with token-bounded batches; scoring is CPU-only. No model training in the core. CPU fallback FCoref plus released outputs where permitted; fewer models weakens ranking claims. By week 8: validated format converter, two systems, hand-checked score fixtures and policy effects on held-out books; finish sensitivity and transfer by week 20.
- **Stronger paper experiment:** A second openly licensed corpus and at least three systems spanning mention representations; show a policy-aware training/evaluation improvement if evidence warrants it.
- **Strongest criticism:** Scoring conventions and singleton effects are already known; documenting them again is not enough.
- **Evidence that would make it incremental:** Reject as a novel method if existing scorer/shared-task work already provides the same crossed-policy analysis; retain only if important reproducible ranking changes and an actionable protocol emerge.
- **Publication assessment:** Prospective N2 reproducibility study; CRAC/CODI or evaluation workshop fit, with future calls unverified. A major NLP paper needs cross-corpus consequences beyond a scorer comparison.
- **Graduate-research value:** Good evidence of language-annotation reasoning, statistical care and reusable evaluation tools; weaker for applicants claiming new model architecture research.
- **Unresolved check before commitment:** Check scorer policy coverage and fastcoref checkpoint rights; manually validate 20 mention/cluster fixtures before full inference.

### R5: Geometric support versus inlier confidence in homography reliability

**Domain:** CV / geometric image processing. **Confidence:** Moderate?low; geometric conditioning is established. **Score:** 69/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** At matched correspondence counts, residual noise and estimation budgets, when does concentrated spatial support make a high-confidence homography unreliable outside the matched region?
- **Proposed contribution:** A controlled support-concentration benchmark and support-aware reliability predictor for extrapolation error, compared with inlier ratio, residual statistics and numerical conditioning. No claim to invent spatial sampling or homography uncertainty.
- **Verified context and proposed gap:** MAGSAC++ already exploits spatial structure; SupeRANSAC shows pipeline details matter. The proposed study holds correspondence quality fixed while changing support geometry, and measures reliability away from support. Whether this adds beyond classical conditioning must be tested. Closest evidence: [B15](LITERATURE_EVIDENCE_MATRIX.md#b15), [B16](LITERATURE_EVIDENCE_MATRIX.md#b16).
- **Why it matters:** A plausible alignment on a small patch can distort the rest of an image; practical reliability needs to reflect where evidence exists.
- **Dataset and access:** HPatches full image sequences with ground-truth homographies; official repository links 1.3 GB archive and an MIT repository license. Original sequence citations/rights must also be respected; do not equate repository license with relicensing every upstream image. Procedurally rendered planar textures with exact homographies provide an independently licensed fallback.
- **Baselines:** SIFT matching with RANSAC and OpenCV USAC_MAGSAC; SupeRANSAC if build/terms permit. Inlier ratio, residual quantiles, normalized-DLT condition measures and bootstrap transform spread as reliability baselines.
- **Primary evaluation:** Symmetric transfer error inside/outside support, corner-error AUC at declared pixel thresholds, failure prediction AUROC and reliability curves; latency and number of hypotheses.
- **Controlled design:** Split by sequence. Factor support area and perturbation while matching inlier count/noise. Keep real matches and synthetic correspondences separate. Preserve identical feature sets across estimators; never use test homography to choose a deployment predictor.
- **Compute and time:** CPU-first, cached SIFT correspondences; no neural training. Initial 30 sequence pairs x 4 support levels x 5 seeds; expand only after reliability baselines pass fixtures. By week 8: estimator baselines and matched-support error curves; by weeks 16?20: held-out reliability predictor and a second source family.
- **Stronger paper experiment:** Replicate with a learned matcher and a second licensed real dataset; demonstrate a practical rejection policy that beats numerical-condition and bootstrap baselines.
- **Strongest criticism:** This is classical projective-geometry conditioning repackaged as a benchmark.
- **Evidence that would make it incremental:** If a standard condition-number or bootstrap baseline explains the failure completely, do not claim a new method. Retain only an empirically useful protocol with supervisor consent.
- **Publication assessment:** Prospective N2 empirical contribution, with N1 risk high; ICIP/BMVC-style workshop ambition after checking actual calls. No Q1 label.
- **Graduate-research value:** Strong classical geometry, robust estimation and uncertainty reasoning at low compute; value depends on a careful artifact rather than novelty rhetoric.
- **Unresolved check before commitment:** Audit geometry uncertainty/conditioning literature more deeply and validate coordinate normalization before building a new predictor.

### R6: Patch-sampling uncertainty in blind image-quality rankings

**Domain:** Image Processing / perceptual evaluation. **Confidence:** Moderate?low; crop/reliability intersection not fully audited. **Score:** 68/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** At equal inference budgets, how often do patch-selection choices change blind-IQA rankings, and can stratified sampling reduce instability without degrading agreement with human ratings?
- **Proposed contribution:** A fixed-backbone comparison of random, spatially stratified and distortion-prior patch sampling, with uncertainty-aware pairwise ranking. The proposed contribution is reproducible ranking stability under a budget, not another local-distortion network.
- **Verified context and proposed gap:** ARNIQA provides pretrained quality representations; B14 already handles heterogeneous distortions. A new local-pooling module alone is incremental. The narrower sampling-versus-human-uncertainty question is a hypothesis requiring comparison with existing patch-selection work. Closest evidence: [B13](LITERATURE_EVIDENCE_MATRIX.md#b13), [B14](LITERATURE_EVIDENCE_MATRIX.md#b14).
- **Why it matters:** An image-quality model used to select a restoration/compression result should not change its choice because a different crop was sampled.
- **Dataset and access:** KADID-10k official research download, about 3.1 GB; pristine-source families and human-rating information permit grouped evaluation. Site expressly permits research use but no blanket redistribution license was found; distribute IDs/scripts, not raw images. No new subjective labeling in core.
- **Baselines:** Official ARNIQA inference if weight terms permit; a second available blind metric such as BRISQUE; whole-image/resize, random crops, fixed grid and fixed-budget stratified crops. A classical feature-plus-linear regressor is a research-use fallback.
- **Primary evaluation:** Spearman/PLCC against human scores; pairwise rank flips across patch seeds; ranking error on pairs separated by human-rating uncertainty; inference calls and latency.
- **Controlled design:** Split by pristine source, keep all distortions together. Tune sampling on development sources only; compare equal patch counts and resolutions. Human-rating variance is not automatically a confidence interval: obtain actual rater counts/raw ratings before a significance filter. Synthetic local edits without human ratings are stress tests, not perceptual ground truth.
- **Compute and time:** Frozen backbones, cached patch scores, one image/batch on T4 or classical CPU features; planned 1000 held-out images x 3 samplers x 3 budgets x 5 sampling seeds, subset first. No IQA-network retraining. By week 8: two baselines, source-disjoint splits and score/rank variability report; finish sampler controls and natural-data extension by week 20.
- **Stronger paper experiment:** Replicate on a second independently licensed authentic-distortion corpus and show a fixed-budget sampler improves human agreement as well as repeatability.
- **Strongest criticism:** Stable predictions may be consistently wrong; multi-crop averaging and distorted-patch selection are longstanding techniques.
- **Evidence that would make it incremental:** No new sampler claim if matched averaging/grid baselines perform equally; no perceptual improvement claim without human-score agreement.
- **Publication assessment:** Prospective N2 evaluation study; QoMEX or an image-quality workshop is a plausible fit, not verified future availability. Full paper needs genuine generalization and a useful budget?accuracy trade-off.
- **Graduate-research value:** Demonstrates perceptual measurement, hierarchical data splits and variance analysis; strongest with open scoring artifacts and careful human-label interpretation.
- **Unresolved check before commitment:** Verify weight licenses, inspect existing patch-selection baselines, and confirm raw-rater metadata before uncertainty-based pair filtering.

### R7: Do translation metrics hide one error when another is present?

**Domain:** NLP / machine-translation evaluation. **Confidence:** Moderate?low; controlled interaction novelty unresolved. **Score:** 68/100. **Status:** Conditional thesis candidate; pilot and final collision check required.

- **Research question:** When a translation contains two independently verified errors, does a metric detect the added error as reliably as it does in isolation?
- **Proposed contribution:** A four-cell contrastive protocol (clean, error A, error B, A+B) measuring error masking, plus a validation-only fusion baseline if complementary sensitivities exist. Focus on compositional response, not claiming metrics should be additive or inventing another error taxonomy.
- **Verified context and proposed gap:** ACES and DEMETR already diagnose many sensitivities; ACES can contain multiple errors. The proposed missing piece is controlled interaction with matched edit positions and lexical overlap. It is not established that existing 2025?2026 work lacks this design. Closest evidence: [B11](LITERATURE_EVIDENCE_MATRIX.md#b11), [B12](LITERATURE_EVIDENCE_MATRIX.md#b12).
- **Why it matters:** A metric useful for choosing a translation should not become insensitive to an extra factual or omission error merely because another error is present.
- **Dataset and access:** ACES / Span-ACES official author release, CC BY-NC-SA 4.0; select English-target examples with unambiguous spans and construct only composable, non-overlapping perturbations. Target 200 independent source examples, with 100 double-checked for semantic validity; discard ambiguous combinations. No requirement for fluent Bangla annotation.
- **Baselines:** chrF and sentence BLEU via author ACES tooling; COMET and COMET-QE with their individual model terms checked; BERTScore as optional comparator. No paid LLM-as-judge or human gold generated by an LLM.
- **Primary evaluation:** Pairwise error-detection accuracy, additional-error masking rate, per-phenomenon interaction contrasts and source-stratified bootstrap intervals.
- **Controlled design:** Keep four cells in the same source group; control edit distance and location, avoid overlapping errors and cancellation. Do not assume equally sized score drops correspond to equal human severity. Split source families before tuning any score fusion.
- **Compute and time:** CPU string metrics plus frozen encoder scoring on T4, token-length capped; hundreds of source groups, no translation-model training. CPU-only baseline available. By week 8: valid four-cell set and baseline masking analysis; within 20 weeks add stronger metric versions and a held-out phenomenon family.
- **Stronger paper experiment:** Independently annotated natural multi-error outputs and a second language pair, only if annotation capacity and licenses are confirmed.
- **Strongest criticism:** Synthetic double errors can be unnatural, severity changes can explain apparent interactions, and metric challenge sets are already extensive.
- **Evidence that would make it incremental:** Reject if prior work already tests the same controlled interactions, or if effects disappear after semantic-validity and edit-overlap controls.
- **Publication assessment:** Prospective N2 diagnostic study; WMT metrics-related workshop fit, with future task/call unverified. Major venue needs consequential new findings or a validated metric improvement.
- **Graduate-research value:** Strong evaluation design and linguistic error analysis; less valuable if reduced to a table of metric scores without controlled hypotheses.
- **Unresolved check before commitment:** Check recent metric-interaction studies and double-annotate a 20-source composition sample before accepting dataset validity.

### R8: Does optical-flow confidence remain useful in occluded and corrupted regions?

**Domain:** CV / motion estimation. **Confidence:** Low; recent trajectory-calibration lead remains inaccessible. **Score:** 63/100. **Status:** Investigated reserve; do not select before gates pass.

- **Research question:** Does a confidence ranking that looks reliable overall remain useful within motion-boundary and occlusion groups under paired appearance changes?
- **Proposed contribution:** A group-conditioned confidence evaluation that separates regional difficulty from within-region error ranking; compare learned uncertainty, forward?backward consistency and iterative-update dispersion on frozen optical-flow models. No new uncertainty estimator is presumed.
- **Verified context and proposed gap:** SEA-RAFT and U?Flow already estimate uncertainty; recent optical-flow corruption benchmarks also exist. A recent trajectory-calibration paper was found but its primary landing page returned 403, so the proposed regional-comparison gap remains particularly uncertain. Closest evidence: [B17](LITERATURE_EVIDENCE_MATRIX.md#b17), [B18](LITERATURE_EVIDENCE_MATRIX.md#b18).
- **Why it matters:** An aggregate confidence score may mostly distinguish easy backgrounds from difficult regions and offer little help inside the difficult group where decisions matter.
- **Dataset and access:** Core fallback: independently authored procedural textures/layered motion with exact flow and occlusion masks, openly licensable by the team. MPI Sintel public training images/flow are the realistic extension; official archive links verified, precise dataset license not verified here. Never infer it from the film license. Natural-data publication claims depend on resolving that access condition.
- **Baselines:** Frozen SEA-RAFT small configuration and RAFT-small; forward?backward consistency; iteration dispersion; U?Flow if runnable weights/terms can be verified. Missing learned-uncertainty comparator must be stated rather than silently omitted.
- **Primary evaluation:** Endpoint error, area under sparsification-error curve, within-region error-ranking correlation and retained error at fixed coverage; report occluded/non-occluded groups separately.
- **Controlled design:** Split by generated scene / Sintel sequence. Pair clean and altered appearances with identical motion, account for resizing vectors and invalid masks, and separate within-domain evaluation from zero-shot claims. Do not interpret synthetic occlusion behavior as real-video generalization.
- **Compute and time:** Inference only, batch 1, initially 384x512 generated frames; retain official aspect ratio for real data and resize flow correctly. 100 pairs x 3 appearance settings x 2 backbones planned initially. Profile all-pairs correlation memory before increasing size. CPU Farneback sanity baseline cannot replace neural evidence. By week 8: exact synthetic fixtures and two confidence baselines; retain for a full 20-week thesis only if a licensed real-data test and strong comparator become available.
- **Stronger paper experiment:** Sequence-disjoint real-video replication, stronger uncertainty method and a region-aware selection policy with valid calibration assumptions.
- **Strongest criticism:** The proposed result may already be in recent uncertainty/calibration work, or merely show that synthetic scenes are hard.
- **Evidence that would make it incremental:** Do not select if the inaccessible recent paper preempts the design, real-data permissions fail, or required inference cannot fit T4. This is the lowest-priority option, not a validated substitute for a top-three choice.
- **Publication assessment:** Prospective N2 only if real-data and competitor gates pass; currently an investigated reserve rather than an admitted thesis investment. It is included for transparent comparison, not counted as an eighth validated survivor.
- **Graduate-research value:** Potential evidence of dense-geometry and uncertainty skills; weaker than higher-ranked alternatives until the external-validity gate passes.
- **Unresolved check before commitment:** Resolve the recent trajectory-paper landing-page access through an HTML/source release, verify Sintel terms and benchmark one inference batch later.

## Selection boundary

These options differ by task and scientific object: schema-induced extraction errors, semantic-query evaluation, deletion dynamics, coreference annotation policy, projective geometry, perceptual quality sampling, compositional metric sensitivity and motion-confidence evaluation. They are not variants of flood mapping, memory-bank anomaly detection or the original fifteen.

The lower-ranked candidates are **empirical research proposals**, not newly invented algorithms. A synthetic benchmark is useful only when its controlled factor answers the stated question and transfers to a meaningful setting. Failure of a method claim must be reported, not repaired by renaming a baseline.

Choose **one** thesis after the initial gates. Baseline success by Month 3 is a required milestone, not a guarantee made without running code. No training, dataset ingestion, runtime benchmark or GPU experiment was executed during this research phase.

See [evidence](LITERATURE_EVIDENCE_MATRIX.md), [methodology](FEASIBILITY_AND_METHODOLOGY.md), [advisor brief](ADVISOR_BRIEF.md) and [decisions](THESIS_RESEARCH_AUDIT_AND_DECISIONS.md). Earlier decisions are preserved below and are superseded for current selection.


---

<details>
<summary>Previous critical-audit version ? preserved provenance, superseded for current selection</summary>

# Audited thesis shortlist: one conditional empirical option

**Decision date:** 23 October 2026. **Context:** Leading University, undergraduate CSE; 4-5 months, CPU/free T4, no paid APIs. This audit supersedes the earlier 15-topic ranking. Earlier scores had no evidential priority.

**Decision:** None of the original 15 survives unchanged as a strong methodological or Q1-oriented proposal. One direction survives after substantial reframing as a bounded empirical thesis, **S1**, with a prospective **N2** contribution. The other 14 proposals are rejected as investment plans in their current form; the Bangla direction is also developed as an unranked reserve in the advisor brief. There is no justified second or third finalist. None is currently publication-ready.

N0 = no defined defensible contribution; N1 = incremental; N2 = meaningful controlled empirical contribution; N3 = differentiated method/benchmark; N4 = substantial advance. These are internal categories. No N3 or N4 is assigned. N2 describes S1's proposed empirical contribution, not an experimental result, a new algorithm, or proof of worldwide priority.

## Hard gates and ranking

A candidate must have an identified unresolved comparison, relevant closest competitors, accessible public routes, and an executable minimum design before scoring. A score cannot rescue an unverified core mechanism. S1's gap is **verified within the cited studies' stated limitations**; field-wide novelty of any proposed rescue method remains unverified and is not part of its admitted contribution. Cancel or downgrade S1 if closer work already supplies the same independently controlled comparison.

Weights: novelty/contribution N 30, gap evidence/importance G 20, feasibility/reproducibility F 20, supervisor alignment A 10, publication potential P 10, graduate research value V 10. Components are weighted points; total = N+G+F+A+P+V. Judgments are provisional, not measurements or acceptance probabilities.

| Rank | ID | Research direction | Disposition / novelty | Gap confidence | N/G/F/A/P/V | Total | Current publication readiness |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | S1 | Rare-valid normal coverage versus contamination rejection in anomaly-detection memories | Substantially revised from old #1; prospective N2 empirical study | Source-bounded gap supported; method novelty unverified | 15/14/16/10/3/7 | 65/100 | Low; not a strong Q1 proposal |

The moderate score is deliberate. N=15 reflects a new controlled comparison rather than a new learning mechanism; G=14 reflects explicit source limitations and counterevidence; F=16 reflects public code/data routes but untested installation/transfer; A=10 reflects direct CV/IP fit; P=3 reflects present narrowness; V=7 reflects potential ownership of a reproducible research artifact. There are no other admitted candidates to rank.

## Topic S1: preserving rare normal patterns while rejecting defects

**Academic title:** *Separating Legitimate Normal-Mode Rarity from Training Contamination in Memory-Based Industrial Anomaly Detection.*

**Domains:** Computer vision, image processing, unsupervised anomaly detection, and empirical ML evaluation.

**Simple explanation:** A detector can treat an unusual but valid pattern like a defect. Cleaning suspicious training images may then remove exactly the examples needed to recognize that pattern. We would measure this trade-off while independently controlling how rare valid patterns are and how many defects enter training.

**What prior work already accomplishes:** PatchCore stores representative pretrained features [A19]. SoftPatch+ already uses local-density methods to reduce small-cluster rejection [A18]; a density-normalized rescue rule cannot be advertised as new. CleanCon already studies fixed-budget filtering and contamination, including normal-source expansion controls [A01]. MeDS already uses memory-based selection and acknowledges possible loss of informative normal examples [A17]. Generic clean-memory-versus-accuracy and lighting-shift studies are therefore insufficient.

**Remaining gap and why it matters:** CleanCon explicitly leaves rare-valid patch retention unresolved, while MeDS reports clean-data harm from selection. Those observations motivate a narrower question: under fixed encoders, memory size, scorer, and anomaly membership, how do these selection rules behave when legitimate normal-mode prevalence changes independently of contamination? The missing evidence is a mode-stratified preservation/defect-localization frontier, not another aggregate benchmark score. This is a source-bounded gap; the audit does not prove nobody has studied rarity elsewhere.

**Proposed contribution:** A preregistered factorial protocol, released split/noise/mode manifests, and a paired comparison of existing selectors. A cluster-balanced rescue ablation is optional and explicitly incremental. The protocol distinguishes clean-mode deletion, contaminated-patch retention, and downstream errors; it does not assume the cleanest memory is optimal. Use algorithm-defined normal feature clusters and report that they are not semantic ground-truth modes. Repeat with an independent grouping definition to test whether the result is an artifact.

**Research questions:**

1. **RQ1:** At fixed contamination and memory size, does reducing legitimate normal-mode prevalence change normal false alarms and defect localization differently across selectors?
2. **RQ2:** Do existing density-aware and cross-image-support selectors preserve rare normal coverage better than random/coreset selection at comparable contamination rejection?
3. **RQ3:** Does a simple coverage-preserving rescue produce a better preservation/localization trade-off than LOF and unfiltered coverage, or merely reintroduce anomalous anchors?

**Falsification:** H0 is no meaningful selector-by-prevalence interaction or no useful preservation improvement after matched controls. No interaction, successful existing LOF/CleanCon behavior, instability across grouping definitions, or a rescue dominated by existing selectors are valid negative outcomes. If the exact factorial/stratified comparison is found in prior work, the claimed contribution must be withdrawn rather than relabeled.

**Minimum experiment:** Two VisA categories with normal pose/location variation, a single frozen encoder, three declared normal-mode prevalence levels, two contamination levels, one fixed memory budget, and four selectors (random/coreset, LOF-based, and CleanCon). Keep contaminated image IDs fixed within a paired comparison, remove injected anomalies from test, and evaluate all variants against the same held-out images. This is a small controlled study, not a published-benchmark reproduction claim.

**Stronger publication experiment:** More categories on VisA and MVTec AD, a second frozen backbone, multiple memory budgets, clean and contaminated regimes, independent grouping definitions, and comparable SoftPatch+/MeDS analysis. Full MeDS reproduction may exceed the minimum budget; report that limitation rather than omitting it from the nearest-work discussion.

**Feasibility:** VisA has 10,821 images with image labels/masks, a public S3 route, and CC BY 4.0 terms [D1]. MVTec AD has 5,354 images and CC BY-NC-SA 4.0 terms [D2]. Pages/licenses and PatchCore/CleanCon code routes were checked; archive transfers and installs were not verified. A VisA HEAD request failed because local sockets are blocked; no data were downloaded. CPU cached-feature comparisons are the fallback; T4 extraction is preferable. Runtime remains unmeasured. The complete protocol, storage calculation, weekly plan, and stopping rules are in [FEASIBILITY_AND_METHODOLOGY.md](FEASIBILITY_AND_METHODOLOGY.md).

**Minimum defensible thesis result:** A trustworthy, reproducible estimate of when existing selectors preserve or lose valid-mode coverage, with confidence intervals and negative results. A failed new method is acceptable; an arbitrary cluster artifact or already-published comparison is not.

**Strongest objection:** LOF already addresses unequal-density clusters. Without a new controlled finding beyond that existing mechanism, this falls back to N1. Commit only if the supervisor accepts an empirical thesis and a short pilot confirms the comparison is nontrivial.

**Supporting sources:** Full citations, checked sections, access levels, and limitations for A01/A17/A18/A19 and D1/D2 are in [LITERATURE_EVIDENCE_MATRIX.md](LITERATURE_EVIDENCE_MATRIX.md). These identifiers resolve to actual primary sources; none represents reproduced results.

## Publication and graduate-research interpretation

Current readiness is **low**. A convincing bounded empirical result could become a workshop submission; a strong journal paper would require substantially broader evidence and a sharper generalizable finding. [IJCV's verified scope](https://link.springer.com/journal/11263/aims-and-scope) includes major original technical contributions; matching its subject area does not establish readiness. Its 2026 MVTec AD 2 article supplies a demanding comparison point: new acquisition scenarios, multiple methods, and systematic evaluation [A02]. We do not label any target Q1: current database/category/year quartile verification failed, as documented in the evidence matrix. Conference prestige is not a journal quartile.

Research value can be good if the student owns the experimental reasoning, code, and negative-result analysis. Admissions/funding value remains conditional on execution, academic fit, recommendations, grades, and the rest of the application. See [ADVISOR_BRIEF.md](ADVISOR_BRIEF.md) for verified US/European faculty-fit examples and a realistic venue fallback.

## Decisions on all original proposals

The individual N0/N1 assessments, closest studies, exact remaining uncertainties, and invalidators for original topics 1-15 are in [THESIS_RESEARCH_AUDIT_AND_DECISIONS.md](THESIS_RESEARCH_AUDIT_AND_DECISIONS.md). The previous shortlist is preserved there as historical provenance. Excluded protein, flood, and other historical directions have not been revived.


</details>

<!-- SNAPSHOT_END_2026_10_24 -->
</details>

<!-- SCIENTIFIC_RESET_SNAPSHOT_END -->
</details>
