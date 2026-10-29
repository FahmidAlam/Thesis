# Anika — topic shortlist and faculty pitches

**Independent review: 28 October 2026.** Source: `final shortlist by team members/Anika.pdf`, pages 1–2. These are proposals for the **whole three-person team**, identified by their original proposer.

## Part A — Quick overview

Examine **document text-forgery localization** first. It offers a concrete visual problem, known reference models, and a manageable experiment about preserving tiny edited text during image processing. Keep **uncertainty in AI-image detection** as your backup, but its basic idea already has close competitors.

| Rank | Candidate | Submission source | Feasibility | Score |
|---|---|---|---|---|
| 1 | Can AI Detect Exactly Where a Document Has Been Forged? | Topic 5 | Moderate | 79/100 |
| 2 | Does an AI Image Detector Know When It Should Say “I’m Not Sure”? | Topics 3 and 8; Topic 1 supplies test conditions | Moderate | 73/100 |

Both are substantially reframed: locating a forgery or adding an “unsure” button is already established. The proposed research concerns a particular failure mechanism and a controlled response to it. **Novelty remains conditional**, meaning that a specific contribution looks plausible but has not been established as globally new.

This review checked original papers, official abstracts, and author repositories. No datasets or model weights were downloaded, and no experiments were run. Hardware figures below are planning choices, not measured performance. Pre-defence around Month 3 means literature, problem, gap, research questions, justified method and completion plan; a pilot helps but completed implementation is not required.

## Part B — Ranked shortlist

### Candidate 1 — Can AI Detect Exactly Where a Document Has Been Forged?

**Proposed narrower research framing:** Text-Size-Aware Localization of Small Document Edits Across Unseen Phones.

#### 1. Topic title and domain

**Domain:** Computer Vision and Image Processing, applied to document forensics. **Origin:** your Topic 5. Nusaiba independently proposed a closely related topic; this is one possible shared thesis, not two separate projects.

#### 2. Understand the idea

Imagine someone changes one digit in a photographed receipt. A whole-image classifier might flag the page without locating that digit. A localization model produces a map showing the suspected edited area.

The difficulty we would investigate is more specific: fitting a large page into a small model input can shrink that digit almost out of existence. We would test whether selecting high-resolution text patches intelligently helps more than ordinary whole-page resizing or equally expensive uniform patches. The final experiment would show original documents, edit masks, model predictions and comparisons across previously unseen phones and layouts.

#### 3. What has already been done?

[Qu et al., *Towards Robust Tampered Text Detection in Document Image*, CVPR 2023](https://github.com/qcf-568/DocTamper) provides DocTamper and the DTD reference implementation. Document text localization and robustness are therefore established tasks. The repository currently restricts the dataset to non-commercial use and describes an application/password process; training code requires contacting the authors. “Publicly described” does not mean unrestricted or instantly downloadable.

[Guillaro et al., *TruFor*, CVPR 2023](https://github.com/grip-unina/TruFor) supplies another pretrained localization system. [DocForge-Bench, March 2026 preprint](https://arxiv.org/abs/2603.01433) already compares pretrained methods across document datasets. Repeating a broad detector comparison would add little. [Yi et al., *Frequency Mining Empowered by Text Aggregation*, AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/37122/41084) also addresses subtle and dispersed text-tampering evidence.

**Potential gap, not verified novelty:** whether text-size-aware allocation of a fixed patch-processing budget improves localization of small edits after real phone capture, with both phone and document-template transfer. The strongest threats are existing text-aggregation and high-resolution localization methods that may already implement equivalent selection. We must compare their actual procedures before claiming a new method.

#### 4. What could our contribution be?

**Questions:** Does full-page shrinking disproportionately hide small edited characters? At equal processed-pixel budget, does text-size-aware patch selection recover more edits on an unseen phone and template?

Our hypothesis is that preserving character scale helps until capture blur destroys the evidence itself. A useful contribution would identify that boundary and test a simple patch-selection rule against strong alternatives. Merely showing that JPEG harms detection would be insufficient.

If smart selection does not beat uniform tiling, a useful result could still explain when resolution loss, rather than detector confidence, determines failure. That needs replicated, controlled evidence; a small negative comparison alone would not sustain a strong thesis.

#### 5. How would we do it?

1. Check DocTamper permission, labels and checkpoint access. Use DTD plus TruFor where their terms permit; do not make unavailable training code essential.
2. Create a modest set of fictional receipts with recorded one-word or one-digit edits and exact edit masks. Start with roughly 150–250 independent base documents across several layouts; finalize scale after a small capture trial. Each original and all its edited/captured copies form one group.
3. Photograph printed versions on three borrowed phones if available, using matched authentic and edited examples. This tests **edit-then-print-and-photograph**; it does not automatically cover every print/scan or post-capture editing attack. Register photographed pages to the source and manually check mask alignment. Capture both labels in every session so the phone or lighting cannot reveal the class.
4. Compare whole-page resizing, uniform overlapping tiles and text-size-aware tiles. Optical character recognition (OCR), which finds text regions, supplies text locations and estimated character size, not the true edit location. Count OCR cost and keep total processed pixels and patch count comparable.
5. Split by base document and template family before creating variants. Develop on two phones and reserve the third for final evaluation; also hold out templates. Keep original/edited pairs and all phone versions together by document. Report the phone and template shifts separately as well as jointly.
6. Measure region recall—how many edited areas are found—at a validation-chosen false-alarm budget on authentic pages. Also report pixel F1 and intersection-over-union, which measure agreement with the edit mask; separate small and larger edits. Resample independent document groups for uncertainty intervals.

**Minimum:** two pretrained localizers, one edit family, fixed-budget patch selection and a checked phone-held-out test. **Stronger version:** tune a small selection module only if baseline evidence supports it. **Optional:** a second edit type or Bangla text. Stamps, signatures and generative editing are outside the minimum scope.

#### 6. Is it feasible for us?

**Moderate.** The main work is data preparation, correct masks and fair comparisons, rather than training a foundation model. Plan 512-pixel patches, one image batch at a time, with sequential inference on a T4-class GPU. CPU inference can support a smaller study, but its runtime must be profiled before committing. Allow laptop RAM and disk space for images and cached prediction maps; no paid APIs are needed.

**By pre-defence:** understand the nearest methods; justify the scale-versus-capture question; specify splits, annotations, access conditions and comparisons. A few registered sample pages and a successful model-loading trial would strengthen this presentation.

**After pre-defence:** finish capture, reference-model runs, patch-selection comparison, unseen-phone evaluation and writing. Four months requires early access and narrow scope; five or six months gives more room for capture and replication.

#### 7. Main risks

- **A known method already selects the same patches.** Inspect AAAI 2026 text aggregation and modern document localizers; retain only a differentiated question or intervention.
- **Dataset/checkpoint access stalls.** Establish the route early. Team-authored documents can support a controlled minimum, but cannot replace all external validation if we claim broad document generalization.
- **Phone capture makes masks or clues unreliable.** Audit registration, retain an ambiguity boundary around masks, and test digitally resized images separately from photographed ones. Use two phones only if necessary, with a narrower device-transfer claim.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 20 | 20 | 17 | 12 | 10 | **79/100** |

The experiment is concrete and well aligned, but crowded literature, access and mask preparation prevent a higher score. The timeline covers proposal preparation by Month 3 and research completion within 4–6 months. **Conditional novelty; score does not remove the access gate.**

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

We want to find small altered parts of a document, such as a changed receipt amount. Existing models already do this, but shrinking a whole page can erase the tiny details they need. We would compare ordinary resizing with carefully chosen text patches, using the same processing budget. Then we would test on a phone and document layout the method has not seen before. We want to learn when preserving text detail helps and when capture damage makes detection unreliable.

**B. Faculty pitch — about 45–60 seconds**

Our proposed study investigates small text edits in photographed documents. The research question is whether a detector loses important evidence when a large page is resized, and whether selecting patches according to text size improves localization at the same computational cost. We would begin with established document-forensics models and controlled fictional receipts with known edit locations. We would compare whole-page processing, uniform tiles and our selection rule, reserving a phone and template families for testing. Our intended contribution is a validated explanation and response to resolution-related failure, subject to checking the closest methods. At pre-defence we would present the literature, preliminary gap, questions, dataset design and evaluation plan; completed experimental results would come later.

**C. Likely faculty questions**

1. **What is new if DocTamper already exists?** The task is not new. Our proposed difference is fixed-budget text-scale selection tested under phone and template changes. If existing methods already answer this, we must revise the contribution before commitment.
2. **Can you get data and run this?** There is an official access route, but we have not obtained the data or checkpoints. We can author a small controlled set and use pretrained inference; access and a runtime trial are early checks.
3. **What will be ready at pre-defence?** An organized review, specific gap, questions, proposed comparison, annotation and access plan, limitations and remaining schedule. A pilot is supporting evidence, not a requirement for finished training.

### Candidate 2 — Does an AI Image Detector Know When It Should Say “I’m Not Sure”?

**Proposed narrower research framing:** Selective AI-Image Detection Under Combined Generator and Image-Quality Shift.

#### 1. Topic title and domain

**Domain:** Computer Vision and uncertainty estimation. **Origin:** Topics 3 and 8, with transformations from Topic 1. “Selective” means the detector may decline uncertain decisions.

#### 2. Understand the idea

Suppose a detector confidently calls a real, heavily compressed photograph AI-generated. We would test whether a confidence rule can avoid such mistakes without refusing almost every image. The main challenge is **two changes together**: an unfamiliar image generator and an unfamiliar sharing transformation. The final system would return a prediction or “insufficient evidence,” with plots showing error against the fraction of images it accepts.

#### 3. What has already been done?

[Yumlembam et al., Scientific Reports 2025](https://doi.org/10.1038/s41598-025-28572-8) already combines uncertainty measures and rejection for AI-image detection, including unseen-generator evaluation. [*False Sense of Safety in Selective Signal Classification*, June 2026 preprint](https://arxiv.org/abs/2606.15153) studies risk control and generator shift. These directly challenge the idea that adding calibrated abstention is novel.

[UniversalFakeDetect, CVPR 2023](https://github.com/WisconsinAIVision/UniversalFakeDetect) provides a reference detector, while [Dual Data Alignment, NeurIPS 2025](https://github.com/roy-ch/Dual-Data-Alignment) provides a more recent comparison and addresses data-format bias. [GenImage's official benchmark](https://github.com/GenImage-Dataset/GenImage) already includes cross-generator and degraded-image tests.

**Unverified hypothesis:** calibrating on individually observed changes may fail on their unseen combination, and transformation-aware calibration may help at useful coverage. The June 2026 preprint is the strongest novelty threat; inspect its full experiment design before investing in this proposal.

#### 4. What could our contribution be?

Ask whether detector disagreement adds information beyond a calibrated single detector when generator and image quality change jointly. Then test whether a calibration set spanning several known quality levels improves that transfer.

The contribution must be a reproducible account of the interaction and an effective calibration choice, not “ensembles are uncertain.” If disagreement adds nothing, that could establish when the cheaper single detector suffices, provided the finding holds across meaningful test conditions.

#### 5. How would we do it?

Use a rights-checked subset of GenImage: for example, a planning cap of 2,000–4,000 independent source images spanning several generator families, not the full benchmark. The official repository links downloads; underlying real-image rights, archive size and selective download remain to be checked. Do not assume a repository license covers ImageNet-derived images or redistribution.

Cache scores from two reference detectors. Compare no rejection, calibrated single-detector confidence, disagreement-based rejection and calibration across known quality groups. Keep all crops and compressed versions of a source image in one split; deduplicate real images across generator folders. Freeze thresholds on a calibration set separate from method selection and testing. Hold out a generator family and a transformation composition, such as resize followed by recompression. Apply transformations equally to real and synthetic images and remove file-format shortcuts.

Report false accusations against real photographs, accepted-example error and **coverage**, the percentage receiving a decision. Compare methods at matched coverage, not at arbitrarily different rejection rates. Add a probability-quality measure such as the Brier score, the average squared prediction error. Bootstrap by original image. A nominal calibration guarantee does not automatically survive a changed generator or capture distribution.

**Minimum:** two frozen detectors, one calibration comparison and the four conditions: neither change, generator only, quality only, both. **Stronger:** test whether the intervention transfers to another generator. **Optional:** a third detector; no watermark or provenance subsystem.

#### 6. Is it feasible for us?

**Moderate**, with relatively easy implementation but difficult novelty. Inference at normal detector input sizes and CPU analysis of cached scores should suit a T4/laptop workflow. Storage and downloading may dominate; runtime remains unmeasured. Start with 100 images before expanding.

**Pre-defence:** closest-paper comparison, precise interaction hypothesis, metric definitions and accessible-subset plan; a small score-cache pilot is useful. **Full thesis:** controlled runs, calibration comparison, uncertainty analysis and writing in 4–6 months. No detector pretraining is required.

#### 7. Main risks

- **Direct prior-work overlap:** if the combined-shift experiment and remedy already exist, do not retain a renamed version.
- **Rejecting everything appears successful:** always report coverage and compare at matched acceptance rates.
- **Shared dataset shortcuts or correlated errors:** equalize encoding conditions, deduplicate inputs and compare against the strongest single detector.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 14 | 21 | 17 | 11 | 10 | **73/100** |

Execution is manageable, but close 2025–2026 work makes novelty uncertain. The score assumes a proposal by Month 3 and a modest inference study by Month 6; it does not certify the gap.

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

An image detector should sometimes admit that it cannot decide. However, simply adding an uncertainty threshold has already been studied. Our question is whether a rule that works for a new generator alone, or compression alone, still works when both happen together. We would compare a single detector with detector disagreement and a broader calibration set. The important result is whether fewer mistakes remain possible while still answering a useful fraction of cases.

**B. Faculty pitch — about 45–60 seconds**

We propose to study uncertainty in AI-image detection under combined changes in generator and image quality. Existing research already examines rejection and unseen generators, so our first task is to establish whether the combined-shift question remains distinct. If it does, we would use two pretrained detectors, separate development and calibration data, and a final test containing an unseen generator and transformation sequence. We would compare calibrated confidence with detector disagreement and calibration across quality conditions. We would measure false accusations, accepted-case error and coverage together. At pre-defence we would explain the competing work, precise gap, hypothesis and evaluation plan. The intended outcome is evidence about when uncertainty rules transfer, rather than a claim of universal fake-image detection.

**C. Likely faculty questions**

1. **Is abstention new?** No. The potential contribution is the combined-shift interaction and a validated calibration response; current preprints may already limit it.
2. **Do you need expensive training or APIs?** No. We plan pretrained inference and cached-score analysis, after checking dataset rights and actual runtime.
3. **Can lower error just mean refusing more images?** Yes. We therefore compare at matched coverage and show the complete error-versus-coverage curve at final evaluation. Pre-defence presents this method and its justification.

## Part C — Personal recommendation

Prioritize **Candidate 1** because the failure mechanism is easier to demonstrate and discuss, and the proposed comparison has a concrete computational constraint. First check recent text-aggregation methods, DocTamper permissions/checkpoints, and whether photographed edit masks can be aligned reliably. The thesis needs a differentiated experiment beyond familiar compression tests.

**Candidate 2 is your backup**, conditional on a fresh comparison with the 2025 rejection paper and June 2026 risk-control preprint.

The other submissions remain valid interests, but do not justify extra shortlist entries here. Topic 1 is already a benchmark feature; Topic 4 needs both valid manipulation masks and a careful definition of explanation correctness. Topic 6 adds audio/video synchronization and heavier processing. Topic 7 needs a narrower grounding question. Topic 2 is especially crowded: [HALP, EACL 2026](https://aclanthology.org/2026.eacl-long.287/) already detects hallucination without generating an answer token. Merely predicting hallucination early is therefore an insufficient contribution.


## Supervisor-background review: how to read the assessment

The following table separates **our interpretation** of fit, gap, contribution and feasibility. The publication facts and verification limits are documented in [the overall file, Section H](OVERALL_TEAM_COMPARISON_AND_RECOMMENDATION.md#h-supervisor-background-verified-evidence-and-limits). "Adjacent" means transferable experience, not a verified publication on this exact problem. No entry predicts approval or publication. The original numerical scores measure broad domain alignment and planning judgements; their alignment points are **not** a measurement of the supervisor's specialist expertise. Small score differences should not decide the thesis.

The table covers every original submission, including alternatives that were not retained as detailed candidates. Titles below follow the originals; the narrower titles in the detailed profiles are proposed research framings. All feasible versions assume free Colab or CPU, small models or frozen features, no paid API, and one main experiment. At Month 3, present the closest literature, remaining gap, controls, data permissions and a credible completion plan; a small access/runtime pilot is useful. No runtime or successful baseline is claimed here.

| Original topic | Supervisor alignment and closest work | Evidence-supported gap | Meaningful contribution / publication potential | Practical 4-6-month assessment |
|---|---|---|---|---|
| Beyond Accuracy: Evaluating AI-Generated Image Detectors Under Real-World Transformations | Adjacent CV: facial-recognition comparison and RiceLeafBD classification; no verified authenticity-detector paper. | Weak as a broad transformation benchmark; combine with a specific transfer failure rather than call robustness new. | A controlled failure analysis could help; another accuracy table offers little research contribution. | Manageable with frozen detectors and a limited generator/transform grid. |
| Can Hallucinations Be Predicted Before a Vision-Language Model Answers? | Adjacent medical-image classification; no verified VLM hallucination study. | Weak broad claim: HALP already predicts before answer generation. | Needs a distinct, testable failure mechanism or transfer result beyond reproducing HALP. | Challenging on T4 if multiple large VLMs are needed; restrict to one small open model and a small diagnostic set. |
| Does an AI Image Detector Know When It Should Say “I’m Not Sure”? | Adjacent classifier evaluation; no verified selective authenticity detection. | Conditional and crowded: existing rejection and risk-control studies restrict novelty. | Useful if a fixed confidence rule fails under combined unseen-generator and image-quality changes and a controlled remedy helps. | Moderate; calibration/test separation and frozen detector features keep compute bounded. Retained backup. |
| Can AI Explain Which Pixels Make a Photograph Suspicious? | Adjacent visual classification; no verified pixel-level authenticity explanation study. | Unresolved: heatmaps alone do not establish correct explanations. | Potential only with explanation ground truth or interventions distinguishing causal evidence from visual correlation. | Moderate to challenging; masks, faithful explanation tests and detector comparisons add scope. |
| Can AI Detect Exactly Where a Document Has Been Forged? | Adjacent CV/IP and local-image collection: RiceLeafBD/TeaLeafBD; no verified document-forensics publication. | Conditional: DocTamper, text-aggregation methods and DocForge-Bench already localize edits. | Matched-cost small-text selection and unseen-phone/template analysis could be a defensible study. | Moderate; permissions/checkpoints and accurate photographed masks are the gates. Retained first choice. |
| When Video and Audio Disagree: Detecting Multimodal Deepfakes | SarcasmSense is the closest audiovisual learning work; sarcasm cues are different from forgery evidence. | Unresolved without a close audiovisual-deepfake review; disagreement alone is an established signal. | A specific mismatch/generalization test may be useful; combining two pretrained scores is insufficient. | Challenging; synchronized clips, rights and audio/video processing make it less predictable. |
| Can an AI Answer Questions About an Image Without Inventing Details? | Adjacent medical CNN classification, not grounded VQA or hallucination control. | Weak broad formulation; needs a particular grounding failure, dataset and competing-method check. | Potential with a small, interpretable grounding intervention and held-out evaluation. | Challenging unless narrowed to a small frozen VLM and reliable question/evidence labels. |
| Why Do AI Image Detectors Disagree With Each Other? | Adjacent model comparisons; no verified detector-disagreement specialization. | Conditional: disagreement is not automatically reliable uncertainty. | Test whether disagreement adds value over calibrated single-model confidence under fixed shifts. | Moderate with a few frozen detectors; combined into the retained uncertainty topic, not a second thesis. |
