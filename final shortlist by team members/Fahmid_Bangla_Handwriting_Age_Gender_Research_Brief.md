# Research Concept Brief: Age-Group and Gender Estimation from Bangla Handwriting

**Owner / shortlist:** Fahmid Alam  
**Status:** Candidate for rigorous novelty audit; **not yet approved as novel**  
**Prepared:** 28 October 2026  
**Primary domains:** Computer Vision, Image Processing, Pattern Recognition  
**Secondary connections:** Forensic document analysis, representation learning, domain generalization, responsible AI

---

## 1. Working title

**Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting**

A more method-oriented title, if the literature audit supports it, is:

**Confound-Aware Age-Group and Gender Estimation from Offline Bangla Handwriting Across Institutions**

These are working titles, not novelty claims. The final title must reflect the verified gap and the method actually tested.

## 2. Idea in plain language

Investigate whether static images of Bangla handwriting contain repeatable signals that help estimate a writer's age group and classify their voluntarily self-reported gender—and, importantly, whether a model continues to work when it encounters people and institutions it did not see during training.

The team may be able to collect authentic handwriting from several institutions. That is an advantage, but collecting new data from more places is not automatically a scientific contribution. The dataset and experiments need to be designed to test a clearly defined gap, control obvious confounders, and support evaluation on genuinely unseen writers and institutions.

This project should **not** claim to infer a person's identity, personality, intelligence, health, or other traits. Prediction errors and limits must be reported clearly. The results should not be presented as suitable for consequential decisions about individuals.

## 3. Important existing work: novelty is not established

A preliminary search shows that Bangla handwriting age/gender estimation and datasets with demographic labels already exist. A new dataset can still be valuable, but the thesis must do more than repeat the old task on a newly collected sample.

### 3.1 Closest work and resources to audit

1. **BanglaLekha-Isolated (2017).** The dataset paper reports 166,105 isolated handwritten Bangla character images after filtering, covering 84 character classes, with writer age and gender labels. It describes participants aged 6–28 and data from Dhaka and Comilla. This is directly relevant and must be examined as a possible baseline/resource.  
   Paper: https://doi.org/10.1016/j.dib.2017.03.035  
   Dataset: https://data.mendeley.com/datasets/hf6sf8zrkc/2

2. **“Forensic Analysis of Bangla Handwritten Letters” (ICCCM 2020).** This study directly evaluates age, gender and district classification from Bangla handwriting. It reports about 87.2% test accuracy for age, 65.2% for district and 55.8% for gender; the authors describe gender prediction as close to chance. The precise split construction, unit of prediction, sample counts, label balance and whether samples from the same person can cross splits must be verified from the paper before comparing numbers.  
   DOI: https://doi.org/10.1145/3411174.3411188  
   Accessible copy/search record: https://www.researchgate.net/publication/343908748_Forensic_Analysis_of_Bangla_Handwritten_Letters

3. **BanglaWriting (published in Data in Brief, 2021; dataset released in 2020).** The paper describes single-page handwriting from 260 individuals, with 21,234 word images and 32,787 character images. The data include person identifiers and age/gender information and were collected using ordinary stationery and scanner/smartphone capture. Thus, “natural pages rather than isolated characters” alone should not be claimed as a new contribution.  
   Paper: https://doi.org/10.1016/j.dib.2020.106633  
   Dataset: https://data.mendeley.com/datasets/r43wkvdk4w/1

4. **Age, gender and handedness prediction using handwritten text: A comprehensive survey (2024).** This review covers Indic and non-Indic scripts, including Bangla, and summarizes previous approaches, datasets and research gaps. It should be used to map the field rather than relying only on keyword searches.  
   Paper: https://doi.org/10.1016/j.engappai.2023.107432

5. **BPS2025: Demographically focused Bangla Primary Script dataset (data article published in 2026).** It reports 24,420 processed images of 50 basic Bangla characters and 10 digits from 500 students aged 7–12 across four Bangladesh districts, with age, gender, grade and district metadata. Its main task is handwriting recognition, not a new demographic-estimation model, but it is relevant to demographic metadata, collection protocol and age/education confounding. Its child-focused scope differs from an adult/mixed-age natural-handwriting study.  
   Paper: https://doi.org/10.1016/j.dib.2026.112700  
   Dataset: https://data.mendeley.com/datasets/mt6jfkxprj/3  
   Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC13062511/

6. **BDSHWA: Bengali–English Online Handwriting Dataset for Forensic Biometric Analysis (released April 2026).** This is important recent adjacent work. It reports more than 1,338 online handwriting samples from 29 university students, ages primarily 20–26, captured with a digitizing tablet at 100 Hz. It reports age-group and gender experiments using participant-level cross-validation. This is *online/dynamic handwriting*, which provides pen-pressure and temporal signals unavailable from ordinary scanned images. It is not equivalent to a large, diverse offline dataset, but its claims and methodology must be studied to avoid an outdated novelty argument.  
   Dataset record: https://data.mendeley.com/datasets/99t9jhvksv/1

7. **Ekush dataset (additional resource to verify).** A research record describes a dataset with hundreds of thousands of Bangla character images from thousands of writers, including demographic information. Inspect the original paper, exact metadata fields, access, licence, and data quality before deciding whether it supports the experiment.  
   Starting point: https://research.daffodilvarsity.edu.bd/scopus-article/305  
   Project: https://github.com/ShahariarRabby/ekush

**Interpretation:** Direct age/gender prediction on Bangla handwriting is established. There is also a recent dynamic-handwriting dataset and several offline datasets with demographic metadata. The thesis cannot honestly claim that the task or demographic labelling of Bangla handwriting is new. Novelty must be found in a specifically verified gap—for example, a defensible cross-institution generalization experiment, an appropriately designed offline dataset with demonstrably distinct coverage, or a tested method that improves robustness under domain shift. These are hypotheses to investigate, not confirmed gaps.

## 4. Candidate research direction

### Proposed central question

**How well do models for age-group and self-reported gender estimation from offline Bangla handwriting generalize to unseen writers and previously unseen institutions, and can a carefully selected confound-aware/domain-generalization method improve that generalization?**

The research should test whether the problem is genuinely learnable under realistic conditions, not simply maximize a random-split accuracy score.

### Candidate research questions

- **RQ1 — Reliable baseline:** What performance can simple handcrafted-feature models and lightweight pretrained vision models achieve when all samples from a writer are kept within one split?
- **RQ2 — Institution shift:** How much does performance change when one or more whole institutions are held out from training and model selection?
- **RQ3 — Writing unit/task:** Do isolated characters, words and full-page/paragraph handwriting carry different amounts of demographic information, and are comparisons valid when text content differs?
- **RQ4 — Confounding:** How much of the apparent signal is associated with education/grade, institution, collection device, pen/paper, task prompt, or scanning/camera conditions rather than demographic attributes?
- **RQ5 — Robustness intervention:** Does one well-justified, computationally feasible method for domain generalization or confound reduction improve held-out-institution results over an ordinary baseline?

Do not force all five questions into the final thesis. Select two or three that can be answered rigorously in the available time.

## 5. What could make the study substantively useful?

A stronger contribution would combine:

1. **A carefully documented offline Bangla handwriting dataset or external evaluation protocol** with more meaningful diversity than the existing relevant resources, and data access/consent that permit the promised release or reproducibility.
2. **Writer-disjoint and institution-held-out evaluations**, so the score reflects generalization to new people rather than memorization of repeated character samples or writer-specific style.
3. **A controlled confound analysis**, particularly where age, educational level, institution and writing task may be correlated.
4. **One method contribution**, such as a justified domain-generalization or confound-reduction strategy, evaluated against an unmodified baseline. A long list of architectures without a focused hypothesis is not a method contribution.
5. **Calibrated, honest reporting of failure**, including uncertainty, confidence intervals and cases where the model should abstain instead of making a confident prediction.

A dataset-only paper may be possible under the right conditions, but that must be judged separately against dataset-paper standards. A model paper needs a substantive methodological or empirical result beyond recollecting data and reporting accuracy.

## 6. Data collection design to investigate

### Sampling and labels

- Count **unique writers** as the primary sample-size unit. Thousands of cropped characters from a small group of people do not constitute thousands of independent participants.
- Decide the target population and age ranges before collection. Avoid promising a full lifespan if access will mostly produce school/university participants.
- Seek overlap of age groups across institutions and education levels. If every young participant comes from a school and every older participant from a university, age cannot be separated cleanly from institution/education.
- Use voluntarily self-reported gender labels, allow non-disclosure/withdrawal where feasible, and document exactly what was asked. Do not assume that a binary label is exhaustive.
- Collect the minimum metadata required for analysis, such as age or an appropriately approved age band, education/grade, institution/site code, writing task, writing tool, capture device, and relevant quality indicators. Never store names or student IDs in the modelling dataset.

### Writing protocol

Consider two controlled writing tasks:

1. A common, standardized Bangla passage or prompt, to reduce differences caused by the words people choose.
2. A short natural/free-writing task, to test performance under less constrained conditions.

Record the paper, pen, capture device and task. Decide whether smartphone-captured pages are part of the target domain or a separate robustness condition. Avoid collecting only cropped individual characters if the central claim is about full-page handwriting. Keep the images in their original form and maintain a documented preprocessing pipeline.

### Scale and institution plan

- Feasibility-test recruitment and label distributions before committing to a final target.
- Aim for **hundreds of distinct writers if access and ethics permit**, with sample size justified by class balance, confidence-interval precision and available institutions; do not commit to a number merely to make the proposal look large.
- Use several genuinely distinct institutions, ideally including different institutional types and overlapping demographic strata. If only two sites can be accessed, be explicit that institution-generalization claims will be limited.
- Reserve an entire institution/site for final testing. Do not use this site to choose architecture, tune hyperparameters or select the method.
- If the team cannot ethically, logistically or statistically obtain a suitable sample, narrow the age range or change the main research question before collecting thousands of low-value samples.

## 7. Experimental design

### Data split and leakage prevention

- Split by **writer ID before generating any character/word crops or augmentations**.
- No sample, crop, repeat or augmented version from one writer may appear in both training and test splits.
- Use a separate institution-held-out evaluation if enough sites exist. Preserve one final test set until the modelling decisions are frozen.
- Aggregate crop/page predictions to the participant level according to a protocol chosen in advance; do not treat every crop as an independent demographic example.
- Check whether text prompt, form layout, file naming, borders, scanner artefacts or metadata accidentally reveal the label.

### Baselines and candidate method

- Simple interpretable baseline: selected handwriting/texture/geometry features with logistic regression, SVM or a tree-based classifier.
- Deep baseline: a lightweight pretrained CNN or vision encoder; fine-tune only if data volume and validation justify it.
- Proposed improvement: choose **one** method after the literature audit and pilot, such as domain-adversarial/invariant representation learning, carefully controlled augmentation or a metadata-aware confound analysis. Do not combine methods just to appear sophisticated.
- Include a simple majority/class-frequency baseline and properly tuned reference baselines. Do not use the test data for tuning.

### Metrics and analysis

For age groups: balanced accuracy, macro-F1, class-wise recall and confusion matrix; consider ordinal-aware metrics if the age bands are ordered. For age regression, use MAE only if accurate ages and adequate coverage are available and the task is justified.

For gender: balanced accuracy, macro-F1, class-wise precision/recall, ROC-AUC when applicable, plus uncertainty. If performance is near chance or confidence intervals overlap the chance baseline, report that result honestly rather than claiming success from raw accuracy.

For both tasks: participant-level bootstrap confidence intervals; paired comparisons where appropriate; calibration/abstention analysis if part of the hypothesis; class distribution and subgroup performance; error analysis by site, age band, education level, capture method and writing task. Account for multiple comparisons if many experiments are run.

## 8. Risks and stop conditions

- **Novelty risk:** prior Bangla studies and datasets already contain age/gender labels. If the proposed gap reduces to “we collected more data and trained a CNN,” do not proceed with that framing.
- **Gender-signal risk:** an earlier Bangla character study reported near-chance gender prediction. A weak signal is a valid result, but it may not support a thesis framed as a successful dual-task detector.
- **Confounding risk:** age, education, institution and handwriting task can be entangled. If groups do not overlap, the central hypotheses cannot be tested.
- **Sample-size risk:** repeated character crops can inflate apparent dataset size without increasing the number of independent writers.
- **Ethics/privacy risk:** handwriting can be identifying, and demographic inference is sensitive. Obtain institutional ethics approval and informed consent before collection. For minors, obtain the required parent/guardian consent and participant assent. Store identifiers separately, restrict access, define withdrawal/deletion procedures, and share public data only if consent and institutional policy explicitly allow it.
- **Timeline risk:** multi-institution recruitment and ethics approvals can delay the thesis. Start permission requests immediately and design a feasible fallback based on existing public datasets.
- **Impact risk:** do not present predictions as forensic proof or use them to make consequential decisions about an individual. Frame this as an empirical research study into model performance and limitations.

**Suggested early stop/go rule:** after the first 2–3 weeks of literature and data inspection, continue only if (a) the exact contribution is distinguishable from closest work, (b) site/age/education sampling can test the question, and (c) ethical access and timeline are plausible. After a small pilot, reconsider the gender task if class coverage, uncertainty or baseline performance makes the planned claims untenable.

## 9. Indicative timeline for a 4–5 month project

- **Weeks 1–2:** Reproduce a structured literature map; inspect licences and access conditions for datasets; submit ethics/institution permissions; finalize the gap and protocol.
- **Weeks 3–5:** Pilot forms, capture workflow, annotation, metadata controls and writer-disjoint splitting. Reassess recruitment and class balance.
- **Around month 2 / pre-defence target:** Freeze the research question and protocol, show preliminary data, leakage-safe baselines, feasibility evidence and a clear analysis plan.
- **Months 3–4:** Main data collection and quality checks; train baselines and one selected method; perform held-out-site experiments and ablations.
- **Month 5, if available:** Confidence intervals, error/confound analysis, reproducibility package, writing, limitations and final validation.

The timeline is indicative; institutional approvals and participant recruitment may become the critical path.

## 10. Required evidence before approval

Before deciding this is one of the thesis finalists, the research agent should deliver:

- A primary-source literature matrix covering the direct Bangla age/gender paper, BanglaLekha-Isolated, BanglaWriting, the 2024 survey, the 2026 BPS2025 dataset, BDSHWA 2026 and any additional closest papers it discovers.
- Verified table of each dataset's participant counts, age range, writing mode (offline/static vs online/dynamic), unit of data, demographics, capture conditions, licence/access, and known limitations.
- An audit of the direct 2020 paper's split design, labels, test population and metrics; distinguish what the paper actually did from what its abstract claims.
- A novelty map: what is already done, what is not demonstrated by the available evidence, and what could be genuinely new in this project.
- A concise primary research question, 2–3 testable hypotheses, a pre-registered-style evaluation protocol, candidate sample plan and fallback if recruitment or model signal is inadequate.
- A blunt go/no-go verdict against the team's 4–5-month timeline, compute limits and supervisor's CV/image-processing priorities.

## 11. Initial verdict

**Keep as a serious candidate, but do not yet call it novel.** Its strongest plausible form is not simply “age and gender detection using Bangla handwriting.” It is a carefully designed investigation of generalization and confounding in offline Bangla handwriting, with new multi-institutional data only if that data fills a demonstrable gap and can be collected and shared responsibly.

The research audit must be allowed to conclude that the idea is too incremental, too difficult to sample well, or better used as a secondary experiment. The team should not force a positive verdict because this is a personally preferred topic.

---

## Selected references

1. Biswas, M. et al. (2017). *BanglaLekha-Isolated: A multi-purpose comprehensive dataset of handwritten Bangla isolated characters.* Data in Brief. https://doi.org/10.1016/j.dib.2017.03.035
2. Rahman, M. M. et al. (2020). *Forensic Analysis of Bangla Handwritten Letters.* ICCCM 2020. https://doi.org/10.1145/3411174.3411188
3. *BanglaWriting: A multi-purpose offline Bangla handwriting dataset.* Data in Brief (2021 issue; dataset released in 2020). https://doi.org/10.1016/j.dib.2020.106633
4. Singla, C., Maini, R., & Kumar, M. (2024). *Age, gender and handedness prediction using handwritten text: A comprehensive survey.* Engineering Applications of Artificial Intelligence. https://doi.org/10.1016/j.engappai.2023.107432
5. *BPS2025: A demographically focused dataset of handwritten Bangla primary script for early writer recognition.* Data in Brief (2026). https://doi.org/10.1016/j.dib.2026.112700
6. *BDSHWA: Bengali–English Online Handwriting Dataset for Forensic Biometric Analysis.* Mendeley Data (released 28 April 2026). https://data.mendeley.com/datasets/99t9jhvksv/1
7. *Ekush: A Multipurpose and Multitype Comprehensive Database for Online Off-Line Bangla Handwritten Characters.* Verify the original paper and dataset metadata before citing as evidence. Project starting point: https://github.com/ShahariarRabby/ekush
