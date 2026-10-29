# Team comparison and recommendation — Anika, Fahmid and Nusaiba

**Independent decision brief · Leading University · 28 October 2026**

## A. Executive summary

**Take the controlled Bangla handwriting study and Bangla revision-span study to the faculty as close alternatives, with document text-forgery localization as the main CV backup.** The handwriting study offers a meaningful controlled question about age-group prediction across institutions, but it deserves commitment only if the team can obtain overlapping demographic groups and distinguish its contribution from existing work. The old 80/100 handwriting, 79/100 document and 78/100 Bangla-text scores are close planning judgements, not evidence of a clear winner. The new supervisor review supports direct Bangla NLP experience but does not resolve the novelty or recruitment gates.

The handwriting thesis should make **age groups the primary task** and treat self-reported gender prediction separately as exploratory. It must not depend on obtaining strong gender accuracy. The document alternative has less participant recruitment, but still has data-access and novelty conditions. Neither topic is a guaranteed publication or a ready-to-run project.

This review follows the current request: **4–6 months overall; a literature- and methodology-focused pre-defence around Month 3**. Older workspace reports demanding completed baseline results by Week 8 or Month 3 are not used as universal requirements here. No official departmental schedule was established from the consulted documents; confirm dates with the supervisor. A small pilot is valuable supporting evidence, not a compulsory completed model.

## B. Master comparison table

Scores are relative planning judgements using gap/novelty **30**, feasibility **25**, timeline **20**, experimental quality **15**, alignment **10**. They match the individual files. Candidate labels below now use the original submission titles; the detailed profiles retain the narrower framings. The alignment component measures the broad domain mandate, not demonstrated supervisor specialization. See Section H for a separate evidence-based assessment. A serious unmet condition outweighs a numerical total. “Conditional” means a plausible narrower contribution still needs a closest-work or access check.

| Candidate | Original proposer | Main domain | What we would investigate | Potential contribution | Feasibility | Novelty confidence | Score |
|---|---|---|---|---|---|---|---|
| Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting | Fahmid, additional brief | CV / pattern recognition | Whether age-group predictions survive unseen writers/sites and capture/education controls | Controlled multi-site evidence and one tested nuisance-reduction procedure | Moderate; sampling gate | Conditional; distinct controlled design needs confirmation | **80/100** |
| Can AI Detect Exactly Where a Document Has Been Forged? / Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents | Anika Topic 5; Nusaiba Topic 1 | CV / IP / forensics | Whether preserving text scale improves small-edit localization at equal processing cost | Validated patch-selection comparison under phone/template transfer | Moderate; access and mask-quality gates | Conditional; text aggregation/localization is crowded | **79/100** |
| Span-Level Detection of Human-Edited AI Text in Bangla | Fahmid Topic 8 | NLP / LLM evaluation | Whether logged assisted revisions remain detectable after editing and generator change | Revision protocol and editing-aware localization evidence | Moderate; annotation needed | Conditional; mixed-text work must be checked | **78/100** |
| Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? | Nusaiba Topic 2 | IP / CV | Whether a cheap bypass rule transfers across noise conditions and detectors | Detection-versus-cost decision and small-object analysis | Moderate | Conditional, modest; restoration gates already exist | **75/100** |
| Does an AI Image Detector Know When It Should Say “I’m Not Sure”? | Anika Topics 3 and 8; conditions from Topic 1 | CV / uncertainty | Whether confidence/disagreement rules transfer when both factors change | Controlled interaction and calibration comparison | Moderate | Conditional, low; close 2025–2026 work | **73/100** |
| Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance | Fahmid Topic 4 | CV / forensics | Whether explicit evidence states improve decisions over a strong single detector | Tested decision procedure with limited, traceable claims | Challenging; narrow minimum exists | Conditional, low; integration alone is insufficient | **72/100** |

Anika and Nusaiba have **two** shortlisted options each; Fahmid has **three**. The shared document idea is counted once in this master table. These are proposal origins, not separate thesis assignments.

## C. Leading candidates for discussion (not a new numerical ranking)

### 1. Bangla handwriting generalization

This stands out because the scientific question can remain useful without promising a successful demographic classifier: what information transfers after controlling obvious collection clues? The team would use common Bangla tasks, seek age/education overlap across institutions, compare small models and test one foreground/background-control procedure.

The task itself is established by the [2025 children's age-group study](https://doi.org/10.1007/s11042-025-20977-x) and the [2020 direct Bangla study](https://doi.org/10.1145/3411174.3411188). [BanglaLekha's paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5382023/) also describes institution codes. The differentiator must therefore be the **controlled question and evidence**, not simply holding out a site or collecting more handwriting. The unresolved concern is whether the proposed sample can disentangle age, education, site and capture sufficiently to test that question. Modest compute is an advantage; recruitment is the critical resource.

### 2. Small document-edit localization

This is the clearest alternative for a team preferring CV without participant recruitment. We would use reference localizers and controlled fictional receipts to compare whole-page resizing, ordinary tiles and text-size-aware selection at matched computational cost. A held-out phone and layout test would show whether the result transfers.

The contribution cannot be “locate document tampering”: [DocTamper](https://github.com/qcf-568/DocTamper), [AAAI 2026 text aggregation](https://ojs.aaai.org/index.php/AAAI/article/download/37122/41084) and [DocForge-Bench, 2026 preprint](https://arxiv.org/abs/2603.01433) establish close competition. The first unresolved issues are whether equivalent patch selection already exists and whether suitable data/checkpoints and accurate capture masks can be obtained. The minimum avoids signatures, stamps, identity documents and a second print/scan-classification project.

### 3. Bangla assisted-revision localization

This offers a substantive NLP route with manageable models. The team would record localized revisions and human post-edits, train sentence-level reference models and an editing-aware comparison, then test on another generator family and source groups. The possible contribution is a controlled revision study, not another whole-document classifier.

The [September 2026 paired-text release](https://data.mendeley.com/datasets/9gffsw9mjy/5) supports an initial resource search but does not provide the required mixed-revision ground truth. [SemEval-2024 Task 8](https://aclanthology.org/2024.semeval-1.279/) already studies transition boundaries. The largest concern is valid labels: a human-edited sentence can be mixed or ambiguous, so logs and explicit categories are essential. This is a co-leading option for faculty discussion, especially if the team prefers NLP or handwriting recruitment cannot provide overlapping groups.

### 4. Denoising bypass for detection

This is a reasonable public-data IP option: corrupt images with existing object boxes, use a frozen denoiser and detector, and test a small rule that sometimes skips denoising. The comparison needs to include a simple noise threshold and another detector, rather than merely show that image-quality scores and detection disagree.

The September 2026 preprint [*Restore What Matters*](https://arxiv.org/abs/2609.13791) already includes selective restoration and bypassing clean inputs. This limits the novelty of the broad idea. Retain the candidate only if a distinct, inexpensive cross-condition decision remains after reviewing the full competing methods. Data convenience is a reason to consider it, not proof of scientific originality.

## D. Bangla handwriting verdict

**Strong candidate for the main thesis, provided specified conditions are met.** That verdict applies to the reframed controlled study, not to the original generic age-and-gender detector. The proposed working title is **Age-Group Estimation from Bangla Handwriting Across Institutions: Separating Writing Signals from Collection Effects**.

The primary questions concern writer/site generalization, alternative explanations and one nuisance-reduction intervention. Our minimum is an adult age-group study; gender remains a separate empirical question. A weak gender result would leave the age, confound and transfer analyses intact. Weak age results could also be useful if sufficiently precise and replicated, but an inadequate sample cannot establish absence of a signal.

**Before commitment, answer three practical questions:**

1. Do existing public metadata and the closest follow-up papers already support the same controlled experiment? [Boise State's resource](https://experts.boisestate.edu/en/datasets/boise-state-bangla-handwriting-dataset-2/) already offers controlled writing and matched capture, so those features alone do not justify new data. Establish missing adult/site/education coverage or another specific experimental need—not simply another district list.
2. Can at least several sites recruit overlapping adult age bands, with relevant education overlap? Start with an approved 24–36-person logistics pilot, then consider roughly 240–360 writers across four sites. These are planning ranges with assumptions and precision limits explained in Fahmid's file, not established statistical requirements.
3. Is the approval/recruitment calendar compatible with the actual completion date? Confirm consent, storage, withdrawal and sharing requirements before collection. Minors are optional and need the institution's additional guardian/assent process.

Reserve a whole site for final testing and keep all material from each writer in one split. Do not tune on the final institution or count character crops as independent participants. Match devices across sites, remove demographic forms from images, and include metadata/background checks. Report where confounds cannot be separated. One final institution supports one transfer test, not nationwide fairness or universal generalization.

Compared with document forensics, handwriting has greater recruitment uncertainty but a potentially richer controlled-data contribution. Compared with Bangla text revision, it avoids ambiguous textual authorship boundaries but introduces human-participant responsibilities. Neither advantage guarantees that it is better. Its first-place score is conditional and close enough that actual access should determine the final choice.

## E. Recommended team direction and backup

**Conditional collection-led direction:** handwriting, age-group first. The Bangla revision-span topic is a co-leading NLP option; its stronger direct supervisor alignment does not establish a stronger research gap. Use the first month to establish whether the differentiated question and sampling design are credible. Do not require high pilot classification accuracy; a logistics pilot tests access and protocol. Do not turn a missed arbitrary week into an automatic rejection if the remaining timeline still works.

**Main team backup:** document text-forgery localization. During the same first-month decision work, check the closest patch-selection methods, data permissions/checkpoints and a few capture-mask examples. After choosing, pursue **one thesis**. Do not combine handwriting demographics, document forensics and AI-text detection to accommodate everyone.

For whichever topic is selected, divide work into coordinated responsibilities: data/permissions and provenance; reference implementations and controlled intervention; evaluation, uncertainty and writing. Rotate review of each other's work so no person becomes the sole owner of the research question or the GPU queue.

## F. Timeline and first-month plan

| Period | Main work | Useful evidence, without requiring completed research |
|---|---|---|
| Month 1 | Read the closest studies; define the gap and questions; assess permissions, data and scope; select one direction | Resource inspection, recruitment-cell map or document access route |
| Month 2 | Refine methodology, controls, labels and evaluation; begin approved collection or implementation as practical | Small collection/capture trial, model-loading or runtime check |
| Month 3: pre-defence | Present organized literature, problem, evidence-supported preliminary gap, questions, justified method, limitations, dataset/resource plan and remaining schedule | Pilot observations or access evidence strengthen the proposal; full data/training/results are not universal requirements |
| Months 4–5 | Complete collection and implementation; run reference methods, one intervention and held-out evaluation | Save split IDs, versions, predictions and quality checks as research proceeds |
| Month 6, if available | Replication, uncertainty/error analysis, permitted release, writing and refinement | Final claims tied to actual evidence; optional extensions only after the core study works |

If the official deadline is **four months**, approved collection and basic implementation should begin during Months 2–3 where possible. Reserve Month 4 for completion and analysis, keep writing throughout, and drop optional age bands/tasks or extra model families. Starting the entire experiment only after Month 3 would make that shorter schedule unrealistic. If six months are available, extra sites or external validation are more valuable than unrelated features.

### First four weeks

| Week | Priority | Team discussion output |
|---|---|---|
| 1 | Each member reads a closest paper; compare the direct handwriting study, dataset metadata and document competitors | Explain what is established and formulate one candidate question in plain English |
| 2 | Inspect actual participant/site linkage and data terms; map adult age/site/education overlap; establish the ethics/access route; check backup method overlap | Decide what would make each leading topic untestable or redundant |
| 3 | Draft the chosen sampling/split/metric plan; submit permissions; if already authorized, test a small collection or capture workflow | Separate the minimum study from optional extensions; estimate workload from observations |
| 4 | Choose with the supervisor; resolve the contribution and remaining calendar; allocate coordinated responsibilities | One coherent proposal direction and backup decision, with pending conditions stated honestly |

No participant recruitment should precede the required approval. If a pilot is pending, progress on literature and protocol remains valuable. If GPU access is unreliable, start with CPU features, small pretrained inference and cached scores; none of the minimum studies depends on paid APIs.

## G. Presentation-ready handwriting pitch (if this option is selected)

> We propose to study whether age-group estimates from Bangla handwriting remain useful for new writers from another institution. This task already exists, so we are focusing on generalization and collection effects. We would use common writing tasks, overlapping adult age groups across sites, simple reference models and one procedure to reduce background and capture shortcuts. All samples from a writer would remain together, and one institution would be reserved for final testing. Gender would be exploratory rather than a promised successful predictor. At pre-defence we intend to explain the literature, preliminary gap, research questions, methodology, sampling and ethics plan, and completion schedule. We will commit only if the scientific distinction and recruitment design are credible.

### Basis and limits of this recommendation

The original three PDFs and Fahmid's brief were read directly. Relevant existing context came from `THESIS_RESEARCH_MASTER.md`, `THESIS_TOPIC_SHORTLIST.md`, `THESIS_TOPICS_SIMPLE_GUIDE.md`, `FEASIBILITY_AND_METHODOLOGY.md`, `ADVISOR_BRIEF.md`, `thesis_shortlist_analysis_and_verdict.md`, and the existing `team_topic_analysis/` reports. That folder is the discovered Antigravity output. No `archive/` material was analyzed. `LITERATURE_EVIDENCE_MATRIX.md` was found inside the Antigravity folder, not as a root file.

The new judgement differs from the previous analysis in several material ways: it follows the clarified pre-defence expectations; recognizes existing institution metadata; treats the text benchmark as 4,008 **texts**, not pairs or ready-made spans; and uses the actual [BanglaWriting dataset terms](https://data.mendeley.com/datasets/r43wkvdk4w/1), CC BY-NC 3.0. Human editing is not automatically free of consent/reuse considerations. Recent abstention and version-aware retrieval work also restricts broad novelty claims. No dataset download, benchmark reproduction, participant collection or runtime measurement is claimed. The linked literature checks are targeted, not an exhaustive systematic review, and some sources were available only as abstracts or excerpts, as marked in the individual files.

### Questions to resolve with the supervisor

1. Does the controlled handwriting question meet the expected thesis contribution, with age groups primary and gender exploratory?
2. Which ethics, consent, image-sharing and multi-institution permission processes apply, and can the department help establish access?
3. What are the official pre-defence and final submission dates, and what proposal or pilot evidence does this faculty actually expect at pre-defence?
4. Which of the controlled handwriting and Bangla revision-span questions is scientifically stronger given actual access, and is document forensics a suitable CV backup?

## H. Supervisor background: verified evidence and limits

### Identity and source coverage

**Documented facts:** the [Leading University faculty page](https://www.lus.ac.bd/author/jalal/) identifies Md. Jalal Uddin Chowdhury in CSE and lists broad ML, CV, NLP and related interests. The supplied [ResearchGate profile](https://www.researchgate.net/profile/Md-Jalal-Uddin-Chowdhury) and [ORCID](https://orcid.org/0009-0000-8439-717X) were checked against that identity. ORCID's public JSON/API record was accessible and contained matching employment and works. ORCID and ResearchGate are author-managed records, not independent validation of every result. The supplied [Google Scholar page](https://scholar.google.com/citations?user=GEihmiAAAAAJ&hl=en) returned HTTP 429; this is not a complete Scholar audit or a bibliometric assessment.

Representative authorship, titles, venues and DOIs were checked against publisher records or Crossref-deposited metadata. Abstracts, author full text and dataset records were checked where accessible. A metadata check verifies the bibliographic record, not experimental validity. The table states these limits rather than treating all papers as fully audited. No dataset archive, model or runtime was tested in this review.

| Verified publication/resource | Source check and demonstrated connection | What it does not establish |
|---|---|---|
| [Optimizing Facial Recognition: An Analytical Comparison of Traditional and Deep Learning Approaches, ICoDSA 2024](https://doi.org/10.1109/ICODSA62899.2024.10651632) | Crossref title, venue and coauthorship verified; supports recognition/model-comparison experience. | Metadata alone does not verify splits/results; face recognition does not establish iris, handwriting-demographics or forgery expertise. |
| [Performance Analysis for Convolutional Neural Network Architectures using Brain Tumor Datasets: A Proposed System, IWAIIP 2023](https://doi.org/10.1109/IWAIIP58158.2023.10462886) | Crossref and official university abstract verify coauthorship and MRI/CNN classification focus. | No verified spatial VQA, clinical validation or patient-disjoint evaluation from this check. |
| [TeaLeafBD: Evaluation of a Proposed Dataset for Enhanced Tea Leaf Disease Identification Using Baseline Models, QPAIN 2025](https://doi.org/10.1109/QPAIN66474.2025.11171904) | Crossref verifies title and coauthorship; relevant to dataset evaluation and leaf-disease classification. Full methods not obtained. | Dataset counts, site splits and collection protocol are not established by metadata. |
| [RiceLeafBD, January 2025 arXiv preprint](https://arxiv.org/abs/2501.08912); [dataset V1](https://data.mendeley.com/datasets/kx9rx8p2mz/1) | Preprint authorship and repository checked. The CC BY 4.0 release describes 1,555 images, four classes and smartphone collection in Sylhet/Dhaka. Supports local visual-data collection experience. | The preprint is identified as such. Repository descriptions are not independent experimental replication; plant collection does not establish human-participant recruitment expertise. |
| [BanglaSportsEmotion, ICCIT 2025](https://doi.org/10.1109/ICCIT68739.2025.11491620); [dataset](https://data.mendeley.com/datasets/ykxsndr53y/1) | DOI/authorship, author text and repository checked. The release describes 8,582 Bangla comments with four emotion labels, CC BY 4.0. Supports local NLP annotation and transformer/classical comparisons. | Emotion labels are not AI-origin spans. Released comment/class columns do not establish available source/author identifiers for new leakage-resistant splits. |
| [A Novel Bengali Spam Comment Dataset With Transformer-Based Classification for Social Media Content Moderation, ICCIT 2025](https://doi.org/10.1109/ICCIT68739.2025.11490210); [dataset V2](https://data.mendeley.com/datasets/s2gxmnjrt8/2) | Crossref verifies paper/coauthorship. Repository describes 9,000 binary-labelled comments and CC BY 4.0. | Spam is not AI authorship. Inspect actual files before assuming schema, provenance or suitability for another task. |
| [Ensemble and Transformer Models for Emotion Recognition in Bengali Consumer-Goods E-Commerce Comments, IDAA proceedings 2026](https://download.atlantis-press.com/proceedings/idaa-25/126024924) | Publisher abstract verifies coauthorship, annotated Bangla comments and BanglaBERT-based classification. Directly relevant experience for a small-model Bangla-text study. | Does not answer human-post-editing, unseen-generator or span-boundary questions. |
| [SarcasmSense: A Novel Multitask Learning Framework for Vlog-Based Political Sarcasm and Irony Detection, IEEE Access 2026](https://doi.org/10.1109/ACCESS.2026.3674402) | Crossref/ORCID and author-uploaded text verify coauthorship and audiovisual sarcasm/irony learning. | Sarcasm recognition is adjacent to video work, not evidence of multimodal deepfake detection, rare-event retrieval or agent security. |

**Attribution caution:** another [teaLeafBD Data in Brief article](https://doi.org/10.1016/j.dib.2025.111769) has a similar name and a different author list. Its 5,278-image figure must not be attached to the supervisor's QPAIN paper without establishing the relationship. Same names and similar datasets are not evidence of shared authorship.

**Interpretation:** the strongest demonstrated connections are visual classification, medical-image classification, Bangla text classification/annotation and local dataset work. This targeted review did not verify his authorship of banknote recognition, handwriting demographics, task-aware restoration, cross-material defect retrieval, document forensics or agent-security research. That is a limit of this review, not a claim that he has never worked on them. Broad CV or NLP alignment can support a discussion; it cannot substitute for the missing specialist methods or predict his personal preference.

### Focused comparison of the five directions requested

The individual files contain separate fit/gap/contribution/feasibility assessments for all 27 submitted entries, counting Nusaiba's alternatives and Fahmid's extra brief separately. Anika and Nusaiba share a document-forensics direction; this count is not 27 independent research areas. These five directions merit the following comparison, independent of the old numerical ranks.

| Original topic | Demonstrated supervisor fit | Gap strength | Possible undergraduate contribution / publication case | 4-6-month practicality |
|---|---|---|---|---|
| Cross-Institution Generalization of Demographic Estimation from Offline Bangla Handwriting | Adjacent: facial comparison and local leaf datasets; no direct demographic-handwriting paper verified. | Conditional. Existing Bangla age/gender and children's age-group studies rule out the basic task as a gap. | Explain whether age signals survive controlled institution transfer; test one nuisance-control method. A well-supported negative result may help, but a small inconclusive sample is insufficient. | Low compute; highest recruitment/approval risk here. Multiple sites help only with overlapping demographics and controlled capture. |
| Span-Level Detection of Human-Edited AI Text in Bangla | Strongest direct NLP connection through e-commerce emotion, sports emotion and spam work; the target remains different. | Conditional. Existing mixed-text boundary tasks and paired Bangla texts require a precise human-editing/transfer question. | Logged mixed revisions, defensible ambiguous labels and one editing-aware comparison under unseen source/generator conditions. | Moderate; small encoders fit the intended resources. Annotation, text reuse and generator access are the main gates. |
| Currency and banknote recognition for visually impaired users, on-device | Adjacent local visual-data and classifier experience; no direct banknote publication verified. | Weak as application-building; conditional for a specific physical-note/device/refusal study. | Measure when a small model should refuse on difficult images, comparing confidence rules and phone latency. An app or voice output alone adds little research evidence. | Moderate with one available phone and identified physical notes; public processed images alone cannot validate difficult field conditions. |
| Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? | Adjacent IP and downstream classification, not verified restoration specialization. | Modest and conditional: task-driven restoration and selective bypass already exist. | A distinct low-cost rule that transfers between corruption conditions/detectors, with a matched-cost small-object analysis. | Most predictable public-data workflow of these five; novelty is its larger risk. |
| Fine-Grained Image Retrieval for Small Surface Defects | Adjacent visual-data experience; no verified industrial retrieval paper. | Conditional: retrieval exists; cross-material relevance and context shortcuts need a closer methods review. | Test defect-shape versus material similarity with checked relevance labels and held-out materials. | Moderate compute but uncertain labels. Do a small relevance-label pilot before choosing it over restoration. |

No row implies a promised publication. The publication case depends on a distinct question, credible comparisons, sufficient independent examples, transparent limitations and results that answer the question. Local relevance or a supervisor coauthorship does not supply novelty. A useful thesis can remain valuable even if it is not accepted by a publication venue.

### Handwriting decision after the new evidence

[Ismail et al. 2025](https://doi.org/10.1007/s11042-025-20977-x) is direct counterevidence to a broad age-group novelty claim. Its publisher abstract describes children's age groups and lightweight features alongside deep methods; the data-availability statement says the data are confidential. Full methods were not accessible, so this review cannot certify or criticize its writer/site split. It does not establish that the proposed adult institution-transfer question is answered, but its complete methods must be obtained before claiming that question is new.

Multiple institutions increase the number of environments observed; they do not by themselves remove confounding. Schoolchildren at one site and adults at another cannot cleanly separate age from institution, education or capture. Common content, overlapping adult age/education groups, controlled devices, writer-level splits and background/metadata comparisons make the study interpretable. A final untouched institution supports a specific transfer test, not nationwide generalization. More age groups increase recruitment and uncertainty; gender should remain exploratory. Fahmid's file sets out these controls and the relevant existing resources in detail.

**Updated recommendation:** do not use supervisor similarity to declare handwriting the winner. Discuss handwriting and Bangla revision spans as close, conditional options; favour the one whose differentiated question and data access can actually be defended. Retain document-edit localization as the shared CV backup. Among banknotes, restoration and defects, restoration currently has the clearest bounded workflow, while banknotes and defect retrieval first need stronger split identifiers or relevance labels. None is promoted to a detailed shortlist merely because a related supervisor paper exists.
