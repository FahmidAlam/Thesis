# Spatial Grounding and Selective Abstention for Medical Visual Question Answering — Master Thesis Handbook

**Student:** Fahmid Alam | **Owner:** Fahmid (Topic B)  
**Approved Title:** *Spatial Grounding and Selective Abstention for Medical Visual Question Answering*  
**Approved Central Research Question:** *"At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?"*  
**How This Handbook Is Organized:**
- **Part A — Plain-English Advisor Speech & Q&A:** Everyday language pitch, "Thumb on the Scan" analogy, whiteboard example, Q&A cheat-sheet, and pre-meeting checklist.
- **Part B — Clean Submission-Ready Proposal (`Sections 1–11`):** Standalone, jargon-free formal thesis proposal structured after `Fahmid.pdf` (no hardware or literature clutter).
- **Part C — Internal Research & `Q1/Q2` Execution Playbook:** Audited literature synthesis (2017–2026), streamlined `E1–E5` architecture, Gate 0 GPU workflow (`RTX 5060 Ti`), 4–6 month schedule, and `Q1/Q2` journal matrix.

---

# Part A: Plain-English Advisor Speech & Q&A (No Difficult Jargon)

## A.1 Your 30-Second Opening Hook (Say This First)

> *"Sir/Ma'am, my thesis is about teaching Medical AI **when to stay quiet and say 'I am not sure.'***
>
> *Today, a medical AI can look at a CT or X-ray scan and answer questions like 'Which organ is larger, the liver or the spleen?' The danger is that even when the AI gives a 90%–95% confident answer, it often guessed from common words in the question, or stayed confident on a blurry, low-contrast scan.*
>
> *Before trusting the AI's answer, our thesis runs a simple **'cover-up check'**: we gently blur or blend the organ the question asks about, and compare that to hiding an unrelated spot of the exact same size. If hiding the real organ shakes the AI's answer much more than hiding the random spot, the AI was genuinely looking at the scan—so we release the answer. If hiding the real organ makes almost no difference, the AI was guessing—so our system withholds the answer for a human doctor to check.*
>
> *Our question is simple and fair: if two safety rules are allowed to answer the exact same number of questions—say 75 out of 100—does our organ cover-up switch catch more mistakes than just trusting the AI's confidence score, both on clear scans and on noisy or low-contrast scans?"*

## A.2 The 25-Second "Thumb on the Scan" Story

> *"Imagine a medical student taking an oral exam with a CT scan on the screen. You ask: **'Which is bigger, the liver or the spleen?'** The student quickly says: **'Liver! 95% sure.'***
>
> *Now you place your thumb over the liver and ask the exact same question again:*
> - *If **Student A** hesitates and drops to 40% confidence, they were actually reading the scan.*
> - *If **Student B** still says **'Liver! 95% sure!'** even though the liver is covered, you just caught them guessing from textbook memory without looking.*
>
> *We turn that thumb test into an automated mathematical safety switch."*

## A.3 Complete 2–3 Minute Spoken Explanation

1. **The Real Problem:** *"Most medical AI projects only chase slightly higher average accuracy. The bigger danger is silent high-confidence mistakes—giving a wrong medical answer while sounding 90%+ confident, or guessing right from question phrasing without looking at the scan. Even standard confidence tuning only adjusts averages; it cannot tell if an AI relied on the right organ on a specific scan."*
2. **Our Sharp, Realistic Goal:** *"We are not building a hospital diagnostic app or replacing doctors. We test one crisp, falsifiable question: on the exact same AI predictions, does checking **region consistency** make the AI's **answer-or-refuse** decision safer than **confidence alone** at the exact same coverage rate—and does that advantage survive noise and lower contrast?"*
3. **Five Simple Steps in Our Pipeline:**
   - **Clean Public Datasets:** Start with `SLAKE` (Axial CT primary; MRI and Chest X-ray evaluated separately) plus `VQA-RAD` for extra mask-free testing. Keep all questions and noisy copies of any scan/patient strictly in the same split (zero leakage), and exclude trivia questions that do not need the image.
   - **Two Ways to Check Regions (With and Without Doctor Masks):** `Track A` uses verified `SLAKE` organ masks as a clean upper yardstick; `Track B` trains an automatic region finder strictly on the training split so test-time checking works **without** manual masks.
   - **Gentle Blurring + Equal-Size Control Spots:** Compare smooth Gaussian blur and feathered tissue blending (to avoid harsh box-edge tricks) against covering an unrelated organ or random spot of the exact same size—proving reliance on the *right* organ.
   - **Frozen Baselines First, Targeted Fine-Tuning Second:** Test a question-only shortcut check and fast frozen encoders (`BiomedCLIP`, `PubMedCLIP`, `CLIP ViT-B/16`), plus one compact open medical VLM and a targeted fine-tuning ablation on our RTX 5060 Ti desktop to test whether adaptation raises accuracy while worsening overconfidence.
   - **Fair Calibration & Quality Stress Tests:** Combine confidence and region consistency *before* setting decision thresholds on a separate calibration split, then evaluate across clean scans, added noise, and reduced contrast.
4. **Honest Wrap-Up:** *"For pre-defence, our literature synthesis, clean splits, and fast frozen baselines will be ready. We commit to reporting the exact truth—showing clearly both where spatial checks catch silent errors and any cases where calibrated confidence matches them or perturbation artifacts interfere."*

## A.4 Whiteboard Walkthrough & Plain-Word Translations

**Table A1: Illustrative Example — Clear Scan vs. Blurry / Low-Contrast Scan** *(Conceptual example showing intended system behavior, not final measured results.)*

| Step | Case A: Clear Scan (Strong Visual Proof) | Case B: Low-Contrast Scan (Weak Proof) |
|---|---|---|
| **Scan & Question** | Clear CT slice + *"Which is larger, liver or spleen?"* | Same CT slice blurred/low-contrast so borders fade + same question |
| **Candidate Answer** | `"Liver"` (**90% confidence**) | `"Liver"` (**still 88% confidence** — dangerously high) |
| **Cover Target Organ** | Hiding liver & spleen drops confidence **90% → 48%** (**42% drop**) | Hiding liver & spleen barely moves confidence **88% → 84%** (**4% drop**) |
| **Cover Same-Size Random Spot** | Confidence stays **90% → 87%** (**3% drop**) | Confidence stays **88% → 85%** (**3% drop**) |
| **Safety Decision** | **Give Answer (`"Liver"`):** Big gap (`42%` vs. `3%`) confirms real visual reliance | **Abstain (`"I am not sure"`):** Target drop (`4%`) matches noise (`3%`), catching a risk confidence missed |

**Table A2: Hard Paper Terms Translated to Simple Spoken Language**

| Technical Phrase | Simple Spoken Translation |
|---|---|
| **Spatial Grounding** | Checking whether the AI actually looked at the right organ in the scan. |
| **Selective Abstention** | Letting the AI say *"I am not sure"* and hold back doubtful answers. |
| **Matched Answer Coverage** | Forcing every safety rule to answer the exact same share of questions (e.g., 75 out of 100) so comparisons stay fair. |
| **Selective Risk** | Mistake rate among only the answers the AI chose to release. |
| **Region-Consistency Score** | Confidence drop when hiding the right organ minus drop when hiding an equal-sized unrelated spot. |
| **Equal-Area Controls** | Hiding an unrelated spot of the exact same pixel size so we prove drops aren't just blur shock. |
| **Language Priors / Shortcuts** | Guessing the answer from common question words without reading the image. |
| **Calibration / Conformal Thresholds** | Using a separate prep split to mathematically set safe confidence cutoffs before seeing test scans. |

## A.5 Top Advisor Q&A Cheat-Sheet

| Possible Advisor Question | Clear, Confident Answer |
|---|---|
| **"Are you chasing accuracy records or building a clinical tool?"** | "No. It is an offline reliability study testing when spatial evidence makes a *refusal switch* safer at the same answer coverage—never an autonomous diagnostic system." |
| **"How does it work at test time without doctor-drawn masks?"** | "Track A uses verified `SLAKE` masks as an ideal upper bound, while Track B uses an automatic region finder learned strictly on the training split—so test-time checking needs zero human masks." |
| **"Didn't 2025–2026 grounding/calibration papers (`LobA`, `COLM 2026`, `Adapt or Calibrate?`) solve this?"** | "`LobA` (IJCAI 2025) localizes regions to improve *answer accuracy*, whereas `COLM 2026` and `Adapt or Calibrate?` calibrate confidence scores or swap whole images. We directly include calibrated confidence and hallucination cues as baselines to test whether equal-area spatial sensitivity still reduces *refusal errors* under clear and degraded scans." |
| **"Why combine confidence and region score before conformal calibration?"** | "Recent 2026 conformal evidence work showed post-hoc image checks break statistical risk bounds if applied *after* calibration. Folding confidence and region consistency into one score *before* calibration on the calibration split keeps the risk math valid." |
| **"Won't blurring create fake edges that fool the model?"** | "We control for that using smooth Gaussian blur + feathered local tissue-mean filling (alongside zero-masking as a reference), compared against equal-area unrelated organs, random spots, and whole-image perturbations." |
| **"What if your hardware or small CT counts become a bottleneck?"** | "Frozen `BiomedCLIP`/`PubMedCLIP` baselines run fast on minimal hardware and lock in our safe pre-defence milestone. We evaluate CT, MRI, and Chest X-ray separately across `SLAKE` plus `VQA-RAD`, and run `Gate 0` on our RTX 5060 Ti before sizing the compact VLM + LoRA test." |
| **"What if region consistency doesn't beat calibrated confidence everywhere?"** | "The test is strictly falsifiable: proving *when* spatial checking saves errors (e.g., contrast loss) versus *when* calibrated confidence matches it or blur artifacts mislead models is a publishable finding." |

## A.6 Three Core Commitments Before Your Meeting
1. **Zero Data Leakage:** Strict patient/image-grouped splits and visually answerable closed-ended questions (`SLAKE` CT primary + MRI/Chest X-ray separate + `VQA-RAD`).
2. **Practical Scope:** Ready-made frozen medical encoders first, lightweight fine-tuning comparison second, plus strict equal-sized controls.
3. **Honest Outcome:** Not a clinical diagnostic device—an open, reproducible safety study showing when checking *where* Medical AI looks catches silent mistakes.

---

# Part B: Clean Formal Thesis Proposal (Standalone Submission Style)

*The standalone, plain-academic `11`-section proposal below preserves the structure of `Fahmid.pdf` while fixing its gaps (adding Track B mask-free checking, multi-encoder/VLM comparison, soft equal-area controls, cross-modality checks, and calibrated matched-coverage evaluation) without extra schedule, GPU, or citation clutter.*

### Spatial Grounding and Selective Abstention for Medical Visual Question Answering

*"At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?"*

#### 1. Introduction
Medical Visual Question Answering (Medical VQA) combines computer vision and language understanding to answer clinical and anatomical questions about medical scans, such as CT slices, MRIs, and chest X-rays. A typical system takes a medical image and a question, locates the relevant body structure, and produces an answer. Modern pretrained biomedical models—such as PubMedCLIP, BiomedCLIP, and compact open vision-language models—already capture general relationships between medical images and clinical text, allowing their reasoning to be studied without training a massive model from scratch.

However, producing a fluent or high-confidence answer does not prove that a model actually inspected the right anatomical region. Models frequently exploit statistical word habits in questions or background priors rather than true visual evidence. While some methods train models to localize regions before answering to raise accuracy, knowing where to look and knowing when to withhold an unsafe answer remain distinct challenges.

To address reliability directly, this thesis connects **spatial grounding** (verifying whether the candidate answer actually depends on the relevant anatomical region) with **selective abstention** (allowing the system to say *"I am not sure"* and hold back dubious answers). In selective VQA, two core quantities matter together: **answer coverage** (proportion of questions answered rather than skipped) and **accepted-answer error** (error rate among released answers). This study examines whether region-consistency refusal reduces errors compared with confidence alone across both clean scans and scans experiencing controlled noise or contrast drops.

#### 2. Problem Statement
Medical VQA systems fail quietly in two ways: they issue confident wrong answers (or lucky word-based guesses without reading the image), and their confidence scores often remain misleadingly high even when noise or reduced contrast obscures organ borders. Standard abstention rules rely solely on prediction probabilities or entropy; even rescaling probabilities on a development set (such as temperature scaling) aligns aggregate calibration without verifying whether an individual prediction depends on the correct organ.

Meanwhile, careless visual tests introduce confounding flaws—black-box masking creates unnatural sharp edges, and relying strictly on human-drawn masks during testing is unrealistic on unseen scans. A rigorous study requires:
- **Both verified masks and mask-free checking:** verified organ masks as a clean upper benchmark (*Track A*), alongside an automatic region finder learned strictly from training data for mask-free testing (*Track B*);
- **Equal-sized unrelated controls:** comparing perturbations on target organs against equal-area unrelated organs, random spots, and whole-image masking;
- **Fair matched-coverage benchmarking:** comparing all safety rules on identical candidate predictions while answering the exact same number of questions.

**Central Research Question:** *At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?*

#### 3. Motivation
In high-stakes medical contexts, issuing an incorrect answer with high confidence is far riskier than admitting uncertainty and leaving the case for human review. Most Medical VQA work focuses primarily on maximizing overall answer accuracy or visualizing attention regions after an answer is already given, leaving a clear conceptual gap: **confidence scores show how sure a model sounds, whereas region sensitivity tests whether its answer actually comes from the right visual evidence.**

Model calibration techniques rescale confidence probabilities so average accuracy aligns better across a dataset, yet two answers can carry identical calibrated confidence—one grounded in clear anatomy, and another guessed from a low-contrast scan where organ edges have faded. Testing both approaches under noise and contrast drops establishes whether spatial dependence catches silent errors overlooked by confidence scores. This bounded, falsifiable problem is ideal for an undergraduate CSE thesis without claiming autonomous clinical deployment.

#### 4. Specific Objectives
1. **Build Clean, Leakage-Free Datasets:** Prepare visually answerable closed-ended questions across SLAKE (Axial CT primary; MRI and Chest X-ray evaluated separately) and VQA-RAD (mask-free external check), keeping all questions and degraded copies of any patient/scan strictly in the same split.
2. **Test Two-Track Spatial Grounding With Equal-Area Controls:** Measure answer probability drops under gentle target-organ perturbation versus equal-sized unrelated organs, random spots, and whole-image controls across verified masks (*Track A*) and an automatic mask-free localizer (*Track B*).
3. **Compare Refusal Rules Fairly at Matched Coverage:** Combine confidence and region consistency on a held-out calibration split prior to threshold setting, benchmarking against raw confidence, entropy, and calibrated confidence on identical predictions.
4. **Evaluate Quality Drops and Model Adaptation:** Test abstention stability under synthetic Gaussian noise and contrast drops, comparing frozen encoders against lightweight fine-tuning.

#### 5. Application
This thesis delivers an open experimental framework for auditing visual evidence reliance and safer abstention in Medical VQA, summarized in **Table B1**.

**Table B1: Research and Practical Applications**

| Application Area | Possible Use |
|---|---|
| **Visual Shortcut Auditing** | Checks whether models inspect relevant anatomy or guess from question wording. |
| **Safer Selective Refusal** | Holds back doubtful answers when visual support disappears or looks inconsistent. |
| **Human-Supervised Triage Research** | Demonstrates prototype workflows routing uncertain or faded scans for specialist inspection. |
| **Image-Quality Stress Testing** | Quantifies noise and contrast thresholds where answers and confidence scores break down. |
| **Model Debugging & Education** | Provides clear visual cases illustrating genuine grounding versus masking-edge artifacts. |

*Scope Disclaimer:* Strictly an offline academic research study—not an autonomous medical device, not a substitute for radiologists, and not validated for clinical care.

#### 6. Sample Input, Output and Expected System Behaviour
For each scan and closed-ended visual question, the framework records candidate answer, raw and calibrated confidence scores, target anatomical region (Track A verified or Track B auto-located), region-consistency score, and final decision (**Release Answer** or **Abstain**) with a plain reason. **Table B2** illustrates intended conceptual behavior (expected protocol behavior, not empirical results).

**Table B2: Illustrative System Inputs, Processing, and Expected Outputs**

| Component | Case A: Clear Scan (Strong Support) | Case B: Low-Contrast Scan (Weak Support) |
|---|---|---|
| **Input Image** | Clear abdominal CT slice with visible liver & spleen | Same CT slice made blurry/low-contrast with unclear borders |
| **Question** | *"Which is larger in this image, the liver or the spleen?"* | *"Which is larger in this image, the liver or the spleen?"* |
| **Candidate Answer** | `"Liver"` (90% confidence) | `"Liver"` (still 88% confidence — dangerously high) |
| **Target Region** | Liver and spleen regions (Track A verified / Track B auto) | Same target areas, visually indistinct |
| **Cover-Up Check** | Hiding liver/spleen drops confidence (`90% → 48%`); equal unrelated spot barely changes it (`90% → 87%`) | Hiding liver/spleen barely affects confidence (`88% → 84%`), matching unrelated spot (`88% → 85%`) |
| **Expected Decision** | **Release Answer (`"Liver"`):** Clear regional dependence | **Abstain (`"Candidate answer withheld"`):** Catches ungrounded risk missed by confidence |

#### 7. Procedure and Workflow
1. **Step 1 — Leakage-Free Dataset Preparation:** Select visually answerable closed-ended questions from SLAKE (Axial CT primary; MRI & CXR separate) plus VQA-RAD external check; exclude non-visual trivia and split strictly by patient/source image into disjoint train, calibration, and test splits.
2. **Step 2 — Two-Track Region Identification:** *Track A* maps questions to verified SLAKE masks (keyword dictionary + careful review of ambiguous links). *Track B* predicts target regions automatically from image and question using only training data.
3. **Step 3 — Baseline Models and Adaptation Comparison:** Evaluate a question-only shortcut baseline, frozen biomedical models (PubMedCLIP, BiomedCLIP, compact open VLM with lightweight head), and a lightweight fine-tuning comparison to examine accuracy vs. overconfidence shifts.
4. **Step 4 — Gentle Perturbations and Equal-Area Controls:** Test smooth Gaussian blur and soft local tissue-mean fill (alongside standard masking to inspect box-edge artifacts) against equal-area unrelated organs, random patches, whole-image masking, and mask-geometry controls.
5. **Step 5 — Combined Calibration and Decision Rules:** Combine confidence and region consistency on the held-out calibration split *before* threshold setting; compare against raw max probability, entropy, and calibrated confidence (e.g., temperature scaling).
6. **Step 6 — Controlled Noise and Contrast Stress Tests:** Evaluate frozen models and thresholds under clean inputs, mild synthetic Gaussian noise, and contrast reductions (explicitly framed as controlled laboratory stress checks).
7. **Step 7 — Matched-Coverage Evaluation and Failure Analysis:** Evaluate accepted-answer error across matched coverage rates, plot risk-coverage curves across cohorts, and document both successes and failure cases openly.

```
+-----------------------------------------------------------------------------+
| 1. Data & Splits: SLAKE (CT primary; MRI & CXR separate) + VQA-RAD         |
|    Patient/image-grouped splits; closed-ended visual questions only        |
+--------------------------------------+--------------------------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------+
| 2. Models: Question-Only | Frozen PubMedCLIP / BiomedCLIP / Compact VLM    |
|            + Lightweight Fine-Tuning Comparison                            |
+--------------------------------------+--------------------------------------+
                                       |
                +----------------------+----------------------+
                |                                             |
                v                                             v
+-------------------------------+             +-------------------------------+
| 3A. Track A (Verified Masks)  |             | 3B. Track B (Auto Finder)     |
| Diagnostic upper bound        |             | Mask-free at test time        |
+---------------+---------------+             +---------------+---------------+
                |                                             |
                +----------------------+----------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------+
| 4. Gentle Perturbations & Controls: Soft Blur & Tissue Fill vs. Equal-Area |
|    Unrelated Organ, Random Spot, Whole-Image & Mask-Geometry Controls      |
+--------------------------------------+--------------------------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------+
| 5. Combined Score & Calibration (Held-Out Calibration Split Only)          |
+---------------+---------------------------------------------+---------------+
                | Consistency Met (Yes)                       | Fails (No)
                v                                             v
+-------------------------------+             +-------------------------------+
| Release Candidate Answer      |             | Selective Abstention          |
| (Accepted in coverage cohort) |             | (Withhold & record reason)    |
+---------------+---------------+             +---------------+---------------+
                |                                             |
                +----------------------+----------------------+
                                       |
                                       v
+-----------------------------------------------------------------------------+
| 6-7. Stress Tests & Evaluation: Clean, Noise & Contrast Drops ->           |
|      Matched-Coverage Error, Risk-Coverage Curves & Failure Analysis       |
+-----------------------------------------------------------------------------+
```

#### 8. Expected Outcome
Deliverables comprise leakage-free image-question-region manifests, implementations of Track A and Track B abstention rules, a multi-perturbation control suite, and reproducible risk-coverage scripts. Scientifically, the study determines whether spatial checking reduces accepted errors over raw/calibrated confidence at matched coverage across clean and degraded scans, reporting positive, modest, or null outcomes candidly.

#### 9. Impact and Potential Contribution to Society
Promotes safer, human-supervised medical AI by intercepting fluent but visually unsupported guesses and routing uncertain scans back to specialists rather than forcing high-confidence outputs.

#### 10. Applications
Supports shortcut/hallucination auditing, equal-coverage selective prediction benchmarking, human-in-the-loop triage research prototypes (subject to future clinical validation), and academic visualization of model failure modes.

#### 11. Conclusion
Tests whether spatial region consistency strengthens selective abstention beyond confidence alone across clean, noisy, and low-contrast medical scans via clean two-track grounding, equal-area soft controls, fair calibration, and matched-coverage evaluation.

---

# Part C: Personal `Q1/Q2` Research & `E1–E5` Execution Playbook

## C.1 Mandatory Proposal Audit Fixes (From `Fahmid.pdf`)
- **Citation Bug Fixed:** Page 4 Step 3 of `Fahmid.pdf` misattributed *BiomedCLIP* to `(Eslami, Meinel and de Melo, 2023)`. Keep them separated strictly:
  - **PubMedCLIP:** Eslami, Meinel & de Melo (2023), *Findings of EACL 2023*.
  - **BiomedCLIP:** Zhang et al. (2025), *NEJM AI*, Vol. 2, No. 1 (`DOI: 10.1056/AIoa2400640`).
- **Three `Q1/Q2` Rejection Risks Eliminated:** (1) Oracle test-time mask circularity → solved via Track A vs. Track B localization-gap measurement; (2) Small CT-only single-backbone scope → solved via frozen multi-backbone ladder + compact open VLM + separated SLAKE CT/MRI/CXR + VQA-RAD; (3) Unaddressed 2025–2026 overlap → solved via explicit `E1` baselines and differentiation below.

## C.2 Technical Architecture & Five Clean Experiments (`E1–E5`)

```mermaid
flowchart TD
    Data["Leakage-Free Multi-Cohort Splits (~60/20/20 Patient/Image Grouped)<br/>SLAKE CT (Primary) | SLAKE MRI & CXR (Separate) | VQA-RAD (Track B External)"] --> Models
    Models["Model Ladder (Fixed Predictions Inside Each Tier)<br/>Anchors (3 seeds): Question-Only + Frozen BiomedCLIP / PubMedCLIP / CLIP ViT-B/16<br/>Compact Open VLM (RTX 5060 Ti Gate 0): Zero-Shot + Targeted LoRA Ablation"] --> Tracks
    Tracks["Two-Track Grounding (Never Mixed)<br/>Track A: Reviewed SLAKE Masks (Upper Bound)<br/>Track B: Trained Patch-Text Region Localizer (Mask-Free Test Time)"] --> Perturb
    Perturb["Multi-Perturbation & Control Suite<br/>Gaussian Blur, Feathered Local Tissue Fill, Zero-Mask<br/>vs. Equal-Area Irrelevant Organ, Random Spot, Whole-Image & Mask-Geometry"] --> Calib
    Calib["Fold Score BEFORE Split Conformal Risk Control (Calibration Split Only)<br/>Combined Selector f(conf, d_R - bar_d_U) -> Thresholds alpha in {0.05,0.10,0.15,0.20}"] --> Stress
    Stress["E1-E5 Evaluation Across Clean, Noise (sigma=0.01,0.03), Contrast (0.8,0.6)<br/>AURC, E-AURC, Risk@Matched-Coverage (v in [0.50,1.00], primary v=0.75),<br/>C@Risk, Phi_c, ECE/Brier, Track-B IoU/Pointing, 1000x Cluster Bootstrap 95% CIs"]
```

- **E1 — Confidence-Only Baselines:** Question-only shortcut ceiling, Raw Max Probability ($\max_y p(y|I,q)$), Negative Predictive Entropy ($-\sum p\log p$), Top-2 Margin ($p_{(1)} - p_{(2)}$), Temperature Scaling + question-type baseline, Whole-image perturbation score, and Hallucination-Aware Calibration (`HAC`)-style cues across 3 seeds.
- **E2 — Region-Consistency Refusal (`Track A` vs. `Track B`):** Compare verified `SLAKE` masks (`Track A`) vs. trained mask-free localizer $\hat{R}(I,q)$ (`Track B`) vs. region score $s = d_R - \bar{d}_U$ alone and combined selector $f(\text{conf}, s)$ on identical answers at matched coverage $v \in [0.50, 1.00]$ (primary pre-registered $v = 0.75$).
- **E3 — Split Conformal Risk Control (Learn-then-Test Style):** Combine confidence and region score **before** calibrating threshold $\hat{\lambda}$ on the held-out calibration split targeting $\alpha \in \{0.05, 0.10, 0.15, 0.20\}$ (preserving exchangeability on clean data per *Look Again Before You Abstain*, 2026); then measure empirical risk/coverage violations under degradation when exchangeability breaks.
- **E4 — Noise, Contrast, Cross-Modality & LoRA Shifts:** Evaluate Clean, Gaussian noise ($\sigma \in \{0.01, 0.03\}$ on $[0, 1]$ intensities), and Contrast drops ($0.8, 0.6$ about image mean) separately on SLAKE CT, MRI, Chest X-ray, and VQA-RAD (Track B). Run **one targeted RTX 5060 Ti LoRA ablation** on one compact open VLM (`Qwen2.5-VL-3B/7B` or `LLaVA-Med-7B`, sized after Gate 0 VRAM check), testing standard cross-entropy vs. lightweight counterfactual consistency loss (penalizing retention under target $R$ perturbation and shift under control $U$ perturbation). *Hypothesis:* tests if spatial checking adds more signal on 2D cross-sectional CT/MRI than overlapping CXR projections, and whether LoRA boosts accuracy while increasing overconfidence.
- **E5 — Perturbations, Metrics & Failure Analysis:** Compare Gaussian blur, feathered tissue-mean fill, and zero-masking across all 4 controls; report **AURC**, **E-AURC**, **Selective Risk at Matched Coverage** ($50\%–90\%$), **Coverage at Fixed Risk** ($C@5\%, C@10\%, C@15\%$), **Effective Reliability ($\Phi_c$)**, **ECE/Brier diagnostics**, **Track B Localization (`mIoU`, `Dice`, `Pointing-Game`)**, **1,000-sample patient/image-cluster bootstrap 95% CIs**, and qualitative visual error cases. *(Optional Month-1 extension: a bounded Chest X-ray subset of `HEAL-MedVQA` only if PhysioNet MIMIC-CXR credentialing + DUA complete cleanly early.)*

## C.3 Verified Literature & Competitive Landscape (2017–2026)

*Preprints are explicitly marked as unreviewed preprints.*

| Work & Authors | Venue / Status | Identifier | Key Finding & Our Exact Distinction |
|---|---|---|---|
| **Whitehead et al.** — *Reliable VQA: Abstain Rather Than Answer Incorrectly* | **ECCV 2022** (Peer-reviewed) | `arXiv:2204.13631` | Formalizes selective VQA risk-coverage and Effective Reliability ($\Phi_c$); proves raw softmax fails badly at low risk. |
| **Guo et al.** — *On Calibration of Modern Neural Networks* | **ICML 2017** (Peer-reviewed) | PMLR v70 | Standard Temperature Scaling; single-logit monotonic scaling preserves rank, so it cannot alter rank-based risk-coverage curves alone. |
| **Byun, Park, Corbeil & Ben Abacha** — *Overconfidence and Calibration in Medical VQA* | **COLM 2026** (Peer-reviewed) | COLM 2026 | Shows medical VLMs remain overconfident across scales; introduces Hallucination-Aware Calibration (`HAC`). We benchmark `E2` against calibrated/HAC-style cues under noise/contrast shifts. |
| **Nguyen et al.** — *Localizing Before Answering (HEAL-MedVQA & LobA)* | **IJCAI 2025** (Peer-reviewed) | `DOI: 10.24963/ijcai.2025/853` | Localizes CXR pathology before answering to boost accuracy (67K pairs; raw images require PhysioNet MIMIC-CXR DUA). Our thesis targets *selective abstention* at matched coverage across CT/MRI/CXR. |
| **Khanmohammadi, Thind & Ghassemi** — *Adapt or Calibrate?* | **arXiv Preprint** (v3 Oct 2026, unreviewed) | `arXiv:2606.15910v3` | Evaluates label budgets, probe adaptation, and whole-image replacement on SLAKE (natural-image selectors cover only 11.5% at 20% error vs. 37.6% adapted). We add *targeted organ vs. equal-area controls* at matched coverage. |
| **Look Again Before You Abstain** — *Budgeted Conformal Evidence Acquisition (BCEA)* | **arXiv Preprint** (2026, unreviewed) | arXiv 2026 | Proves checking extra visual evidence *after* conformal calibration breaks statistical risk guarantees unless folded into the score first—adopted directly in `E3`. |
| **Qu et al.** — *CARE-MVLM* | **medRxiv Preprint** (Sept 2026, unreviewed) | `DOI: 10.64898/2026.09.23.26363835` | Counterfactual lesion removal in mammography (`Qwen2.5-VL-7B`); flags synthetic reconstruction artifacts. We evaluate CT/MRI/CXR (`SLAKE` + `VQA-RAD`) with explicit equal-area organ controls, frozen-vs-LoRA comparison, and noise/contrast sweeps. |
| **Srinivasan et al.** — *ReCoVERR* | **Findings of ACL 2024** (Peer-reviewed) | ACL 2024, pp. 12935–12948 | Reduces over-abstention via LLM auxiliary sub-questions; we check spatial medical consistency without multi-turn LLM loops. |
| **Tayebati et al.** — *CAP: Conformalized Abstention Policies* | **ACML 2025** (Peer-reviewed) | ACML 2025 | RL-based conformalized abstention on general VLMs; our conformal score remains simple and spatial-grounding-driven. |
| **JMIR Scoping Review** — *MiTEC Trustworthiness Checklist* | **JMIR / PubMed** (2026, Peer-reviewed) | JMIR 2026 | Confirms formal calibration and image-reliance tests are rarely evaluated together in medical VLMs. |
| **Liu et al.** — *GEMeX* | **ICCV 2025** (Peer-reviewed) | CVF Open Access (pp. 21310–21320) | Large CXR region-grounded VQA benchmark (151K images; MIMIC-CXR gated). Reference for grounded CXR scale. |
| **Yu et al.** — *Fine-grained Adaptive Visual Prompt* | **AAAI 2025** (Peer-reviewed) | `DOI: 10.1609/aaai.v39i9.33047` | Shows fine-grained regional visual prompts boost generative accuracy (no selective abstention). |
| **Cheng et al.** — *Robustness of VLMs to Medical Image Artefacts* | **npj Digital Medicine** (Nov 2025, Peer-reviewed) | `DOI: 10.1038/s41746-025-02108-w` | Demonstrates unpredictable medical VLM degradation under image artifacts across modalities. |
| **Liu et al. (SLAKE) & Lau et al. (VQA-RAD)** | **ISBI 2021** / **Sci. Data 2018** | `arXiv:2102.09542` / `DOI: 10.1038/sdata.2018.251` | `SLAKE` (CC BY 4.0; 642 images: 282 CT + MRI/CXR, masks/tags); `VQA-RAD` (clinically generated radiology VQA, license-verified). |
| **Zhang et al. (BiomedCLIP) & Eslami et al. (PubMedCLIP)** | **NEJM AI 2025** / **EACL 2023** | `DOI: 10.1056/AIoa2400640` / ACL Anthology | Pretrained medical vision-language encoders (`ViT-B/16` PMC-15M vs. PubMed-tuned CLIP) fixed as core frozen baselines. |

## C.4 Hardware Protocol (`Gate 0`), 4–6 Month Timeline & Target `Q1/Q2` Venues

- **Hardware Gate 0:** Alongside regular personal development hardware, the available desktop workstation (**AMD Ryzen 7 7700, NVIDIA RTX 5060 Ti 16 GB VRAM, 16 GB System RAM**) requires Month-1 verification of free SSD disk, PyTorch/CUDA support, `nvidia-smi` memory fit, and access hours before launching VLM runs.
  - *With `16 GB` VRAM (plus `low_cpu_mem_usage=True` within 16 GB system RAM):* 4-bit QLoRA/LoRA fine-tuning + gradient checkpointing on compact 3B–7B VLM (sized carefully during Gate 0).
  - *If shared access or system-RAM limits constrain 7B runs:* Compact 2B–3B VLM 4-bit LoRA (`SmolVLM-2B`, `PaliGemma-3B`, or `Qwen2.5-VL-3B`) with gradient accumulation—or prioritize `BiomedCLIP`/`PubMedCLIP` + Track B localizer + Conformal Risk Control (clean **4-month fast-track option**).

**Table C1: 4–6 Month Execution Schedule (Pre-Defence Ready)**

| Month | Core Deliverables & Milestones | Contingency / Risk Gate |
|---|---|---|
| **Month 1** | Inspect SLAKE & VQA-RAD licenses/releases; fix `Fahmid.pdf` citations; recruit qualified mask reviewer; run **RTX 5060 Ti (16 GB) Gate 0 CUDA/fit pilot**. | If RTX 5060 Ti access is delayed or 16 GB system RAM constrains 7B loading, lock 2B–3B LoRA or frozen-feature caching fallback early. |
| **Month 2** | Complete question-region eligibility audit and strict patient/image-grouped splits across SLAKE CT, MRI, and X-ray; run Question-Only + frozen `BiomedCLIP`/`PubMedCLIP` CT baselines + control checks. | If manual mask review limits volume, lock verified clean CT core subset first and log exclusions transparently. |
| **Month 3** *(Pre-Defence)* | Present audited 2017–2026 literature & gap synthesis, complete `E1–E5` methodology, leakage-free manifests, hardware feasibility log, and baseline pilot curves. | Final VLM training is **not** required for pre-defence; baseline pilot logs prove readiness. |
| **Month 4** | Train Track B Automated Localizer (train split only) and execute compact VLM frozen + targeted LoRA ablation on RTX 5060 Ti; freeze checkpoints. | *4-Month Fast Track:* Prioritize Track B + `BiomedCLIP`/`PubMedCLIP` + `E3` Conformal Risk Control across modalities and defer large VLM LoRA. |
| **Month 5** | Run `E1–E5` matched-coverage curves, conformal clean/shift evaluations, `VQA-RAD` Track B transfer, multi-perturbation controls, noise/contrast sweeps, and 1,000x cluster bootstraps. | Preserve full predictions and report neutral/failure cases honestly alongside gains. |
| **Month 6** | Compile visual error-case gallery, release reproducible configs/manifests/scripts, finish B.Sc. thesis, and draft journal/arXiv manuscript. | Submit to strongest empirically supported Q1/Q2 venue below. |

**Table C2: Verified Target `Q1/Q2` Publication Fit**

| Journal | SJR Quartile | Publisher | Primary Reviewer Expectation |
|---|---|---|---|
| **Computers in Biology and Medicine** | **Q1** | Elsevier | Track B mask-free test, multi-backbone comparison, strict perturbation controls. |
| **Artificial Intelligence in Medicine** | **Q1** | Elsevier | Clean risk-coverage/conformal formulation and `COLM 2026` / `Adapt or Calibrate?` baselines. |
| **IEEE JBHI** | **Q1** | IEEE | Cross-modality breakdown (CT/MRI/CXR), bootstrap 95% CIs, failure-case gallery. |
| **Biomedical Signal Processing and Control** | **Q1** | Elsevier | Noise/contrast degradation profile and soft-boundary perturbation ablation. |
| **BMC Medical Imaging** / **JIIM** | **Q1** | Springer Nature | Human-in-the-loop triage framing, radiology error analysis, honest limitations. |
| **Diagnostics** / **Applied Sciences** | **Q2** | MDPI | Multi-modality empirical tables + qualitative CT/MRI error walk-throughs. |
| **PeerJ Computer Science** | **Q2** | PeerJ | Methodological/statistical rigor & reproducible open code (welcomes mixed/null results). |
