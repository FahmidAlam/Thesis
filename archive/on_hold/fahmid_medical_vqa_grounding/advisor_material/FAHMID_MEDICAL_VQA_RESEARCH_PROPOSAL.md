# Spatial Grounding and Selective Abstention for Medical Visual Question Answering

*"At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?"*

## 1. Introduction

Medical Visual Question Answering (Medical VQA) integrates computer vision and natural-language processing to answer clinical and anatomical questions about medical images. A typical system takes a medical image and a textual query as input, relates the query to visible anatomical features, and generates an answer. Modern biomedical vision-language models provide pretrained multimodal representations that support this task without requiring full end-to-end training from scratch, as demonstrated by architectures such as PubMedCLIP ([Eslami, Meinel and de Melo, 2023](https://aclanthology.org/2023.findings-eacl.88/)).

However, generating a plausible or linguistically correct answer does not guarantee that the model relied on appropriate visual evidence. Existing research on grounded Medical VQA shows that models frequently exploit linguistic correlations or irrelevant image features rather than true pathological or anatomical cues ([Nguyen et al., 2025](https://doi.org/10.24963/ijcai.2025/853)). In this proposal, **spatial grounding** refers to identifying and verifying the image region relevant to a given question. Importantly, highlighting an anatomical region alone does not prove medical reasoning; it must be demonstrably linked to the model's answer generation.

To address this challenge, the proposed research couples spatial grounding with **selective abstention**—the capacity of a system to withhold an answer when its decision criteria are not satisfied. Selective VQA frameworks systematically balance question coverage (the proportion of answered questions) against error risk (the error rate among accepted answers) ([Whitehead et al., 2022](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960146.pdf)). This study investigates whether an evidence-consistency signal derived from relevant image regions improves answer-or-abstain decisions compared with conventional answer confidence, particularly when images undergo controlled quality degradation.

## 2. Problem Statement

Medical VQA models are known to output incorrect answers with high confidence, while conversely producing correct answers based on superficial textual priors rather than genuine visual evidence. Recent studies distinguish model correctness from visual grounding, demonstrating that confidence in an answer does not imply that the image was meaningfully utilized ([Khanmohammadi, Thind and Ghassemi, 2026, preprint](https://arxiv.org/html/2606.15910v3)).

Conventional selective abstention relies solely on output confidence or prediction entropy. However, confidence-only mechanisms fail to examine whether modifying question-relevant visual evidence alters the model's prediction differently from modifying irrelevant background regions. At the same time, naive region-based methods can introduce false security if the region mapping is inaccurate, if segmentation annotations leak answer information, or if the model responds merely to artificial masking artifacts. A rigorous evaluation requires verified region mappings, equal-area control interventions, and a common candidate-answer baseline.

The central research question of this study is: **At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?** Here, *answer coverage* is defined as the proportion of evaluated questions answered rather than withheld. Evaluating methods at matched coverage ensures that a technique does not appear superior simply by rejecting a larger volume of questions.

## 3. Motivation

Recent literature in grounded vision-language models highlights the necessity of evaluating answer-evidence relationships directly, rather than assuming that fluent text generation or post-hoc attention maps signify sound reasoning ([Nguyen et al., 2025](https://doi.org/10.24963/ijcai.2025/853)). In high-stakes medical contexts, the ability to withhold an answer when visual support is dubious or inconsistent is far safer than issuing an ungrounded guess.

A critical dimension of this problem is model calibration. Confidence calibration techniques, such as temperature scaling, rescale predicted probabilities against observed empirical accuracy on a held-out validation set ([Guo et al., 2017](https://proceedings.mlr.press/v70/guo17a.html)). While calibration aligns aggregate probabilities, it does not certify individual prediction correctness or verify visual evidence use. Benchmarking a region-consistency rule against both raw and calibrated confidence is therefore necessary to provide a sound comparative baseline.

Furthermore, real-world clinical imaging frequently exhibits variability in acquisition and display quality. Medical image artifacts and degradations have been shown to degrade vision-language performance unpredictably across modalities ([Cheng et al., 2025](https://doi.org/10.1038/s41746-025-02108-w)). Evaluating selective abstention under controlled noise and contrast transformations provides a principled test of system stability.

This project is well-suited for an undergraduate CSE thesis: it poses a falsifiable, bounded research question, employs reproducible computational benchmarks, and relies on accessible pretrained models. Its objective is not to deploy an autonomous diagnostic system, but to establish rigorously whether and when spatial consistency provides actionable information for safe model abstention.

## 4. Specific Objectives

1. **Establish** a controlled Medical VQA pipeline using pretrained biomedical vision-language representations and lightweight adaptation on verified, visually answerable questions.
2. **Quantify** candidate-answer consistency by measuring model sensitivity under relevant-region perturbations compared against equal-area irrelevant-region and random-region controls.
3. **Compare** confidence-only abstention against region-consistency-guided abstention on identical candidate answers across matched coverage levels using accepted-answer error and risk-coverage curves.
4. **Evaluate** the robustness and abstention stability of both refusal mechanisms under controlled synthetic image noise and contrast degradations.

## 5. Application

The proposed research delivers an experimental reliability-assessment framework for evaluating whether Medical VQA predictions are grounded in observable image evidence. The practical uses of this research framework are detailed in Table 1.

**Table 1: Research and Practical Applications**

| Application | Possible Use |
|---|---|
| Medical VQA reliability evaluation | Serves as an offline benchmarking testbed to audit whether pretrained vision-language models answer from relevant visual evidence or linguistic shortcuts. |
| Evidence-aware answer assessment | Allows researchers to inspect candidate answers alongside targeted regional interventions to verify that predictions depend on corresponding anatomy. |
| Selective refusal in medical AI systems | Provides decision rules that withhold candidate answers when visual support is absent or inconsistent, reducing the incidence of silent, confidently wrong errors. |
| Human-supervised medical AI research | Establishes prototype workflows where ungrounded or ambiguous cases are systematically flagged for human expert review rather than released autonomously. |
| Medical AI robustness assessment | Evaluates the degradation of answer accuracy and refusal consistency under controlled image noise and contrast shifts, establishing operational limits of models. |

These applications represent prototype evaluation methodologies for academic research. This undergraduate system is not an autonomous diagnostic medical device, does not replace qualified radiologists, and does not provide independent clinical care.

## 6. Sample Input, Output and Expected System Behaviour

The system processes a medical image (such as an axial computed tomography slice) and a closed-ended natural-language question regarding visible anatomy. The system produces a candidate answer, retrieves the verified relevant anatomical region, applies controlled regional perturbations, computes consistency and confidence metrics, and makes an answer-or-abstain decision based on prespecified decision criteria.

The primary outputs recorded during evaluation comprise:
- The candidate answer and its raw and calibrated confidence scores.
- The relevant anatomical region identifier and spatial coordinates.
- The region-consistency score derived from relevant versus control perturbations.
- The final decision: release candidate answer or abstain.
- A rule-based justification for refusal (e.g., inconsistent regional evidence or insufficient contrast).

Table 2 illustrates the expected behaviour across two hypothetical cases.

**Table 2: Illustrative System Inputs, Processing, and Expected Outputs**

| Component | Example A: Sufficient Visual Evidence | Example B: Insufficient or Inconsistent Evidence |
|---|---|---|
| Input Image | A clear abdominal CT slice with liver and spleen distinctly visible | An abdominal CT slice degraded by low contrast where organ boundaries are ambiguous |
| Question | “Which is larger in this image, the liver or the spleen?” | “Which is larger in this image, the liver or the spleen?” |
| Candidate Answer | “Liver” | “Liver” (potentially predicted with elevated confidence) |
| Relevant Region | Verified segmentations of both liver and spleen, evaluated jointly | The same anatomical targets, with their visual evidence less distinguishable |
| Consistency Assessment | Perturbing the relevant organs produces a substantial score drop compared to control perturbations; acceptance criteria satisfied | Perturbing the relevant organs produces minimal score drop or matches control perturbations; consistency criterion fails |
| Expected Decision | Release the candidate answer (“Liver”) | Withhold answer and issue refusal notice: “Candidate answer withheld due to insufficient visual evidence consistency” |

These examples represent intended conceptual behaviour under controlled evaluation rather than guaranteed clinical inferences or medical diagnoses.

## 7. Procedure and Workflow

The research methodology is structured into seven sequential steps designed to evaluate spatial grounding and selective abstention in a controlled, reproducible manner.

- **Step 1 — Dataset Selection and Preparation:** We select the SLAKE Medical VQA dataset as the primary benchmark because it combines bilingual clinical question-answer pairs with validated organ segmentation masks ([Liu et al., 2021](https://arxiv.org/pdf/2102.09542)). We restrict the experimental cohort to English axial computed tomography (CT) images and closed-ended questions answerable strictly from visible anatomy, partitioning samples into strictly image-disjoint subsets to prevent data leakage.
- **Step 2 — Relevant Region Identification:** We establish ground-truth question-relevant regions by mapping each selected query to its corresponding anatomical masks using an approved anatomical dictionary and qualified review ([Nguyen et al., 2025](https://doi.org/10.24963/ijcai.2025/853)). This verified mapping isolates the role of visual evidence without introducing the confounding detection errors of an auxiliary automated localization model.
- **Step 3 — Medical VQA Model Preparation:** We adapt a pretrained biomedical vision-language backbone, such as BiomedCLIP ([Eslami, Meinel and de Melo, 2023](https://aclanthology.org/2023.findings-eacl.88/)), by freezing its multimodal feature encoders and training a lightweight classification head on our training partition. This model generates candidate answers and baseline probability distributions for all evaluation samples.
- **Step 4 — Region-Consistency Assessment:** We assess the empirical visual support for each candidate answer by applying controlled perturbations to the relevant anatomical region and comparing the resulting score drop against equal-area irrelevant-region and random-region controls. The differential sensitivity between the relevant region and the control interventions provides the quantitative region-consistency metric.
- **Step 5 — Selective Abstention Mechanism:** We implement an answer-or-abstain decision rule combining region-consistency metrics and prediction confidence, benchmarking it directly against conventional confidence-only and temperature-calibrated thresholds ([Guo et al., 2017](https://proceedings.mlr.press/v70/guo17a.html)). All decision thresholds and weighting parameters are calibrated exclusively on a held-out development partition.
- **Step 6 — Robustness Evaluation:** We evaluate system stability by subjecting test images to declared synthetic Gaussian noise and contrast transformations ([Cheng et al., 2025](https://doi.org/10.1038/s41746-025-02108-w)). We recompute candidate answers, confidence scores, and region-consistency metrics on degraded inputs to determine whether region-guided abstention maintains reliable error reduction under visual degradation.
- **Step 7 — Result Evaluation:** We compare the abstention approaches by computing accepted-answer error across matched answer coverage levels and plotting empirical risk-coverage curves ([Whitehead et al., 2022](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960146.pdf)). This evaluation directly tests whether region consistency achieves superior error suppression compared to confidence alone without penalizing coverage.

The procedural workflow is illustrated in the flowchart diagram below:

```mermaid
flowchart TD
    Start([Start]) --> ProcA["Process A: Medical VQA & Grounding Pipeline<br/>• SLAKE CT dataset with image-disjoint splits<br/>• Ground-truth anatomical region mapping<br/>• Pretrained BiomedCLIP & lightweight head<br/>• Perturb relevant vs. control regions (Steps 1–4)"]
    ProcA --> Cond{"Condition P<br/>Consistency Met?"}
    Cond -- Yes --> ProcB["Process B: Release Candidate Answer<br/>• Regional consistency criterion satisfied<br/>• Candidate accepted in coverage cohort"]
    Cond -- No --> ProcC["Process C: Selective Abstention<br/>• Withhold candidate answer<br/>• Log rule-based refusal justification"]
    ProcC --> ProcD["Process D: Robustness & Evaluation<br/>• Synthetic noise & contrast transformations<br/>• Matched-coverage risk analysis (Steps 6–7)"]
    ProcD --> EndNode([End])
    ProcB --> EndNode
```

## 8. Expected Outcome

The primary outcome of this research is a functional, reproducible experimental pipeline that evaluates Medical VQA predictions through coupled spatial grounding and selective abstention. Concrete technical artifacts will include the adapted answer classifier, the question-to-region mapping schema, the regional perturbation suite, and reproducible evaluation scripts for risk-coverage analysis.

Scientifically, the study will provide empirical evidence regarding whether region-consistency metrics reduce accepted-answer error relative to standard and calibrated confidence at matched coverage. Depending on the experimental findings, the proposed method may demonstrate clear reliability advantages, marginal improvements, or specific vulnerability to intervention artifacts and language biases. Under synthetic image degradation, the evaluation will characterize how visual noise impacts both confidence calibration and regional sensitivity. No guaranteed performance metrics or diagnostic accuracies are promised.

## 9. Impact and Potential Contribution to Society

The societal value of this undergraduate research lies in advancing methodologies for safer, more accountable medical artificial intelligence. Current vision-language systems risk delivering fluent, confidently incorrect answers that can mislead users. By establishing mechanisms that prioritize evidence verification and permit selective abstention, this research promotes a cautious approach to automated medical analysis.

The direct contribution is an open, reproducible framework that demonstrates when an AI system should withhold an answer due to insufficient visual support. This aligns with human-in-the-loop healthcare principles, where automated tools support rather than supplant human clinical judgment. The work does not attempt clinical diagnosis, patient management, or commercial deployment; instead, it provides scientific evidence on the technical feasibility of safer abstention in multimodal medical AI.

## 10. Applications

The methods developed in this study support several research and translational applications across computer vision and medical informatics:

- **Model Auditing and Diagnostic Testing:** The framework serves as an analytical harness for researchers to detect shortcut learning, hallucination, and spurious correlations in medical vision-language backbones.
- **Evidence-Based Abstention Benchmarks:** The experimental protocol provides a standardized benchmark for comparing selective prediction algorithms in multimodal medical domains.
- **Future Human-in-the-Loop Clinical Interfaces:** In prospective deployments subject to clinical validation, the abstention mechanism could act as an automated triage filter, routing ambiguous or ungrounded queries to expert radiologists while passing verified answers.
- **Multimodal Educational Platforms:** The regional consistency inspection tool can be utilized in academic environments to demonstrate the inner mechanisms and potential failure modes of vision-language models to students and researchers.

These applications strictly describe experimental research systems and long-term research directions; autonomous medical intervention and unvalidated clinical usage remain outside the scope of this project.

## 11. Conclusion

This research investigates whether spatial grounding and region-consistency assessment can enhance selective abstention in Medical Visual Question Answering. By addressing the critical distinction between generating a plausible answer and relying on authentic visual evidence, the project tackles a fundamental reliability bottleneck in multimodal medical AI.

The proposed approach integrates pretrained biomedical vision-language representations, lightweight answer adaptation, verified anatomical region mappings, controlled regional interventions, and matched-coverage selective decision rules. Robustness testing under synthetic noise and contrast degradation further ensures an evaluation of operational stability. The expected outcome is a rigorous, reproducible assessment of whether regional consistency offers a dependable mechanism for withholding unsupported answers, contributing to the development of safer, human-supervised medical vision-language technologies.
