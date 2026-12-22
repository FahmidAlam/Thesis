# Spatial Grounding and Selective Abstention for Medical Visual Question Answering

**Student:** Fahmid  
**Domain:** Medical Computer Vision, Vision-Language Models and Reliable AI  
**Proposal date and literature cutoff:** 31 October 2026  
**Status:** Proposed reliability experiment, not a clinically validated diagnostic system. No dataset, model or experimental result has been reproduced for this proposal.

**Approved research question:** At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?

“Coverage” is the fraction of questions the system answers rather than refuses. “Selective risk” is the error rate among those accepted answers. “Spatial grounding” concerns whether the image region relevant to a question actually supports the answer; a plausible answer or an attractive heatmap is insufficient evidence.

## 1. Motivation

A medical image-question model may exploit question patterns instead of the relevant anatomy. Checking answer accuracy alone cannot reveal whether its confidence reflects visual evidence. A recent medical-VQA preprint, **Adapt or Calibrate?** (October 2026 revision), explicitly separates correctness prediction, image use and confidence response to image replacement. This makes a confidence-only comparison essential and prevents treating abstention or image-replacement tests as new ideas. [Full text, v3](https://arxiv.org/html/2606.15910v3).

The proposed study asks a narrower question: whether a question-relevant region perturbation supplies useful refusal information **beyond confidence**, on the same fixed answer model and at the same accepted workload. The practical motivation is better evaluation of uncertainty, rather than autonomous diagnosis. An undergraduate team can study this with frozen image/text features and a small answer head, while keeping costly language-model training optional.

Region annotations remain the principal feasibility issue. SLAKE supplies semantic masks and boxes, whereas GEMeX directly associates questions with anatomical-region explanations. These resources do not make every question-region link clinically certain. [SLAKE](https://www.med-vqa.com/slake/), [GEMeX publication](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_GEMeX_A_Large-Scale_Groundable_and_Explainable_Medical_VQA_Benchmark_for_ICCV_2025_paper.html).

## 2. Specific objectives

| Objective | Action and purpose | Completion evidence |
|---|---|---|
| O1: Establish a checked, bounded medical-VQA sample | Select one modality and visually answerable closed-answer questions; verify evidence-region links and image/source grouping | Eligibility rules, reviewed links, exclusions and a reproducible split manifest |
| O2: Establish fair answer and confidence baselines | Implement question-only and frozen image/text-feature models; compare fixed-answer confidence selectors | Accuracy, question-only comparison, calibration diagnostics and baseline risk-coverage curves |
| O3: Test added value of region consistency | Compare confidence alone with confidence plus region evidence under equal calibration budgets and matched coverage | Paired accepted-error differences with image/group-aware intervals and region-control ablations |
| O4: Test robustness of the refusal comparison | Repeat the fixed protocol under declared noise and contrast changes | Condition-specific risk/coverage results, failure cases and an explicit account of perturbation artifacts |

## 3. Sample and expected outcome

### A. Research sample / input data

One sample is an image, a question, an allowed closed answer and a checked relevant-region annotation. Multiple questions, language variants and corruptions from an image are dependent observations. The primary planning choice is **axial CT slices from SLAKE**, because its paper reports 282 CT images within the full 642-image collection. The paper reports 14,028 bilingual question-answer pairs overall; that is not the size of the eligible English, CT-only, closed-answer, region-groundable subset. The current release may differ from the original paper. [SLAKE paper, Sections 2.1–2.4](https://arxiv.org/pdf/2102.09542), [Release notice](https://www.med-vqa.com/slake/).

The intended tasks are a small set of organ-presence or organ-identification questions supported by checked anatomy. Final answer vocabulary and question families follow the eligibility audit, not assumptions about which labels are present. Exclude knowledge-only questions, uncertain clinical assertions, questions requiring missing views, and absent-lesion cases without a defensible anatomical evidence region.

Use approximately 60%/20%/20% of eligible patient/source groups for answer-model training, development/calibration and final testing, subject to class support and reviewer availability. Subdivide development into selector fitting and threshold calibration when a learned selector is used; if too small, prefer a prespecified simple rule. The exact counts cannot be promised before inspecting the release. Retain official splits where they satisfy stronger grouping; otherwise publish the revised split and explain why published scores are not directly comparable.

### B. Experimental output / outcome

Each test record will contain the model's closed answer, its confidence score, relevant/control-region perturbation responses, accept/refuse decisions and the reason for refusal. Correctness labels are used for evaluation, not supplied to the selector at test time. The hoped-for evidence is whether region information changes which errors remain accepted. A null result—no added value beyond confidence—is a legitimate outcome.

## 4. Procedure and workflow

1. **Check nearest work and the exact claim.** Review region-guided medical VQA, confidence calibration and selective prediction, including the recent overlap discussed in Section B. Retain the approved question while narrowing unsupported novelty claims.
2. **Obtain a permitted dataset release.** Start with SLAKE, inspect VQA-RAD as a secondary answer benchmark, and consider GEMeX only if its question-region links and access conditions improve the study.
3. **Audit questions and regions.** A trained student may propose mappings, but a qualified medical reviewer must approve uncertain anatomy/evidence links. Review all retained links under a written rubric; record disagreements and exclusions. Do not use an LLM to manufacture clinical truth.
4. **Establish leakage-safe partitions.** Group patients/source volumes where IDs permit, and always keep all questions and variants of one image together. Check near duplicates. Missing patient linkage becomes a stated limitation, not proof of independence.
5. **Implement small answer baselines.** Compare a question-only model with frozen BiomedCLIP image/question features and a small supervised answer head, meaning a trainable classifier that maps these features to the allowed answers. Fix the answer model before comparing refusal policies.
6. **Construct the region-consistency signal.** Measure how the probability of the original predicted answer changes after perturbing the relevant region versus equal-area irrelevant and random controls. Keep the original answer fixed during this calculation.
7. **Fit the refusal comparison on development data.** Compare confidence, region score alone, and confidence plus region score. Use the same labels and tuning budget. Include a confidence-only selector with comparable fitting capacity.
8. **Evaluate clean and degraded images.** Lock the corruption grid and test partitions before final scoring. Run all selectors on identical answer predictions and report matched-coverage and fixed-threshold results separately.
9. **Analyze uncertainty and errors.** Use patient/source-group or image-group resampling; show cases where region sensitivity detects an error and cases where it gives misleading reassurance.
10. **Document the conclusions.** Save manifests, checkpoint/environment versions, scores, predictions and configurations. Write findings in terms of the evaluated modality and question set.

```mermaid
flowchart TD
    A[Review closest grounding and abstention work] --> B[Select one modality and closed questions]
    B --> C[Qualified region review and group splits]
    C --> D[Train small answer baselines]
    D --> E[Freeze answer model]
    E --> F[Confidence selector]
    E --> G[Relevant and control-region perturbations]
    G --> H[Region and combined selectors]
    F --> I[Matched-coverage evaluation]
    H --> I
    I --> J[Noise and contrast tests]
    J --> K[Error analysis and scoped conclusions]
```

## 5. Expected output

- A documented, reviewed image-question-region subset and exclusions, shared only as its terms permit.
- A question-only baseline, a small feature-based answer model, fitted refusal rules and their saved parameters.
- Risk-coverage curves, accepted-error comparisons, corruption results and independent localization checks where a predicted localizer is evaluated.
- Reproducible code, split manifests, prediction records, a thesis and a possible manuscript. A new foundation model, a performance increase and publication are not guaranteed.

## 6. Impact on society

The research could help medical-AI researchers identify confidence signals that fail when answers lack regional support. Its societal relevance lies in understanding when a system should decline an answer and in making limitations visible. It cannot establish that accepted answers are safe for patients or replace expert judgment. The study includes no patient recruitment, live diagnosis or clinical deployment; institutional requirements for use of de-identified public data still need confirmation.

## 7. Applications

**Directly supported:** offline reliability evaluation of medical VQA, analysis of refusal behavior, and comparison of confidence with checked anatomical evidence on a bounded dataset.

**Future possibilities requiring further validation:** clinician-supervised research interfaces and uncertainty-aware educational demonstrations. Real clinical triage, autonomous diagnosis and patient-facing recommendations require different evidence and are outside this thesis.

## A. Proposed research question and hypothesis

The approved question is unchanged. Let `R_c(v)` be confidence-only accepted-answer error at coverage `v`, and `R_c+r(v)` the error for a combined confidence/region selector on the **same answer predictions**. The primary hypothesis is `R_c+r(0.75) < R_c(0.75)`, with 0.75 a proposed experimental operating point, not a clinical target. The secondary hypothesis is that any reduction persists at prespecified mild corruption levels. Also report the curve over coverages 0.50?1.00; do not select the best point after testing.

Report the paired difference and its uncertainty, not just whether a p-value crosses a threshold. An interval spanning zero is inconclusive; a reproducible reversal or near-zero effect fails to support the improvement hypothesis. Success requires added value over equally tuned confidence controls, not merely refusing more questions. Small eligible samples may support descriptive evidence only.

## B. Existing research and identified gap

| Closest work | What it establishes | Restriction on our contribution claim |
|---|---|---|
| Liu et al., SLAKE, ISBI 2021 | Semantic image labels and vision/knowledge question distinctions | Masks already exist; creating generic organ overlays is not novelty |
| Liu et al., GEMeX, ICCV 2025 | Groundable medical VQA with question-associated visual/textual explanations | We cannot claim that medical VQA lacks question-region benchmarks |
| Yu et al., AAAI 2025 | Fine-grained adaptive regional visual prompts for generative Med-VQA | Regional information improving answer generation is already studied. [Publication](https://doi.org/10.1609/aaai.v39i9.33047) |
| Khanmohammadi, Thind and Ghassemi, arXiv v3, 23 October 2026 | Confidence estimators, local calibration/adaptation budgets and image-use controls | Direct abstention competitor; the inspected revision uses the title **Adapt or Calibrate?**, replacing its earlier title **Calibrated Triage, Not Autonomy**. [Current paper](https://arxiv.org/abs/2606.15910v3) |
| Qu et al., CARE-MVLM, September 2026 preprint | Public abstract describes region-grounded evidence and counterfactual abstention in mammography | **High overlap alert.** The full manuscript was inaccessible to the research tool; exact comparison and reproducibility remain unverified. Do not claim priority over it. [Publisher-hosted preprint record](https://doi.org/10.64898/2026.09.23.26363835) |

**Established:** grounding, confidence estimation and refusal already have relevant medical work. **Still uncertain:** whether an externally checked, relevant-versus-control region signal adds to confidence on a small CT/closed-question setting under this particular noise/contrast protocol. **Proposed experiment:** a fixed-answer, equal-label-budget selector comparison with matched coverage and regional controls. **Potential value:** explaining when spatial evidence is useful and when it is redundant or artifact-driven.

This is a **potential incremental gap**, not a confirmed novel method. The advisor must approve the distinction from CARE-MVLM and the October confidence study before the novelty claim is finalized. If a full-text comparison already answers the same question, retain the direction and seek advisor approval for a limited replication/extension contribution. Do not silently switch modality or topic to escape overlap. CARE-MVLM is included as a provenance-qualified collision warning, not as validated performance evidence.

## C. Dataset justification

| Dataset | Access, scale and annotations | Decision and remaining risks |
|---|---|---|
| SLAKE | Author page links release 1.0 and an author-associated Hugging Face copy. Original paper: 642 images, 14,028 bilingual QAs, including CT/MRI/X-ray; organ/disease masks, boxes and semantic question information. The linked card declares CC BY 4.0. [Access](https://www.med-vqa.com/slake/), [Card](https://huggingface.co/datasets/BoKelvin/SLAKE/raw/main/README.md) | Primary CT-only candidate. Trace upstream image reuse terms, check actual mask coverage and map each retained question explicitly. A dataset-card license does not eliminate upstream restrictions or patient-linkage questions |
| VQA-RAD | Original Scientific Data paper and official OSF location identify the resource; commonly cited scale is 315 images and approximately 3,500 questions, with release/derivative counts differing. [Original DOI](https://doi.org/10.1038/sdata.2018.251), [Official access](https://osf.io/89kps/) | Secondary answer benchmark only unless region review is separately completed. Original-host full text/download access was blocked in this session, so exact current counts and original license remain unverified; do not inherit a third-party mirror's license automatically |
| GEMeX | ICCV 2025 paper reports 151,025 chest X-rays and 1,605,575 questions, including region-linked explanations. Authors describe report/LLM-assisted generation with medical feedback. [Paper](https://openaccess.thecvf.com/content/ICCV2025/papers/Liu_GEMeX_A_Large-Scale_Groundable_and_Explainable_Medical_VQA_Benchmark_for_ICCV_2025_paper.pdf), [Official project](https://www.med-vqa.com/GEMeX/) | Justified optional alternative data track, not combined with CT in the primary study. Annotation quality still needs auditing; access to underlying MIMIC-CXR images requires credentials, training and a DUA. [Image-source conditions](https://physionet.org/content/mimic-cxr/2.1.0/) |

The proposed region procedure records question, answer type, anatomical target, mask/box ID, inclusion rationale and reviewer decision. Reviewers check the image/question and available source annotation while remaining blind to the tested model's predictions and confidence. For negative answers, define the anatomical area in which evidence should be visible; an absent lesion cannot supply a lesion mask. Exclude ambiguous or nonlocal questions. Record review time and disagreements rather than assume expert annotation is free.

The minimum primary experiment is **checked-region-assisted**: it uses reviewed region metadata at evaluation time. It measures the value of that information; it does not demonstrate an autonomous grounding system. If a predicted question-conditioned region method is added, train/select it without test labels and evaluate its localization separately against reviewed regions. Keep assisted and predicted-region results distinct. If qualified review cannot be secured, the full grounding claim is blocked; answer-only results are a partial baseline, not completion of the thesis question.

## D. Baselines and comparison methods

1. **Question-only:** bag-of-words/TF-IDF (a weighted count of question words) or frozen question features with a small classifier. This tests language/answer-pattern shortcuts.
2. **Frozen image/text features plus answer head:** primary multimodal baseline using the documented `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` checkpoint. Combine image and question representations and fit a small classifier on training data. It is a feature encoder, not a ready-made VQA diagnostic model. The official card supplies loading/preprocessing and labels research as the intended use. [Model card](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224).
3. **Confidence selectors on that fixed model:** maximum answer probability, negative entropy and a small fitted confidence-only correctness selector. Fit temperature scaling if appropriate, but note that scalar temperature scaling in a binary classifier preserves ranking and therefore cannot by itself improve a rank-based risk-coverage curve.
4. **Region and combined selectors:** region score alone and a simple model using confidence plus region score, with the same fitting labels and comparable capacity as the fitted confidence baseline.
5. **Optional compact open VLM:** only after checkpoint/license, closed-answer scoring and measured memory checks. It is not necessary for the primary question; no paid API or automatic model proliferation is planned.

For a predicted answer `a`, define `d_R = p(a | I,q) - p(a | P_R(I),q)`, where `P_R` perturbs relevant region `R`. Define control drops `d_Uj` for equal-area irrelevant/random regions. A candidate score is `s = d_R - mean_j(d_Uj)`. Positive `s` indicates greater sensitivity to the relevant area under that intervention; it does not prove the answer is correct. Fit any sign/combination decisions on development data only. A blur-based perturbation is proposed first; repeat a subset with a second fill method to expose artifacts.

Control regions should match area and, where feasible, shape/location constraints; avoid background-only controls when the relevant region lies in anatomy. Include random-region, image-replacement and mask-geometry-only selector controls. This checks whether the rule merely detects mask size, question type or general image disruption. Review region generation for answer-label leakage and never feed the ground-truth answer to the selector.

## E. Evaluation plan

For `N` questions and an accepted set `A`: **coverage = number accepted / N**; **selective risk = number of accepted wrong answers / number accepted**; and **accepted accuracy = 1 - selective risk**. If no answer is accepted, risk is undefined, not zero. Overall closed-answer accuracy is reported before refusal. Use an agreed answer normalization table and deterministic closed-answer scoring; a paid language-model judge is unnecessary.

**Two distinct coverage evaluations are required.** For the primary retrospective comparison, rank test cases using each frozen score and accept the same top `k = floor(v * N)` cases, with deterministic tie-breaking independent of labels. This gives exact matched empirical coverage without fitting on test correctness; it is a batch-ranking analysis, not an online policy. Separately, choose thresholds using calibration data, freeze them, and report achieved test coverage and risk. Distribution shift can change that coverage; do not describe it as exactly matched or clinically certified.

Proposed corruption grid: clean; additive Gaussian noise with standard deviation 0.01 or 0.03 on fixed [0,1] display intensities; and contrast factors 0.8 or 0.6 about the image mean, with clipping documented. Apply corruptions before checkpoint normalization. These five conditions are artificial display-image tests, not CT acquisition-noise or scanner-shift validation. Qualified review checks whether selected mild levels preserve question answerability; unchanged ground truth cannot be assumed for severe corruption.

Keep clean and corrupted versions in the same partition and fix selector parameters across test severities. For region-assisted evaluation, disclose that clean reviewed regions remain available after corruption. Test the same answer model and samples across selectors, with equal tuning/label budgets. Report risk-coverage area as a secondary summary with its coverage range specified, and calibration error/Brier score as diagnostics rather than evidence of grounding. Evaluate predicted-region IoU/Dice separately if such a model exists; perfect use of supplied masks is not a localization achievement.

Train the small stochastic answer head with three proposed fixed seeds if feasible; report all seeds, not the best. Use paired patient/source-cluster bootstrap intervals (repeatedly resample whole source groups to estimate uncertainty), or image clusters when stronger IDs are unavailable; all questions and variants move together. State the number of independent groups and accepted errors. No formal risk guarantee is claimed from a small empirical curve or an unverified independence assumption.

## F. Hardware and feasibility

The [hardware profile](../shared/HARDWARE_PROFILE.md) records the additional Ryzen 7 7700/RTX 5060 Ti (16 GB VRAM, user-confirmed) desktop with 16 GB system RAM. Free storage, software/CUDA compatibility, and extended access remain unverified; Fahmid's regular computer is a separate, unspecified resource. The model card verifies a 224-pixel image encoder and 256-token text configuration, not measured fit on this PC.

| Stage | Planning estimate or verified basis |
|---|---|
| Data/storage | Reserve approximately **5–15 GB** for a filtered 2D release, checkpoint, configurations and selected outputs; actual release size must be checked. Do not download the full GEMeX/MIMIC image collection for the minimum study |
| Preprocessing | CPU filtering, masks, question normalization and grouped splitting; preserve anatomy and orientation, avoid automatic horizontal flips |
| Model loading | Frozen BiomedCLIP one process/batch at a time; exact checkpoint bytes and resident memory remain unmeasured |
| Training | Small head on cached features; no end-to-end foundation-model training required. Region perturbations still require additional image-encoder passes |
| Inference/evaluation | Example budget: 200 checked QAs × 5 conditions × (1 original + 1 relevant + 3 control views) = 5,000 image/QA cases. It is a planning example, not a verified eligible count; cache identical image/region views |
| Runtime | Measure a small batch and compute total projected time; region review and repeated perturbations may cost more than answer-head fitting |

**Minimum:** checked-region-assisted feature model with simple selectors and controls. **Stronger desktop setup:** broader checked subset, repeated heads and perturbation sensitivity analysis. **Optional extension:** independently evaluated predicted regions or one compact VLM. **Fallback:** cached features/CPU head fitting, small CPU inference batches or available free Colab, reducing breadth while keeping the central comparison. Missing reviewer support cannot be solved by a faster GPU. Package versions from old examples must pass a current driver/framework compatibility pilot.

## G. Limitations and risk management

- **Novelty overlap:** obtain and compare CARE-MVLM's full method before claiming an original refusal rule; the checked-region CT comparison remains conditional on advisor approval.
- **Annotation and circularity:** supplied regions make this an assisted study; disclose this and use blinded review, geometry controls and a separate predicted-region track if feasible.
- **Small data:** modality/question filtering may leave too few independent images or errors. Report uncertainty and reduce claim strength; do not inflate sample size with repeated QAs or corruption copies.
- **Intervention artifacts:** confidence changes may reflect unnatural images. Match controls and test a second perturbation mechanism; avoid causal-grounding claims.
- **Unknown patients/pretraining:** trace source volumes and checkpoint exposure where possible and acknowledge unresolved contamination.
- **Clinical meaning:** closed-answer benchmark errors have unequal potential consequences; a raw error-rate improvement is not a safety or clinical-utility claim.

## H. Timeline

| Month | Planned work |
|---|---|
| 1 | Read closest work, resolve overlap and dataset access; recruit qualified region reviewer |
| 2 | Audit CT/question eligibility, region mapping, source groups and model access; draft statistical protocol; optional small model pilot |
| 3, around pre-defence | Present literature, conditional gap, objectives, annotation procedure, controls and credible implementation/resource plan |
| 4 | Complete reviewed subset, answer baselines, calibration and selector implementation |
| 5 | Run clean/degraded comparisons, group-aware uncertainty and failure analysis |
| 6 | Complete limitations, reproducibility package, thesis revision and defence |

A four-month version requires annotation access and the minimum feature-based protocol to be ready around pre-defence, with the core tests/writing completed in Month 4. It excludes optional VLM adaptation and broad external validation. Final experimental results are not a universal pre-defence requirement.

## I. Intended contribution

The intended contribution is an auditable, resource-bounded comparison of confidence-based and region-consistency-based refusal on one medical image modality, with exact empirical coverage matching, equal-area controls and controlled degradation. The study will establish whether spatial sensitivity adds useful information under the stated assistance and annotation conditions, including a possible negative result. It does not establish clinical validity, universal grounding or priority over existing abstention research.

## References and source status

1. Bo Liu, Li-Ming Zhan, Li Xu, Lin Ma, Yan Yang and Xiao-Ming Wu. 2021. *SLAKE: A Semantically-Labeled Knowledge-Enhanced Dataset for Medical Visual Question Answering*. ISBI. [Paper](https://arxiv.org/abs/2102.09542). Primary annotations and split design; full paper inspected.
2. Jason J. Lau, Soumya Gayen, Asma Ben Abacha and Dina Demner-Fushman. 2018. *A dataset of clinically generated visual questions and answers about radiology images*. Scientific Data 5, 180251. [DOI](https://doi.org/10.1038/sdata.2018.251). VQA-RAD provenance; original-host full text/release inspection unavailable in this session, so current release rights/counts remain conditional.
3. Bo Liu, Ke Zou, Li-Ming Zhan, Zexin Lu, Xiaoyu Dong, Yidi Chen, Chengqiang Xie, Jiannong Cao, Xiao-Ming Wu and Huazhu Fu. 2025. *GEMeX: A Large-Scale, Groundable, and Explainable Medical VQA Benchmark for Chest X-ray Diagnosis*. ICCV, 21310–21320. [Publication](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_GEMeX_A_Large-Scale_Groundable_and_Explainable_Medical_VQA_Benchmark_for_ICCV_2025_paper.html). Direct region-grounded benchmark; paper and project inspected.
4. T. Yu, Z. Tong, J. Yu and K. Zhang (author initials as provided by the publisher citation). 2025. *Fine-grained Adaptive Visual Prompt for Generative Medical Visual Question Answering*. AAAI 39(9), 9662–9670. [DOI](https://doi.org/10.1609/aaai.v39i9.33047). Regional prompting overlap; publication metadata/abstract inspected, detailed implementation not reproduced.
5. Reza Khanmohammadi, Kundan Thind and Mohammad M. Ghassemi. 2026. *Adapt or Calibrate? How Local Labels Buy Certified Coverage in Medical VQA*. arXiv:2606.15910v3, preprint. [Full text](https://arxiv.org/html/2606.15910v3). Direct selective-prediction competitor and dependence/label-budget cautions; latest title/version checked.
6. Bowen Qu, Weixin Liu, Matthew Murrow, Matthew Burger, Xingyi Guo, Mihir Sachin Vaidya, Susannah L. Rose, Murat Kantarcioglu, Bradley A. Malin and Zhijun Yin. 2026. *CARE-MVLM: Counterfactual Abstention and Region-Grounded Evidence in Mammography Vision-Language Models*. medRxiv, not peer reviewed. [DOI](https://doi.org/10.64898/2026.09.23.26363835). Closest collision alert; metadata/abstract only, full manuscript inaccessible. Its reported performance is not relied upon.
7. Microsoft. *BiomedCLIP-PubMedBERT_256-vit_base_patch16_224*, official checkpoint/model card. [Documentation](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224). Feature baseline, loading and intended-use evidence; no local execution. The card labels the model MIT; research-use guidance and upstream assets must also be checked.

Source checks were performed on 31 October 2026. No patient data were accessed, no clinical ground truth was invented, and no risk-coverage result is reported as already achieved. Advisor decisions needed: adequacy of the incremental comparison, reviewer availability, eligible one-modality sample and acceptability of a checked-region-assisted primary study.
