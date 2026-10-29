# Deep Novelty & Feasibility Audit: Age-Group and Gender Estimation from Bangla Handwriting
**Candidate Topic:** Age-Group and Gender Estimation from Offline Bangla Handwriting Across Institutions  
**Proposer / Owner:** Fahmid Alam  
**Reference Document:** `final shortlist by team members/Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md`  
**Academic Context:** Final-Year B.Sc. CSE Thesis (Two Semesters, Month-3 Pre-Defence)  
**Date of Audit & Literature Search Cutoff:** 28 October 2026  
**Status:** Canonical Deep-Dive Audit & Epistemic Verification  

---

## 1. Executive Summary & Audit Mandate

This document provides an exhaustive, evidence-backed novelty and feasibility audit of Fahmid Alam's personally preferred research proposal: **"Age-Group and Gender Estimation from Offline Bangla Handwriting Across Institutions"**.

As mandated by project rules:
1. The brief [`Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md`](file:///f:/Thesis/final%20shortlist%20by%20team%20members/Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md) is treated as a **starting hypothesis, not an authoritative truth**.
2. All major claims regarding prior work, dataset availability, sample counts, accuracy rates, and research gaps were independently verified against primary literature and official dataset repositories through 28 October 2026.
3. This topic is audited with **complete objectivity**, receiving no artificial grade inflation or preferential treatment simply because it is the student's personal favorite.

---

## 2. Exhaustive Literature & Primary Dataset Verification

The following seven cornerstone benchmarks and publications were retrieved, audited, and verified from primary sources:

```
+-------------------------------------------------------------------------------------------------------------------------+
|                                    CHRONOLOGICAL BANGLA HANDWRITING BENCHMARK MAP                                       |
+-------------------------------------------------------------------------------------------------------------------------+
|  2017: BanglaLekha-Isolated (Biswas et al., Data in Brief) ----> 166,105 characters, ages 6-28, Dhaka/Comilla           |
|  2018: Ekush Dataset (Rabby et al., RTIP2R / Springer) --------> 367,018 characters, 3,086 writers, demographic labels   |
|  2020: ICCCM 2020 Forensic Study (Rahman et al., ACM DL) ------> CNN on characters: Age 87.2%, Gender 55.8% (NEAR CHANCE) |
|  2021: BanglaWriting (Mridha et al., Data in Brief) -----------> 260 writers, natural pages, 21,234 words, age/gender  |
|  2024: EAAI Comprehensive Survey (Singla et al., Elsevier) ----> Across scripts: offline gender is noisy & weak          |
|  2026: BPS2025 Primary Script (Atique et al., Data in Brief) --> 24,420 chars, 500 children (ages 7-12), grade/site     |
|  2026: BDSHWA Online Biometrics (Mendeley Data, April 2026) ---> 29 writers, 100 Hz digitizer (pressure, velocity)      |
+-------------------------------------------------------------------------------------------------------------------------+
```

### 2.1 Detailed Primary Source Matrix

| Resource / Benchmark | Verified Citation & Identifiers | Modality & Scope | Participant & Sample Scale | Demographic Metadata | License & Access | Key Empirical Findings & Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BanglaLekha-Isolated** | Biswas et al., *Data in Brief* 12 (2017) 103–107. DOI: [`10.1016/j.dib.2017.03.035`](https://doi.org/10.1016/j.dib.2017.03.035) | Offline (Scanned 300 DPI), isolated basic characters, numerals & compounds (84 classes). | 166,105 curated images (initially 2,000 samples/class). | Writer age (6–28 years), gender, district (Dhaka, Comilla). | Public CC BY 4.0; Mendeley Data: `10.17632/hf6sf8zrkc.2` | Primarily designed for OCR. Demographic labels exist, but unique writer IDs are not consistently decoupled across isolated crops. |
| **Forensic Analysis of Bangla Letters** | Rahman et al., *ICCCM '20* (ACM, 2020) 130–134. DOI: [`10.1145/3411174.3411188`](https://doi.org/10.1145/3411174.3411188) | Offline character image classification using Deep Convolutional Neural Networks. | Evaluated subsets from BanglaLekha-Isolated. | Age group, Gender, Geographical District. | ACM Digital Library / ResearchGate verified. | **Directly evaluated the exact task.** Reported: Age accuracy **87.2%**, District accuracy **65.2%**, and Gender accuracy **55.8%**. The authors explicitly concluded that **gender classification from Bangla characters is near random chance**. |
| **Ekush Database** | Rabby et al., *RTIP2R 2018* (Springer CCIS 1037, 2019). Project: [GitHub `ShahariarRabby/ekush`](https://github.com/ShahariarRabby/ekush) | Offline isolated characters (122 classes: vowels, consonants, modifiers, compounds). | **367,018 images from 3,086 unique writers** (50% male, 50% female). | Gender, age group, home district, education level. | Public for research (GitHub / Kaggle). | Massive independent writer count ($N = 3,086$). Encodes demographic metadata in filenames. Most writer identification papers use it, but cross-institution generalization was not explicitly benchmarked. |
| **BanglaWriting** | Mridha et al., *Data in Brief* 36 (2021) 106633. DOI: [`10.1016/j.dib.2020.106633`](https://doi.org/10.1016/j.dib.2020.106633) | Offline natural single-page handwriting, unconstrained words and sentences. | 260 unique individuals; 21,234 words; 32,787 characters; 5,470 vocabulary. | Age, gender, writer ID, natural writing flaws (strikes, overwriting). | Public CC BY 4.0; Mendeley Data: `10.17632/r43wkvdk4w.1` | **Proves natural full-page Bangla handwriting is already collected.** Bounding boxes and Unicode transcriptions provided. $N = 260$ is modest for statistical generalization. |
| **Singla et al. Survey** | Singla, Maini, & Kumar, *Eng. Appl. of AI* 128 (2024) 107432. DOI: [`10.1016/j.engappai.2023.107432`](https://doi.org/10.1016/j.engappai.2023.107432) | Comprehensive academic survey covering Indic and non-Indic scripts. | Synthesizes $> 120$ handwriting biometrics papers. | Age, gender, handedness. | Peer-reviewed journal review. | Confirms that across handwriting scripts globally, **age estimation achieves reasonable accuracy due to neuromuscular development/decay**, whereas **offline gender estimation from static text is notoriously weak, inconsistent, and heavily prone to data leakage**. |
| **BPS2025** | Atique et al., *Data in Brief* 66 (March 2026) 112700. DOI: [`10.1016/j.dib.2026.112700`](https://doi.org/10.1016/j.dib.2026.112700) | Offline primary script (basic 50 characters + 10 digits). | 24,420 processed images from **500 young learners** (grades 2–5). | Age (7–12), gender, grade, school district. | Public CC BY 4.0; Mendeley Data: `10.17632/mt6jfkxprj.3` | Targets early handwriting development. Demonstrates severe collinearity: in primary schools, **age and school grade are almost 100% correlated**. |
| **BDSHWA** | Mendeley Data (Released 28 April 2026). DOI: [`10.17632/99t9jhvksv.1`](https://doi.org/10.17632/99t9jhvksv.1) | **Online / Dynamic Handwriting** (Wacom Cintiq 22 tablet at 100 Hz). | 1,338 samples from 29 university students (ages 20–26). | Age, gender, biometrics. | Public Mendeley Data CC BY 4.0. | **Fundamentally distinct modality.** Captures pen pressure, velocity, azimuth, and temporal trajectories. Proves that online handwriting contains rich dynamic signals that are physically absent from scanned flatbed images. |

---

## 3. Direct Answers to the 10 Mandatory Audit Questions

---

### Question 1: Has age/gender estimation from Bangla handwriting already been done? What exactly was done and what remains unproven?
- **Verified Verdict:** **YES. Direct age and gender estimation from Bangla handwriting is already published in academic literature.**
- **What was done:** 
  - Md. Masudur Rahman et al. published *"Forensic Analysis of Bangla Handwritten Letters"* at ICCCM 2020 (ACM Digital Library). They trained deep convolutional neural networks directly on Bangla handwritten characters from BanglaLekha-Isolated to classify:
    1. **Age:** Achieved **87.2% test accuracy**.
    2. **District of Origin:** Achieved **65.2% test accuracy**.
    3. **Gender:** Achieved **55.8% test accuracy** (effectively near chance for a binary task).
  - Furthermore, the **Ekush** dataset (Rabby et al., 2018/2019) cataloged 3,086 writers with gender, age, and district metadata specifically for demographic profiling, and **BanglaWriting** (Mridha et al., 2021) cataloged full-page natural handwriting from 260 individuals with demographic tags.
- **What remains unproven:**
  1. *Cross-institution generalization:* Prior models were trained and tested on samples drawn from the same dataset/scanners. How severely performance drops when tested on an entirely unseen institution or scanner has never been measured.
  2. *Confounder disentanglement:* No prior study separated age from education/grade or scanner background.
  3. *Gender signal validity:* It remains unproven whether static offline handwriting in Bangla contains *any* genuine, statistically significant gender signal above random chance once writer identity is strictly disjoint and scanner/paper artifacts are controlled.

---

### Question 2: What is the real contribution of collecting new multi-institution data if several datasets already have demographic metadata? What precisely would make our protocol/data materially different rather than merely larger?
- **Verified Verdict:** Simply collecting 10,000 more characters from 3 universities and training a CNN is an **incremental "dataset-substitution" trap with zero scientific novelty**. It will be immediately rejected by competent CSE examiners as a routine class project.
- **What would make a new protocol materially different:**
  1. **Multi-Site Demographic Cross-Stratification:** Existing datasets collected data opportunistically. A new dataset is only valuable if it implements a **balanced, cross-institutional factorial design**: sampling identical age cohorts (e.g., ages 18–22) across multiple distinct universities, and sampling diverse age cohorts (e.g., ages 20–30 vs. 40–55) within the *same* professional institution.
  2. **Paired Multi-Granularity Capture:** Collecting **isolated characters, isolated words, and full continuous paragraphs** from the *exact same individuals* under standardized stationery. This enables the first empirical proof of how demographic information scales with text length.
  3. **Multi-Device Paired Capture:** Digitizing each paper with both a flatbed optical scanner (300 DPI) and a handheld smartphone camera (under natural indoor lighting) to establish a benchmark for cross-sensor transfer.

---

### Question 3: Can age be separated from grade/education, institution, task prompt, pen/paper and capture device? What sampling overlap is necessary to test this?
- **Analysis of Confounding:** In naive handwriting collections, confounding is almost absolute:
  - High school students (ages 14–17) are recruited from School A using Gel Pens on ruled paper.
  - University students (ages 19–24) are recruited from University B using Ballpoint Pens on blank paper.
  - Faculty/Staff (ages 35–60) are recruited from Office C using Pilot Pens scanned on Office Scanner C.
  - Under this flawed setup, a deep CNN does not learn human age; it simply memorizes the paper texture, pen line-width, and scanner CCD noise!
- **Required Sampling Overlap to Break Confounders:**
  1. **Stationery & Prompt Control:** Every single participant across all institutions must use an **identical standardized form**, printed on identical $80\text{ gsm}$ paper, using the **exact same model of pen** (e.g., Matador Ballpoint 0.5mm provided by researchers), writing an **identical standardized phonetically balanced Bangla text passage**.
  2. **Institutional Overlap:** The design must sample at least two age brackets within the *same* institution (e.g., undergraduate students aged 19–23 AND administrative/cleaning/faculty staff aged 30–55 within University A) and sample the *same* age bracket across two different institutions (University A vs. University B).
  3. **Capture Standardization:** All paper sheets must be transported to a single central location and scanned on the **exact same flatbed scanner** under fixed DPI and exposure settings.

---

### Question 4: Are labels and population coverage adequate? How will voluntary self-reported gender, age ranges, imbalance, and non-disclosure be handled responsibly?
- **Ethical Labeling Protocol:**
  - Demographics must be **voluntarily self-reported** on a detachable header section of the form.
  - *Gender Options:* Male, Female, Non-binary / Other, Prefer not to say.
  - *Non-Disclosure:* Any participant selecting "Prefer not to say" or leaving fields blank must be fully respected and excluded from modeling without penalty.
  - *Age Definition:* Collected as birth year / age in years, then mapped into predefined demographic cohorts:
    - Cohort 1: Adolescents (15–18 years)
    - Cohort 2: Young Adults (19–24 years)
    - Cohort 3: Mature Adults (25–45+ years)
  - *Responsible Framing:* The system must be explicitly documented as an *empirical study of motor-pattern correlates*, never as an identity verification tool, biometric lie detector, or forensic proof of individual character.

---

### Question 5: What is the independent sample size in unique writers, as opposed to the inflated count of cropped character/word images?
- **Methodological Rule:** In writer profiling and demographic estimation, **the statistical unit of observation is strictly the unique human writer ($N$), NOT the number of cropped character images ($M$).**
- **The Inflation Fallacy:** An author who collects handwriting from 200 people, crops 50 characters per person, and claims a dataset of "10,000 samples" is committing statistical self-deception. If those 10,000 crops are randomly split 80/20 into train and test sets, crops from Writer #42 will appear in both sets. The neural network will simply memorize Writer #42's unique handwriting slant and ink-flow (writer identification), achieving an inflated "98% accuracy" that collapses to chance when evaluated on a new human being.
- **Strict Requirement:** Any reported sample size must state: *"We evaluated on $N = 300$ independent writers, with zero writer overlap across folds."*

---

### Question 6: Is a participant-disjoint and institution-held-out experiment novel and scientifically meaningful given existing work, or merely basic experimental hygiene? If not enough alone, what feasible methodological contribution could turn it into a substantive thesis?
- **Verdict:** 
  - Participant-disjoint splitting is **basic experimental hygiene** (Baseline 0). It is not a novel contribution; failing to do it is simply flawed science.
  - Institution-held-out evaluation is good methodological discipline, but observing a performance drop on a new institution is an obvious, predictable finding.
- **Feasible Methodological Contribution to Make It a Substantive Thesis:**
  1. **Domain-Adversarial Representation Learning (DANN):** Implement a feature extractor with a Gradient Reversal Layer (GRL). The network is trained to classify age group while simultaneously penalizing the feature extractor if an adversarial branch can predict which institution or scanner the handwriting came from.
  2. **Calibrated Abstention (Conformal Risk Control):** Design an uncertainty gate that abstains ("Uncertain / Inconclusive") when a handwriting sample's predicted softmax entropy or Mahalanobis distance to training prototypes exceeds a threshold, demonstrating that abstention bounds false forensic accusations on out-of-domain writers.

---

### Question 7: What baselines, metrics, confidence intervals, leakage controls, ablations and preregistered-style decisions are needed?
- **Baselines Required:**
  - *Baseline 0 (Chance):* Stratified random guess / majority class baseline ($50\%$ for balanced binary gender).
  - *Baseline 1 (Classical Texture & Morphology):* Local Binary Patterns (LBP), Gray-Level Co-occurrence Matrix (GLCM), stroke width, and slant histograms fed into an SVM / Random Forest classifier.
  - *Baseline 2 (Standard Deep Vision):* Vanilla ResNet-18 or MobileNetV3 trained end-to-end on image patches.
  - *Proposed Model:* DANN-regularized ResNet-18 with gradient reversal against site/scanner ID.
- **Evaluation Metrics:**
  - *Age Group:* Balanced Accuracy, Macro-F1, Confusion Matrix, and Quadratic Weighted Kappa ($\kappa$) to penalize distance between ordered age bands.
  - *Gender:* Balanced Accuracy, Macro-F1, ROC-AUC, Brier Score, and Expected Calibration Error (ECE).
- **Statistical Rigor:** All reported test metrics must be accompanied by **1,000-iteration participant-level bootstrap 95% Confidence Intervals** ($[\text{CI}_{\text{lower}}, \text{CI}_{\text{upper}}]$).
- **Ablation Protocol:**
  - Ablation 1: Character crops vs. Word crops vs. Full-page paragraphs.
  - Ablation 2: Raw RGB images vs. Binarized skeletonized masks (testing if paper color/scanner tone drives accuracy).
  - Ablation 3: Standard Empirical Risk Minimization (ERM) vs. Domain-Adversarial Neural Network (DANN).

---

### Question 8: What are the probable failure modes, especially if gender performance is close to chance?
- **The Core Scientific Threat:** Static offline handwriting traces in Bangla may have **no meaningful sexual dimorphism**. The findings of Rahman et al. (ICCCM 2020) reporting **55.8% gender accuracy** strongly indicate that once writer identity leakage is eliminated, gender cannot be reliably predicted from offline Bangla character shapes.
- **Probable Failure Modes:**
  1. *Gender Signal Collapse:* The model achieves $51\% - 54\%$ accuracy, with the 95% bootstrap confidence interval spanning $50.0\%$ (statistically indistinguishable from a coin toss).
  2. *Site Overfitting:* The model achieves $88\%$ accuracy when training and testing on University A, but collapses to $52\%$ when tested on held-out University B.
- **Mitigation & Scientific Reframing:**
  - Do **NOT** frame the thesis as "Building an AI System to Detect Gender".
  - Frame the thesis as an **Empirical Boundary and Confounder Audit**. If gender accuracy is indistinguishable from chance under leak-free conditions, that is a **first-rate, highly publishable scientific contribution**. It falsifies prior uncalibrated claims and demonstrates that static Bangla ink marks do not encode gender, saving future forensic systems from adopting biased pseudo-scientific tools.

---

### Question 9: What is the minimum feasible sample plan and age coverage?
- **Realistic Student Recruitment Plan:**
  - Do not aim for an unattainable 2,000-person sample.
  - **Target Population:** $N = 300$ unique writers across **three accessible institutions**:
    - *Site 1 (Host University):* 100 undergraduate students (ages 19–24) + faculty/staff (ages 28–50).
    - *Site 2 (Neighboring Private/Public University):* 100 undergraduate students (ages 19–24).
    - *Site 3 (Affiliated College / Higher Secondary School):* 100 students (ages 15–18).
  - **Gender Balance:** Stratified to approximately $50\%$ male, $50\%$ female across all sites.
- **Statistical Precision Justification:**
  - For a held-out test set of $n = 100$ independent writers (Site 2 or Site 3 held out completely), the standard error of a binary accuracy estimate $p \approx 0.70$ is:
    $$\text{SE} = \sqrt{\frac{p(1-p)}{n}} = \sqrt{\frac{0.70 \times 0.30}{100}} = \sqrt{0.0021} \approx 4.58\%$$
  - The resulting 95% confidence interval is $0.70 \pm 1.96(0.0458) = [61.0\%, 79.0\%]$.
  - This sample size provides sufficient statistical power to reject the null hypothesis ($p_0 = 0.50$) with $p < 0.001$, while remaining logistically executable for three students in 4–6 weeks.

---

### Question 10: What specific evidence would trigger a go/no-go decision by the month-2 milestone?
- **Concrete Month-2 (Week 8) Go/No-Go Decision Criteria:**
  1. **Ethics Approval & Institutional Gate (Week 6 Hard Gate):** Written institutional permissions and ethical review documentation must be signed and secured from at least 2 target institutions by the end of Week 6.
     - *If NOT secured by Week 6:* **NO-GO on new data collection.** Immediately freeze external recruitment and pivot the thesis to existing verified public datasets: **Ekush ($N = 3,086$) + BanglaWriting ($N = 260$) + BPS2025 ($N = 500$)**.
  2. **Pilot Ingestion & Baseline Sanity Check (Week 8 Gate):** A baseline pipeline (ResNet-18 on writer-disjoint splits of Ekush) must be executed and producing preliminary accuracy and bootstrap confidence intervals.
     - *If baseline gender accuracy on leak-free Ekush is $< 54\%$:* Formally lock gender estimation as a **negative control / falsification experiment**, focusing the main algorithmic contribution (DANN) strictly on age-group generalization across districts/datasets.
  3. **Catastrophic Failure Gate (Week 8):** If both institutional recruitment stalls AND the public dataset pipeline fails to reproduce baseline OCR/demographic figures by Week 8 $\rightarrow$ **TOTAL STOP.** Pivot immediately to **Candidate F1 (Bengali AI-Text Span Detection — 90/100)**.

---

## 4. Ethical, Privacy, and Legal Framework

1. **Non-Consequential Use Disclaimer:** Under no circumstances may this research be presented as a tool for criminal profiling, judicial evidence, hiring decisions, or loan approvals. Handwriting is an indirect behavioral trace, not a biometric identifier.
2. **Informed Consent & Minors:**
   - Adult participants (ages 18+) must sign an Institutional Informed Consent Form outlining data collection purpose, voluntary participation, and right to withdraw.
   - For minors (ages 15–17 in colleges/schools), **dual consent is mandatory**: formal parental/guardian consent plus participant assent.
3. **Anonymization & Data Segregation:**
   - Physical paper forms must contain a detachable header with student names/signatures, separated immediately upon collection.
   - The digital dataset must store only an anonymous alphanumeric hash (`WRITER_SITE1_042`). No names, student IDs, phone numbers, or institutional emails may ever be entered into the modeling codebase or shared repository.
4. **Data Retention & Public Release:** Scanned images may only be shared publicly in an academic repository (e.g., Mendeley Data) if participants explicitly opted into public academic sharing on the consent form. Otherwise, data must remain restricted to local thesis evaluation.

---

## 5. Comprehensive 100-Point Rubric Scoring & Final Verdict

| Rubric Criterion | Max Points | Awarded Points | Evidence-Backed Justification |
| :--- | :---: | :---: | :--- |
| **Novelty & Research Contribution** | 30 | **20 / 30** | The broad task was already executed by Rahman et al. (ICCCM 2020) on BanglaLekha-Isolated and cataloged in Ekush. Novelty is plausible only if reframed around cross-site confound mitigation and leakage falsification. |
| **Data, Compute & Access Feasibility** | 25 | **17 / 25** | Compute is very light (Colab T4 easily handles ResNet-18). However, collecting new multi-institution data introduces high logistical and ethical friction. Rescued by public fallbacks (Ekush, BPS2025). |
| **Timeline & Milestone Readiness** | 20 | **13 / 20** | High risk that ethics approvals and multi-site collection take $> 8$ weeks, jeopardizing the Month-2 pre-defence deliverable unless public datasets are used for early milestones. |
| **Methodological Rigor & Leakage Controls**| 15 | **13 / 15** | Formulates strict participant-disjoint splitting, confound controls, and bootstrap confidence intervals, preventing common leakage fallacies. |
| **Supervisor / Core Domain Alignment** | 10 | **9 / 10** | Strong alignment with Computer Vision, Image Processing, and Pattern Recognition. |
| **TOTAL SCORE** | **100** | **72 / 100** | **Status: Conditional (Viable only under strict confound/leakage framing).** |

---

## 6. Strategic Advice for Fahmid

1. **Do not abandon your preferred topic, but completely change how you pitch it to the supervisor.**
   - *Never pitch it as:* *"We are building a novel AI system to detect age and gender from Bangla handwriting."* (A knowledgeable supervisor will cite Rahman et al. 2020 or Ekush and challenge novelty immediately).
   - *Pitch it as:* *"An Empirical Audit of Confounding and Cross-Institution Generalization in Offline Bangla Handwriting Biometrics."* Emphasize that you are investigating whether reported demographic signals survive across unseen institutions and testing domain-adversarial methods to remove scanner/school bias.
2. **Execute the Pre-Defence Pipeline on Public Datasets First:** Spend Month 1 reproducing the Rahman et al. baseline on **Ekush** and **BanglaWriting**. That guarantees you have working code and preliminary graphs for the Month-2 review, regardless of how long external school permissions take!
3. **Keep Candidate F1 (Bengali AI-Text Detection — 90/100) as Your Active Reserve:** Topic F1 has higher novelty, verified open data (4,000 texts on Mendeley), and zero ethics friction. If handwriting ethics approvals stall, switch to F1 without hesitation.

