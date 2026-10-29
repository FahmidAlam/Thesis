# Fahmid — topic shortlist and faculty pitches

**Independent review: 28 October 2026.** Sources: `final shortlist by team members/Fahmid.pdf`, pages 1–4, and `Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md` in the same folder. These are options for the whole team, not assignments for you to complete alone.

## Part A — Quick overview

Take **Bangla handwriting generalization** and **Span-Level Detection of Human-Edited AI Text in Bangla** to faculty as close alternatives. For handwriting, make age groups the primary task and self-reported gender a separate, exploratory task. It can support a meaningful controlled study, but only if recruitment produces overlapping age groups across institutions and existing resources do not already answer the proposed question. Your preference earns it no extra score.

| Rank | Candidate | Original source | Feasibility | Score |
|---|---|---|---|---|
| 1 | Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting | Additional handwriting brief | Moderate, conditional on sampling | 80/100 |
| 2 | Span-Level Detection of Human-Edited AI Text in Bangla | PDF Topic 8 | Moderate | 78/100 |
| 3 | Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance | PDF Topic 4 | Challenging; feasible narrow version | 72/100 |

The first two are substantially reframed. The handwriting study tests generalization and alternative explanations instead of promising a demographic detector. The text study starts with sentence-level revision records rather than pretending we have reliable token-level authorship labels. The third separates what each evidence source can actually establish.

**Evidence guide:** “Verified” means supported by a checked primary source; “interpretation” means our assessment; “hypothesis” means an experiment we propose. All three novelty claims remain **conditional**. No model was run, no dataset archive was downloaded, and none of the proposed collection targets represents collected data. A Month-3 pre-defence centers on literature, problem, gap, questions and a justified completion plan. Preliminary experiments help; finished implementation is not assumed.

## Part B — Ranked shortlist

### Candidate 1 — Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting

**Proposed narrower research framing:** Age-Group Estimation from Bangla Handwriting Across Institutions: Separating Writing Signals from Collection Effects.

#### 1. Topic title and domain

**Main domain:** Computer Vision and pattern recognition; Image Processing supports consistent capture and preprocessing. **Separate secondary question:** whether self-reported gender labels can be predicted beyond simple comparison baselines, with uncertainty and subgroup limitations reported.

**Verdict: Strong candidate for the main thesis, provided specified conditions are met.** Those conditions are a distinct question after the closest-paper check, ethically approved access to multiple sites, meaningful age overlap across sites, and enough independent writers for an interpretable test. The original “train a CNN to predict age and gender” framing is not sufficient.

#### 2. Understand the idea

Imagine a model learns from school handwriting and university handwriting. A high age score could mean it recognizes paper, teaching style or capture conditions. We want to know what remains when those easy clues are controlled and test writers come from another institution.

We would collect a common Bangla passage from different age groups at several sites, train small reference models, and compare new writers from familiar institutions with writers from an entirely unseen institution. The final research artifact would be a documented dataset or controlled-access resource, fixed evaluation splits, model comparisons and an explanation of what the predictions do—and do not—support. We would not infer personality, intelligence or individual forensic identity.

#### 3. What has already been done?

The brief correctly identifies a crowded starting point. These are the important checked findings:

| Source | Verified finding and effect on our proposal |
|---|---|
| [BanglaLekha-Isolated, Data in Brief 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5382023/); [dataset V2](https://data.mendeley.com/datasets/hf6sf8zrkc/2) | 166,105 character images, ages 6–28, age/gender metadata; the paper describes institution codes in filenames. Site-related evaluation may already be possible. The release says CC BY 4.0. |
| [Rahman et al., *Forensic Analysis of Bangla Handwritten Letters*, ICCCM 2020](https://doi.org/10.1145/3411174.3411188); [author-uploaded full text](https://www.researchgate.net/publication/343908748_Forensic_Analysis_of_Bangla_Handwritten_Letters) | Direct age/gender classification already exists. The paper uses 11 Bangla vowels, a 90/10 train/test split and two age categories around 18. Its augmented experiment reports 87.2% age and 55.8% gender test accuracy. |
| [Ismail et al., Exploring Bengali handwriting as a tool for classifying children's age groups, Multimedia Tools and Applications 2025](https://doi.org/10.1007/s11042-025-20977-x) | Publisher abstract verifies classification of children aged 4, 6 and 9 using feature-based methods and deep-learning comparisons. This directly limits novelty claims about Bangla age groups or lightweight models. The publisher says its data are confidential; full methods were not accessible, so writer/site independence remains unverified here. |
| [BanglaWriting, Data in Brief 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7744928/); [dataset V1](https://data.mendeley.com/datasets/r43wkvdk4w/1) | 260 writers contribute natural pages; identity, age and binary gender are encoded in filenames. Page-based demographic research is not new. The dataset release says **CC BY-NC 3.0**, not CC BY 4.0. |
| [Singla, Maini and Kumar, 2024 survey](https://doi.org/10.1016/j.engappai.2023.107432) | Reviews demographic handwriting prediction across Indic and other scripts. Publisher abstract and section excerpts checked; full survey text was not available. It guides further reading rather than proving our gap. |
| [BPS2025, Data in Brief 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13062511/); [dataset V3](https://data.mendeley.com/datasets/mt6jfkxprj/3) | Reports 500 children aged 7–12 and 24,420 processed character/digit images, with demographic and educational metadata. A child-focused, geographically diverse resource already exists. Participant/site linkage in the archive and release terms still need inspection. |
| [BDSHWA, April 2026 dataset release](https://data.mendeley.com/datasets/99t9jhvksv/1) | Describes 29 university participants, tablet-based temporal/pressure data and participant-held-out demographic experiments. It declares CC BY 4.0. These are depositor-reported results, not an independently reproduced or verified peer-reviewed model study. |
| [Ekush, 2019 paper and author project](https://github.com/ShahariarRabby/ekush) | The official description reports 3,086 writers and 367,018 isolated characters with demographic diversity. Academic availability is described; current download usability, repeat-writer linkage and exact reuse terms need checking. |
| [Boise State Bangla dataset](https://experts.boisestate.edu/en/datasets/boise-state-bangla-handwriting-dataset-2/); [authors' presentation](https://experts.boisestate.edu/ws/portalfiles/portal/816266/Introducing%20the%20Boise%20State%20Bangla%20Handwriting%20Dataset%20and%20an%20Eff.pdf) | Already includes common essays/characters, demographic metadata and matched camera/scanner versions. Common content and paired capture are not new resource features. Current participant/site coverage, labels and terms need inspection. |
| [Paul et al., ETRI Journal 2024](https://doi.org/10.4218/etrij.2023-0188) | A Bangla writer-verification study collects repeated common-content documents from 100 writers and records age/sex metadata. Repeated controlled writing is established; demographic transfer is a different question. |

**Important audit of the 2020 paper:** its methods describe image augmentation and a 90/10 split, but do not establish writer-disjoint or institution-held-out evaluation. The augmentation/splitting order is not documented clearly enough to certify independence. That is an unresolved reporting issue, not proof that leakage occurred. The age task is not exact-age regression. Its weak gender result also does not establish that all Bangla handwriting formats lack gender-associated signals; raw accuracy needs comparison with class balance and uncertainty.

**Interpretation:** our defensible preliminary gap is not “Bangla handwriting demographics have never been studied.” It is whether an offline age-group signal survives institution transfer under overlapping demographics, common content and controlled capture, and whether a specific nuisance-reduction procedure helps. “Offline” means an ordinary image; tablet timing and pressure are unavailable. We did not verify a study answering that entire controlled question, but absence from this targeted search is not proof of novelty.

#### 4. What could our contribution be?

Keep three primary questions:

1. **Generalization:** how does age-group performance differ between unseen writers from familiar sites and writers from a completely unseen site?
2. **Alternative explanations:** how much performance remains with common text, matched age/education coverage and controlled capture, compared with metadata-only and background-only predictors?
3. **Intervention:** does standardizing handwriting foreground and varying nuisance backgrounds during training improve unseen-site performance beyond ordinary training and simple augmentation?

Our hypothesis is that some apparent performance depends on collection conditions, and reducing those dependencies may improve transfer. A **confound** is an alternative explanation, such as all older writers using one scanner. We can measure associations and remove particular shortcuts; this observational study cannot establish an intrinsic biological cause of handwriting differences.

The contribution could be a controlled empirical finding about which signals transfer, plus a tested, modest mitigation. A resource contribution requires useful metadata, reproducible splits, documented coverage and appropriate sharing permission. Merely having a new institution list is insufficient.

**If gender prediction is poor:** the primary age-group, institution-transfer and confound experiments remain intact. Gender can be an explicitly inconclusive secondary result. If age also fails, a carefully powered, replicated finding about the limits of demographic prediction can be useful; an under-recruited dataset with wide intervals cannot support a sweeping “no signal exists” conclusion.

#### 5. How would we do it?

**Start with existing resources before recruiting at scale.** Inspect BanglaLekha institution/form metadata and whether timed repeat forms can be linked to the same person. A form identifier is not automatically a unique writer identifier. Inspect Boise State's common-content, paired-capture data and BanglaWriting's one-page-per-person resource too. If an existing resource supports the whole controlled question, use it rather than recollecting an equivalent dataset. Existing data cannot silently substitute for missing cross-institution labels or demographic overlap.

**Initial collection strategy — proposed, not a sample-size guarantee:**

- Start with a **24–36-writer adult pilot** across two accessible institutions, after required approvals. Check collection time, readable common text, metadata completeness and recruitment of older adults. This is a logistics pilot, not a reliable demographic benchmark.
- Plan **four sites and roughly 240–360 independent writers**, about 60–90 per site. Seek three adult age bands provisionally **18–24, 25–39 and 40–55**, represented at every site through students, staff and other approved participants. These bands define this study's population; we are not promising lifespan coverage. Recruit people with overlapping education levels across bands where possible. Institution means the actual collection/recruitment site, not every participant's lifetime educational history.
- The lower planning figure corresponds approximately to four sites × three age bands × 20 writers. Within those cells, seek reasonable balance among the gender labels participants voluntarily report; do not force identities into binary quotas. Small or undisclosed categories should not be turned into unsupported classification claims.
- With 60 final-site writers, an ordinary binary proportion near 50% has roughly ±13 percentage-point uncertainty at 95% confidence; a 20-person age cell is roughly ±22 points. These are rough precision illustrations, **not a power calculation for macro-F1 or a claimed minimum sample size**. Re-estimate recruitment after the pilot using class counts, paired method differences and the size of effect worth detecting.
- A stronger version can expand to five or six sites, perhaps 360–540 writers if actual recruitment rate permits. Extra sites strengthen transfer evidence more than thousands of extra crops from the same people. Drop expansion before dropping the integrity of the minimum study.
- An optional **15–17** band requires an amended approved protocol, appropriate guardian consent and participant assent, and coverage at more than one site. Children aged 7–12 are not necessary for the adult minimum. Do not combine a school-only minor group with university-only adults and call the result age-independent of site.

**Writing and capture:** use the same short Bangla passage and a small common character/word panel for everyone, on the same unbranded paper and pens. Keep printed instructions and demographic forms outside modelling images. Record writer code, approved age/age band, optional self-reported gender, broad education, site, task and capture/session code. Store no names or student IDs in model inputs. A common passage reduces content differences but does not remove education or lifetime training effects.

Use one travelling capture setup across all sites when possible. Capture a subset twice with two devices used at multiple sites to separate device sensitivity from site effects. A short free-writing task and comparisons of writing amounts are optional extensions, not additional primary questions.

**Prevent leakage:** assign a pseudonymous writer ID before crops or augmentations; link every page, repeat visit, device copy and crop to that ID. Reserve the fourth institution as an untouched final test. Use only the other three for model development, writer-held-out testing and rotating site validation. Choose models and thresholds without final-site labels; freeze decisions before opening them. Do not present development-site rotations as additional independent final institutions. If public-data repeat identities cannot be resolved, label that experiment form-disjoint rather than certifying writer independence.

**Models and intervention:** begin with a majority predictor, simple handwriting geometry/texture features with logistic regression or a support-vector machine, and a frozen small image encoder with a linear classifier. Average crop predictions to produce one writer-level decision. Count writers equally regardless of crop count. A small CNN such as ResNet-18 is a candidate encoder, not a promised best model. CPU features and linear models form the compute fallback; small-batch 224-pixel encoder extraction can use a T4 if available.

Compare the same baseline with foreground normalization alone, nuisance-background variation alone and both together. Vary only non-writing appearance while preserving stroke geometry; inspect whether segmentation deletes faint strokes. Include ordinary augmentation and balanced sampling as simple competitors. This intervention uses known techniques; its value must come from a differentiated mechanism and evidence, not a claim that we invented normalization.

**Measure the concern rather than naming it:** compare pooled writer-held-out versus final-site balanced accuracy, which gives each class equal weight, and macro-F1, which averages class-wise precision/recall performance. Add age confusion matrices and writer-level paired bootstrap intervals. Repeat trainable comparisons over three seeds initially, with more if variance warrants it. Bootstrap within sites; one held-out site cannot estimate uncertainty over all possible institutions.

Train a metadata-only predictor and a background-only predictor without demographic labels visible in the input; strong performance exposes possible shortcuts. Evaluate within age/education strata that actually overlap and compare the same page across devices. A representation that reveals site identity is a warning signal, not proof that demographics are invalid. If age and education have no overlap, statistical adjustment cannot manufacture the missing comparison: narrow the claim or redesign recruitment.

**Privacy and fairness:** ask Leading University and participating sites for the applicable ethics route before recruitment; confirm consent, withdrawal limits, storage and any guardian/assent requirements. Keep contact/consent records separate and access restricted. Handwriting itself may identify people; removing names does not make public release harmless. Release images only with explicit permission for that use; otherwise share a permissible controlled-access resource or code and aggregate evidence. Report subgroup errors and uncertain or missing labels without treating gender categories as exhaustive or biological ground truth. No consequential decisions about individuals are proposed.

#### 6. Is it feasible for us?

**Moderate, conditional on sampling.** Compute is modest; permissions, age overlap and independent writer count are the bottlenecks. Plan a laptop with roughly 8–16 GB RAM for metadata, features and statistics; optional T4 extraction/fine-tuning in small batches. Profile before scaling, and avoid a large transformer or several competing method families. There are no paid API dependencies.

**Minimum:** a well-sampled adult study with age groups primary, four sites if recruitment supports them, simple baselines and one intervention. With only two sites, a narrower two-site case study is possible, but generalization evidence and the score weaken materially. A school-only young group and university-only older group does not satisfy the central question.

**Month 1:** read the direct papers, inspect public metadata, establish the potential gap, map recruitment cells, ask the supervisor about approvals and submit permissions. **Month 2:** refine consent, common tasks, confound controls and analysis plan; conduct an approved small pilot if practical. **Month 3:** present literature, problem, questions, preliminary gap, justified method, sampling/ethics status, limitations and completion schedule. A full dataset or trained demographic model is not required.

**Months 4–5:** complete approved recruitment, quality control, grouped splits, baseline and intervention runs, and untouched-site evaluation. **Month 6:** finish uncertainty/fairness/error analysis, permissible artifacts and writing. For a four-month deadline, collection must begin earlier as approval permits; choose the adult minimum and omit optional tasks. Do not schedule all recruitment, modelling and writing into the final four weeks.

#### 7. Main risks and what would disqualify the topic

1. **Sampling cannot separate the variables.** Seek site-by-age and education overlap before collecting large numbers. If access mainly yields young students at one site and older staff at another, redesign or switch topics.
2. **The closest literature already answers the controlled question.** The 2020 direct study, institution-coded BanglaLekha, demographic Ekush, controlled-writing Boise State/JUDVLP resources and participant-held-out BDSHWA are the main threats. A newer offline study with overlapping multi-site demographics and equivalent nuisance mitigation would substantially weaken the proposal. Our targeted search did not verify that exact study; check citation follow-ups and the survey's full text before commitment. Common prompts, matched capture and writer-disjoint splits are design requirements, not separate inventions.
3. **Permissions or precision remain inadequate.** Use a pilot to assess recruitment rate, not to demand a successful model. Review the remaining calendar with the supervisor. Public data preserves some experiments, but cannot rescue an untestable institution claim. Do not proceed merely because many cropped images are available.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 23 | 17 | 16 | 14 | 10 | **80/100** |

The controlled question has research depth and fits CV/IP. Recruitment and uncertain novelty limit feasibility and timeline points. This is a **conditional planning score**, not a forecast of prediction accuracy or publication. Its one-point lead over document forensics is not decisive. Without age/site overlap or a distinct contribution, do not retain the high ranking.

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

We are not assuming handwriting can reliably reveal someone's age or gender. We want to test how much useful information remains when a model sees completely new people from another institution. Everyone would write the same Bangla text, and age groups would overlap across sites. We would compare small models and check whether paper, capture conditions or education explain their scores. Age groups would be our main task. Gender could remain inconclusive without destroying the main study.

**B. Faculty pitch — about 45–60 seconds**

Age and gender prediction from Bangla handwriting already exists, so our proposed contribution concerns generalization and confounding. We would investigate whether age-group estimates remain reliable on an unseen institution when writing content and capture are controlled and age groups overlap across sites. We would begin with simple features and a small pretrained vision model, then test one foreground and background-control procedure against ordinary training. All material from each writer would stay in one split. Gender would be a separate exploratory task. At pre-defence we would present the closest literature, preliminary gap, research questions, sampling and ethics plan, and proposed evaluation. We would commit only if the study can distinguish handwriting information from obvious collection shortcuts.

**C. Likely faculty questions**

1. **What is new compared with BanglaLekha and the 2020 paper?** Neither the task nor demographic labels are new, and BanglaLekha already has institution codes. The proposed value is the controlled transfer question, overlapping sampling and tested nuisance intervention. We still need to establish that exact distinction against follow-up work.
2. **How many people can you recruit, and can you finish?** We propose a small approved pilot and a 240–360-adult planning range across four sites. The pilot, cell coverage and remaining calendar determine the final target. Compute is modest; recruitment is the main feasibility condition.
3. **What if gender prediction is weak or the dataset is unfinished at pre-defence?** Gender is secondary. The main age/transfer study remains. Pre-defence presents the literature, gap, questions and credible method; permission progress and a pilot help, but full data and final results can follow afterwards.

### Candidate 2 — Span-Level Detection of Human-Edited AI Text in Bangla

**Proposed narrower research framing:** Locating AI-Assisted Revisions in Bangla Text Under Human Editing and Unseen Generators.

#### 1. Topic title and domain

**Domain:** NLP and LLM evaluation. **Origin:** PDF Topic 8. Reframing: begin with sentence-level locations and recorded revision histories; token boundaries are an optional extension because heavily rewritten text does not have an objectively obvious human/AI boundary.

#### 2. Understand the idea

A paragraph may start as human writing, have two sentences rewritten by a model, and then be edited again by a person. A whole-document label hides that mixture. We would test whether a small language model can locate the recorded assisted revisions and whether it still works for an unfamiliar generator or after human editing. This is a study of detection limits, not a tool for accusing students of misconduct.

#### 3. What has already been done?

[Roy and Rupa's Bengali benchmark, Mendeley V5, September 2026](https://data.mendeley.com/datasets/9gffsw9mjy/5) contains **4,008 texts: 2,004 human originals and 2,004 paired AI rewrites**, not 4,008 pairs. The release declares CC BY 4.0 and names four rewriting systems. It provides a useful starting point but does not establish mixed-span or human-post-edit labels. Upstream text rights and the included license file still need inspection.

[SemEval-2024 Task 8](https://aclanthology.org/2024.semeval-1.279/) already evaluates a human-to-machine transition boundary. Its continuation setup differs from multiple interleaved revisions. [BanglaBERT, Findings of NAACL 2022](https://aclanthology.org/2022.findings-naacl.98/) and its [official repository](https://github.com/csebuetnlp/banglabert) offer a suitable encoder and fine-tuning route; repository contents are restricted to non-commercial research under CC BY-NC-SA 4.0.

[IndicTextFake's current dataset card](https://huggingface.co/datasets/IndicTextFake/IndicTextFake) describes multilingual cross-generator and perturbation testing. Treat this as a dataset-release lead, not evidence of a peer-reviewed result. Its exact Bangla coverage, revision granularity and terms require checking. Consequently, “Bangla detection under paraphrasing” is not a defensible novelty claim by itself.

**Potential gap:** locating logged, interleaved Bangla revisions after real human edits under source- and generator-disjoint evaluation. The main novelty threat is a Bangla or multilingual mixed-revision benchmark already covering the same lineage and editing controls. That remains an explicit commitment check.

#### 4. What could our contribution be?

Ask whether sentence-level localization transfers to a held-out generator and how measured human editing changes it. Test whether an editing-aware training set improves that transfer over training only on clean rewrites.

The contribution could combine a documented revision protocol with a controlled finding and a useful training comparison. “AI-assisted” would describe the logged editing process, not a claim about who deserves intellectual authorship. If editing removes detectable cues, the useful result is a measured limit and false-positive analysis, not fabricated boundary certainty.

#### 5. How would we do it?

Start with a manageable proposed set of **200–300 independent short source passages**, using clearly reusable text or consenting authors. Pair each with localized rewrites from two or three freely runnable, rights-checked open models. Do not call paid commercial APIs; existing licensed outputs can be studied without regenerating them. Reserve one generator family for testing, and disclose family/checkpoint relationships.

Record which sentences were replaced and preserve editing histories. Have native Bangla readers post-edit a subset and also edit human-only control texts. Keep mixed or ambiguous sentences as an explicit category; exclude them from the clean binary primary comparison only with counts disclosed, then analyze them separately. Labels come from logs, not a reader guessing whether prose “sounds AI.”

Compare style features plus logistic regression with a BanglaBERT sentence tagger. Test clean-rewrite training against the same model exposed to recorded edits. Keep every original, rewrite, edit and near-duplicate in one split; hold out source works/topics where possible so content cannot reveal labels. Avoid turning copied sentences from unrelated topics into easy artificial boundaries. Retain natural within-topic controls.

Measure sentence-level macro-F1, recall at a validation-selected false-positive rate on human-only sentences, and performance by generator and edit intensity. Bootstrap by original passage. A token-level intersection score is appropriate only for a later subset with reliable recorded spans.

**Minimum:** sentence-level labels, two development generator families plus one test family, one encoder and an edit-aware training comparison. **Stronger:** independent editors and a held-out source domain. **Optional:** token spans. A public full-document classification dataset alone cannot support the core claim.

#### 6. Is it feasible for us?

**Moderate.** CPU style features and cached encodings are feasible fallbacks. A base-sized Bangla encoder with 128–256-token sentence windows and small batches is a reasonable T4 plan; local generation should be limited to a compact open model and inspected for Bangla quality. Exact memory and runtime are unmeasured. Native-reader time, revision quality and source permissions are the main workload, not storage.

**Pre-defence:** establish the gap against multilingual work, define revision labels and splits, inspect data/model access and propose an annotation plan. A small logged editing demonstration helps. **Afterwards:** complete revisions, reference models, held-out-generator experiments and writing. A 4–6-month study is plausible if the editing task is kept narrow.

#### 7. Main risks

- **Ambiguous labels:** study recorded interventions; keep mixed cases separate and avoid claims of perfect authorship truth.
- **Models detect topic or splice artifacts:** group source variants, include human-edited controls and test natural within-topic revisions.
- **Human editing or local generation is too costly:** use fewer independent passages with deeper controlled annotation; do not substitute thousands of easy synthetic splices or claim proprietary-model transfer from local-only evidence.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 21 | 20 | 16 | 11 | 10 | **78/100** |

Good NLP learning value and modest compute; uncertain closest-work overlap and new annotation lower confidence. The timeline evaluates proposal readiness by Month 3 and full work by Months 4–6. **Conditional novelty and data construction**, not a ready-made benchmark.

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

Instead of labelling a whole paragraph AI or human, we would locate the sentences that were revised with AI assistance. We would know what happened because we keep the original text and editing history. We would then test the detector on another generator and on passages people have edited further. The important question is whether the signal survives those changes. We would also measure mistakes on human-only writing, because a detector's suspicion is not proof of misconduct.

**B. Faculty pitch — about 45–60 seconds**

Our proposed NLP study concerns mixed human and AI-assisted Bangla revisions. Existing Bengali resources mainly provide complete originals and rewrites, while boundary detection has already been studied in other settings. We would investigate interleaved sentence revisions with recorded histories, including a human-edited subset. A simple style-based model and BanglaBERT would provide reference results. We would compare clean-rewrite training with editing-aware training and reserve a generator family and source groups for testing. We would report localization quality and false positives on human-only text, without presenting predictions as authorship proof. At pre-defence we would explain the closest studies, preliminary gap, label definitions, collection plan and proposed experiments; full annotation and evaluation would follow.

**C. Likely faculty questions**

1. **Isn't AI-text detection already established?** Yes. The possible distinction is logged interleaved Bangla revisions, human post-editing and controlled transfer. We must check whether a recent mixed-text benchmark already covers this.
2. **Where do span labels come from?** From saved replacements and editing histories. The 4,008-text dataset does not supply the required labels by itself. We begin at sentence level and keep ambiguous mixtures explicit.
3. **Can you finish with free compute?** A limited encoder experiment and CPU feature baseline are plausible. Annotation and local Bangla generation need early trials. Pre-defence requires the justified plan, not a completed detector.

### Candidate 3 — Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance

**Proposed narrower research framing:** Image-Origin Evidence Fusion When Watermarks and Provenance Are Missing or Conflicting.

#### 1. Topic title and domain

**Domain:** CV, digital forensics and uncertainty. **Origin:** PDF Topic 4. The minimum studies whole-image origin; local edits and universal authenticity claims are dropped.

#### 2. Understand the idea

A pixel detector, an embedded watermark and a signed origin record can disagree. They also answer different questions. A watermark may only show that a marking tool was used; a signed record says who asserted a history. We would test whether treating missing and contradictory evidence explicitly reduces wrong origin claims better than a single detector or simple voting. The output would include “insufficient evidence,” with a recorded reason.

#### 3. What has already been done?

[*AI-generated Image Detection: Passive or Watermark?*, 2024 preprint revised 2025](https://arxiv.org/abs/2411.13553) already compares these two approaches. [Sander et al., *Watermark Anything*, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/c5ee1911dffe4886367eee7fca314235-Paper-Conference.pdf) supplies localized marking, and its [official implementation](https://github.com/facebookresearch/watermark-anything) distinguishes MIT-licensed newer weights from the original non-commercial model.

The [C2PA explainer](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) explains that provenance does not establish factual truth and metadata can be removed. The official [c2pa-python library](https://github.com/contentauth/c2pa-python) provides local signing/verification tools. A test signer is not automatically a globally trusted issuer.

[*Fusion Under Component Failure*, September 2026 preprint](https://arxiv.org/abs/2609.31749) challenges simple ensemble assumptions and studies missing detector outputs. Its full text acknowledges important corpus limitations, including a small secondary set with unverified provenance. It is a relevant warning and comparator lead, not definitive proof against every fusion method.

**Potential gap:** an explicitly source-aware decision rule under matched evidence-removal conditions. The passive/watermark comparison and ensemble-failure study threaten novelty; adding three tools is not itself a contribution.

#### 4. What could our contribution be?

Ask whether missing-evidence handling helps more than calibrated detector confidence at matched coverage, and whether the gain persists under an unseen transformation sequence. Test a compact probabilistic fusion model with explicit missing/invalid states against simple source-aware rules.

A contribution would identify which evidence combinations justify which limited claims. If the strongest single detector is better, show when extra evidence is redundant and what its cost is. Do not claim cryptographic verification proves that an image depicts reality.

#### 5. How would we do it?

Use a modest, rights-checked set of known real and generated images, with origin recorded independently of any detector. Start with hundreds of source groups, expanding only after profiling. Apply an open watermark and local signed record under a balanced design to **both** origin classes, including absent states; otherwise watermark presence simply leaks the target label.

Create metadata removal, recompression, resize and conflict conditions from the same sources. Preserve explicit states: present-and-verified assertion, absent record, invalid record and unreadable tool output. A valid assertion is useful only under its declared signer trust assumption; our local keys create a controlled experiment, not a deployed trust network. Arbitrarily marked real images must not be called AI-generated because a watermark was recovered.

Compare the strongest calibrated detector, a simple source-aware rule, naive voting and one lightweight learned fusion model. Keep all variants of a source in one split. Reserve a generator/transform condition for testing, using separate method-development and calibration data. Report wrong-origin claims, false accusations on real images, coverage and inference cost; add source-level uncertainty intervals. Compare at equal coverage and remove each evidence channel in turn to test its actual contribution.

**Minimum:** whole-image origins, one detector, one open watermark, local signed records and one fusion comparison. **Stronger:** a second detector and held-out generator. **Optional:** partial edits. Missing metadata never establishes “real.”

#### 6. Is it feasible for us?

**Challenging**, mainly because valid labels and evidence semantics require care. A feasible narrow version uses frozen models and CPU metadata verification, with T4 watermark/detector inference in small batches. The signing library and pretrained model routes exist; installation, weight access, memory and runtime remain untested. No paid service or large model training is necessary.

**Pre-defence:** literature distinction, precise evidence meanings, threat assumptions, experiment design and access plan. **Afterwards:** build controlled evidence variants, run the comparison and analyze errors within 4–6 months. Omit partial-edit localization to keep it finishable.

#### 7. Main risks

- **Trivial labels or unearned trust:** independently balance evidence presence and origin; disclose exactly which signer assertions the experiment trusts.
- **Engineering integration replaces research:** establish the unresolved decision problem and compare against a strong single detector and simple rules.
- **Three subsystems consume the calendar:** freeze one implementation per channel; stop expanding if the minimum experiment is not stable.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 15 | 18 | 16 | 13 | 10 | **72/100** |

Relevant and testable, but close prior work and evidence-design complexity make it a third option. The score assumes a proposal by Month 3, not complete integration, and a narrow whole-image study by Month 6. **Novelty is uncertain.**

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

We would study what happens when different clues about an image disagree. A detector may suspect AI generation while the origin record has disappeared, or a watermark may be present on a genuine photo. We would create controlled examples with known histories and compare simple rules with a small fusion model. The goal is to reduce unsupported claims while still deciding useful cases. We would not treat a signature, watermark or missing record as automatic proof that an image is real or fake.

**B. Faculty pitch — about 45–60 seconds**

This project would investigate image-origin decisions when pixel evidence, watermarks and signed provenance are incomplete or conflicting. These signals already exist, so combining them is not our claimed novelty. We would test whether explicitly representing absence, invalid records and disagreement improves decisions over calibrated single-detector confidence and simple source-aware rules. We would use known-origin images, controlled marking and local signing, with the same transformations applied across labels. We would measure false claims, coverage and cost on held-out source groups. The largest challenge is designing valid evidence rather than merely connecting tools. At pre-defence we would present the literature, differentiated question, trust assumptions and evaluation plan; a complete verification platform would not be required.

**C. Likely faculty questions**

1. **What is the research beyond integration?** A controlled test of missing/conflicting evidence and one decision rule against strong simpler alternatives; prior fusion work may still preempt it.
2. **Where do reliable origin labels and tools come from?** From rights-checked source histories and controlled experiments, using pretrained detectors, open watermark weights and local signing. Access and installation still need trials.
3. **Does a valid signature prove a photograph is real?** No. It validates a signed assertion under a trust policy. Our proposal and pre-defence must distinguish that from factual truth and from the original creation process.

## Part C — Personal recommendation

Discuss **Candidates 1 and 2 as close alternatives**, while treating sampling, annotation and novelty as real decision conditions. First inspect existing participant/site metadata, compare the direct paper and newer work, and find out whether multiple sites can recruit overlapping adult age groups. An approval or recruitment delay is not the same as failing a scientific hypothesis; judge it against the remaining calendar.

**Candidate 2 has the strongest direct documented NLP connection** and may be preferable if you favour NLP or cannot obtain an interpretable handwriting sample. It is not annotation-free, and the paired-text release does not solve span labelling. Candidate 3 is worthwhile if the team particularly wants forensics and is comfortable with evidence semantics, but it has more moving parts.

The remaining PDF topics are not discarded as research fields. Topics 1–2 add repository analysis, test execution and software-engineering scope. Topic 5 requires reliable medical grounding labels rather than treating every visual question as spatially annotated. Topic 6 needs actual hardware measurements to retain an energy claim. Topic 7 adds agent-security and task-success evaluation. Topic 3 has especially direct overlap: [VersionRAG, 2025 preprint](https://arxiv.org/abs/2510.08109) already models versioned document evolution, and [LibEvolutionEval, NAACL 2025](https://aclanthology.org/2025.naacl-long.348/) studies version-specific code generation. Revisit it only with a clearly different scientific question; a version-aware GraphRAG wrapper is not enough.


## Supervisor-background review: how to read the assessment

The following table separates **our interpretation** of fit, gap, contribution and feasibility. The publication facts and verification limits are documented in [the overall file, Section H](OVERALL_TEAM_COMPARISON_AND_RECOMMENDATION.md#h-supervisor-background-verified-evidence-and-limits). "Adjacent" means transferable experience, not a verified publication on this exact problem. No entry predicts approval or publication. The original numerical scores measure broad domain alignment and planning judgements; their alignment points are **not** a measurement of the supervisor's specialist expertise. Small score differences should not decide the thesis.

The table covers every original submission, including alternatives that were not retained as detailed candidates. Titles below follow the originals; the narrower titles in the detailed profiles are proposed research framings. All feasible versions assume free Colab or CPU, small models or frozen features, no paid API, and one main experiment. At Month 3, present the closest literature, remaining gap, controls, data permissions and a credible completion plan; a small access/runtime pilot is useful. No runtime or successful baseline is claimed here.

| Original topic | Supervisor alignment and closest work | Evidence-supported gap | Meaningful contribution / publication potential | Practical 4-6-month assessment |
|---|---|---|---|---|
| Screenshot- and Code-Graph-Guided Software Bug Localization | Limited verified direct fit; visual ML experience does not establish software-repository localization expertise. | Unresolved; multimodal bug-localization competitors and issue/repository leakage need review. | Potential if visual evidence adds reproducible value beyond strong text/code baselines. | Challenging: repository setup, reproducible bugs and graph construction compete with research time. |
| Neuro-Symbolic Test Synthesis for Filtering Incorrect LLM Code Patches | Limited direct fit; Bangla NLP classifiers do not demonstrate program verification expertise. | Unresolved; patch correctness and test-generation work must be compared directly. | Potential only if new tests reject incorrect patches without rejecting correct alternatives; execution evidence is essential. | Challenging: sandboxed execution, dependable correctness labels and benchmark contamination checks. |
| Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation | Adjacent NLP, but no verified versioned-RAG study. | Weak broad novelty: VersionRAG and LibEvolutionEval already cover close questions. | A distinct constraint/version failure and controlled correction could contribute; a GraphRAG wrapper would not. | Moderate only after narrowing; retrieval and small-model evaluation can avoid paid APIs. |
| Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance | Adjacent CV classification; no verified provenance/watermark-security publication. | Conditional, low: fusion methods exist and missing credentials do not mean synthetic origin. | Explicit missing/conflicting states plus calibrated evidence could be useful if better than strong single-source rules. | Challenging but a narrow controlled image-only experiment is possible. Retained third option. |
| Spatial Grounding and Selective Abstention for Medical Visual Question Answering | Medical imaging is documented by the brain-tumor CNN paper; grounded VQA and abstention are separate methods. | Unresolved: medical classification experience does not establish a spatial-VQA gap. | Potential with valid region evidence and separate grounding/answer/abstention tests, not attention pictures alone. | Challenging: grounded medical labels and model size are greater risks than basic CNN compute. |
| Adaptive Image Preprocessing for Energy-Efficient TinyML Vision | Adjacent CV/IP and classifier comparisons, not verified TinyML energy measurement. | Conditional: adaptive preprocessing needs comparison with ordinary thresholds and bypass rules. | A measured accuracy/energy trade-off across realistic conditions could contribute. | Moderate with access to one target device; CPU/GPU timing alone cannot justify an energy claim. |
| Region-Level Visual Trust Tracking Against Prompt Injection in Computer-Use Agents | Limited verified direct fit; no verified agent-security publication. | Unresolved and fast moving; threat model and strong attack/defence comparators are essential. | Potential if trust tracking reduces attacks while preserving task success. | Challenging: agent runtime, reproducible attacks and small local-model limitations make scope risky. |
| Span-Level Detection of Human-Edited AI Text in Bangla | Strongest direct NLP connection: Bengali e-commerce emotion, BanglaSportsEmotion and Bengali spam classification. These are classification/annotation studies, not span-origin detection. | Conditional: SemEval mixed-text boundaries and paired Bangla data already exist; human post-editing and source/generator transfer must supply the difference. | Logged revisions, explicit ambiguous labels and editing-aware comparisons could produce useful evidence. Publication depends on valid labels and a differentiated result. | Moderate with small Bangla encoders; construct mixed-text labels, split by source/author and generator, and budget human checking. Retained NLP option. |
| Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting | Adjacent CV and local-data collection: facial comparison, RiceLeafBD and TeaLeafBD. No verified handwriting-demographics paper by the supervisor. | Conditional and narrower after Ismail et al. 2025: age prediction, small models and multi-site collection alone are not new. The remaining question concerns transfer after confound control. | A controlled resource and a tested explanation of transfer failures could contribute. More institutions without demographic overlap add little scientific value. | Moderate compute, uncertain recruitment. Keep age primary, gender exploratory; confirm overlapping adult groups and permissions before committing. |

### What multiple institutions and age groups would actually add

**Documented counterevidence:** the 2025 age-group paper above is closer to the proposed task than a general handwriting survey. [BanglaHand, released 25 October 2026](https://data.mendeley.com/datasets/n4sjstdzfy/1), also describes common prompts, writer identities and controlled capture for 42 writers. Its task is handedness, not age/gender; its listed manuscripts are submitted, not verified publications. Controlled collection alone is therefore not our novelty claim.

**Our interpretation:** institutions are environments for a transfer test, not independent demographic labels. Collecting children only at schools and adults only at universities makes institution and age difficult to separate. Adding institutions without overlapping age/education groups can reinforce this problem. Adult employees, alumni or community participants may improve overlap, but access is unconfirmed. Several age groups permit a harder question than a single young/old threshold; the group boundaries must be justified and comparable across sites. Changing from children to adults is not itself a scientific contribution.

Use one capture setup across sites and a paired second-device subset so phone differences are not mistaken for age. Keep all pages and crops of each writer together. Record age band and relevant education information separately from images; compare metadata-only, background-only, simple handwriting features and a small CNN. The central hypothesis is that a pre-specified foreground/background control improves unseen-site age-group prediction over ordinary augmentation. Report results that challenge it. If the nuisance controls remove apparent performance, that may be informative with enough independent writers, but cannot prove age has no relationship with handwriting.

A completely untouched institution tests transfer to that particular institution. Three development sites and one final site do not establish nationwide generalization, causal age effects or fairness across all groups. Wider age recruitment, especially minors, increases approvals and collection time. Keep gender exploratory, respect self-description and do not claim handwriting reveals a person's identity or biological sex. The strongest defensible result would explain a reproducible transfer failure and test a response; simply collecting more samples or obtaining high random-split accuracy is insufficient.

**Updated choice:** handwriting remains a conditional candidate, not a verified best gap. Bring it and the Bangla revision-span topic to the faculty as close alternatives. The latter has stronger direct documented NLP alignment; handwriting has a potentially useful controlled-image study but greater access uncertainty. The old 80 versus 78 scores do not settle this decision.
