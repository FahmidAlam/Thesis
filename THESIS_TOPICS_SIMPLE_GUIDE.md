# Research Topics

These are ten research candidates for three students over four to five core months. They propose substantive contributions to test, not guaranteed new algorithms or publication-ready results. Existing methods are starting baselines. No experiments or dataset downloads have run. Evidence labels describe research support, not guaranteed originality.

| No. | Topic | Domain | Feasibility | Novelty evidence | Principal risk |
|---|---|---|---|---|---|
| 1 | Can extraction confidence survive grammar constraints? | LLM / NLP reliability | Moderate | Better supported | Ordinary calibration or existing extraction code may already solve the problem. |
| 2 | Resetting an adapted vision model without mistaking class imbalance for collapse | CV / test-time adaptation | Moderate | Conditional | Existing methods or a simple disagreement check may work equally well. |
| 3 | Choosing person masks that preserve the right person's pose | CV / instance segmentation and pose | Moderate | Conditional | Removing neighboring regions may also erase the correct person's limbs. |
| 4 | Recovering identities after burst frame loss under non-linear motion | CV / video tracking | Moderate | Conditional | Established recovery methods may already capture the full benefit. |
| 5 | Spending annotation effort where it changes the model-selection decision | NLP / statistical evaluation | High | Conditional | The apparent saving may come from biased sampling or an already established method. |
| 6 | Finding when inferred database rules hide real Text-to-SQL errors | NLP / LLM evaluation / databases | Moderate | Conditional | Standard rule relaxation or existing specification-debugging methods may already solve it. |
| 7 | Repairing uncertain table layouts without inventing cell structure | CV / Document AI | Moderate | Conditional | A legal alternative layout may still be wrong, or existing correction methods may dominate. |
| 8 | Knowing when to inspect more image patches before judging quality | IP / perceptual image quality | Moderate | Conditional | The method may save work while preserving a perceptually wrong decision. |
| 9 | Keeping several plausible depths when stereo images are ambiguous | CV / stereo vision and uncertainty | Moderate | Conditional | Generic set-compression methods may suffice, or too few independent scenes may prevent reliable calibration. |
| 10 | Asking the smallest useful question when instructions conflict | NLP / LLM instruction reasoning | Moderate | Conditional | A simple parser may solve the controlled cases while the method fails on realistic wording. |

### 1. Can extraction confidence survive grammar constraints?

**Problem:** A model may return valid structured data while inventing a fact. The output rules can also make an uncertain answer look confident.

**Approach:** Measure confidence before and after output restrictions, control for ordinary formatting effects, and test a small calibrated rule for accepting or withholding each field.

**Data:** We would author short text records with exact answers and missing fields. Small [open models](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) are available; neither models nor generated records have been tested.

**Possible contribution:** A supported explanation of misleading confidence and a rule that reduces unsupported accepted values on unfamiliar output formats.

**Feasibility:** Moderate. Small-model inference fits the intended Colab budget in principle; decoder instrumentation needs careful work.

**Novelty status:** Better supported. Existing work supports the mechanism, but generic confidence gates already exist; the exact improvement is unverified.

**Main risk:** Ordinary calibration or existing extraction code may already solve the problem.

### 2. Resetting an adapted vision model without mistaking class imbalance for collapse

**Problem:** An image classifier may predict mostly one category because it has broken down, or because that category really dominates the incoming images. Resetting it unnecessarily can erase useful learning.

**Approach:** Separate these situations experimentally, then test a reset rule that compares the adapting model with its original version.

**Data:** [CIFAR-10-C](https://zenodo.org/records/2535967) supplies corrupted images, about 2.9 GB under CC BY 4.0. Metadata was checked; images remain undownloaded.

**Possible contribution:** A reset decision that avoids confusing changing class frequencies with model failure while still detecting genuine breakdown.

**Feasibility:** Moderate. A small classifier and controlled image streams suit free Colab, but fair online comparisons require substantial care.

**Novelty status:** Conditional. Adaptive resets and imbalance-aware adaptation already exist; their exact combined coverage needs checking.

**Main risk:** Existing methods or a simple disagreement check may work equally well.

### 3. Choosing person masks that preserve the right person's pose

**Problem:** A person's mask can look accurate overall while including another person's arm. That mistake can cause pose software to assign the wrong limbs.

**Approach:** Compare real mask mistakes, control their overall accuracy, and test when a conservative cleanup or unchanged-mask choice better preserves the target person.

**Data:** [COCO](https://cocodataset.org/#termsofuse) provides images, masks and joints. Annotation and image rights differ; the official terms body and model rights need confirmation. No images were downloaded.

**Possible contribution:** Evidence explaining which mask errors damage identity, plus a validated selection rule for real crowded images.

**Feasibility:** Moderate. Existing pose models avoid large training, but a suitable mask-conditioned checkpoint is essential.

**Novelty status:** Conditional. Existing BBoxMaskPose refinement is a strong competitor; mask cleanup alone is not new.

**Main risk:** Removing neighboring regions may also erase the correct person's limbs.

### 4. Recovering identities after burst frame loss under non-linear motion

**Problem:** Missing several video frames together can leave a tracker unsure which person reappeared. Correct time handling may still leave genuine identity ambiguity.

**Approach:** Begin with timestamp-correct trackers, compare different frame-loss patterns, then test when waiting briefly for another observation helps identity recovery.

**Data:** [MOT17](https://motchallenge.net/data/MOT17/) provides saved detections and identity labels, with a 5.5 GB full archive and non-commercial/share-alike conditions. Downloads remain untested.

**Possible contribution:** A recovery decision that improves identity accuracy within a fixed delay, supported by an explanation of when ambiguity can be resolved.

**Feasibility:** Moderate. Saved detections enable CPU experiments, but modern recovery baselines must be reproduced.

**Novelty status:** Conditional. Acceleration-aware and uncertainty-aware tracking already exist; this needs more than wider search regions.

**Main risk:** Established recovery methods may already capture the full benefit.

### 5. Spending annotation effort where it changes the model-selection decision

**Problem:** Collecting the same number of labels for every sentence may waste annotation effort. Selectively collecting more labels can also bias which model appears best.

**Approach:** Spend labels where they help distinguish competing models, then test a stopping rule that accounts for selective collection.

**Data:** [ChaosNLI](https://github.com/easonnie/ChaosNLI) provides many human judgments and saved model predictions under CC BY-NC 4.0. Local alignment and downloads remain untested.

**Possible contribution:** A defensible procedure that reduces annotation cost at the same model-selection error, rather than merely showing noisy rankings.

**Feasibility:** High. Computation runs on CPU; statistical validity is the difficult part and savings are not guaranteed.

**Novelty status:** Conditional. Adaptive model evaluation already exists; repeated-label allocation and bias correction need direct comparison.

**Main risk:** The apparent saving may come from biased sampling or an already established method.

### 6. Finding when inferred database rules hide real Text-to-SQL errors

**Problem:** A SQL evaluator may infer database rules that accidentally hide a real query error. For example, seeing no missing values does not prove missing values are impossible.

**Approach:** Keep declared rules fixed, trace which uncertain inferred rules suppress error examples, and test a budgeted method for reporting sensitive verdicts.

**Data:** We would author small relational databases, questions and exact queries, then include small-model outputs. [SpotIt+](https://arxiv.org/html/2603.04334) supplies essential competing methods; its artifact remains untested.

**Possible contribution:** A more reliable evaluation procedure that recovers valid error examples without accepting unrealistic ones.

**Feasibility:** Moderate. SQLite and bounded search use CPU; model inference can use Colab. Solver costs must be measured.

**Novelty status:** Conditional. Existing work already validates inferred rules; simply changing their strictness is insufficient.

**Main risk:** Standard rule relaxation or existing specification-debugging methods may already solve it.

### 7. Repairing uncertain table layouts without inventing cell structure

**Problem:** A table parser can return a tidy, valid grid with values assigned to the wrong cells. Automatic repair can reinforce that error.

**Approach:** Compare plausible layouts and test when the image supports repair, acceptance or human review.

**Data:** [PubTabNet](https://github.com/ibm-aur-nlp/PubTabNet) provides table images and structure labels. The full archive is about 11.24 GB. Author and mirror license labels differ; resolve them and image rights before release. No download ran.

**Possible contribution:** A structured decision procedure that reduces incorrect repairs at the same automatic-processing rate.

**Feasibility:** Moderate. Frozen parsers and bounded layout search avoid major training, but data access and rights remain gates.

**Novelty status:** Conditional. Table uncertainty and layout constraints already exist; reliable repair decisions need stronger comparison.

**Main risk:** A legal alternative layout may still be wrong, or existing correction methods may dominate.

### 8. Knowing when to inspect more image patches before judging quality

**Problem:** Inspecting a few image patches may miss a local defect. Inspecting many patches on every image wastes computation.

**Approach:** Test a procedure that requests more patches only when a quality comparison remains uncertain, and check decisions against human ratings.

**Data:** [LIVE Challenge](https://www.colorado.edu/lab/live/live-wild-image-quality-challenge-database) has 1,162 authentic images and human scores. Free research access requires a form; it has not been submitted. Preserve the published reuse conditions.

**Possible contribution:** A validated trade-off between computation and human-preference errors, rather than simply more stable model scores.

**Feasibility:** Moderate. Existing image-quality models avoid large training; authentic data and rating uncertainty must be checked.

**Novelty status:** Conditional. Modern methods already adapt patch budgets; human-risk-aware stopping must improve on them.

**Main risk:** The method may save work while preserving a perceptually wrong decision.

### 9. Keeping several plausible depths when stereo images are ambiguous

**Problem:** A stereo image pair can support several separated depth possibilities. One wide range includes implausible depths; one narrow answer hides uncertainty.

**Approach:** Develop and compare compact sets of possible depths, limiting their complexity while testing whether the correct depth remains included.

**Data:** [ETH3D](https://www.eth3d.net/datasets#low-res-two-view-training-data) offers stereo images and depth labels under CC BY-NC-SA 4.0. Current download-page access failed; archive size and actual access remain unresolved.

**Possible contribution:** A useful balance between accurate uncertainty representation and the number of depth alternatives a system must handle.

**Feasibility:** Moderate. Classical stereo runs on CPU; obtaining real data is essential before commitment.

**Novelty status:** Conditional. Existing methods already form depth sets and intervals; preserving several possibilities alone is not new.

**Main risk:** Generic set-compression methods may suffice, or too few independent scenes may prevent reliable calibration.

### 10. Asking the smallest useful question when instructions conflict

**Problem:** A model can ignore conflicting requirements or ask unnecessary questions about a consistent request. Even a solver can analyze the wrong interpretation.

**Approach:** Compare several interpretations, locate conflicting requirements, and choose a question that helps resolve the uncertainty with few interaction turns.

**Data:** We would author instructions, exact constraints and scripted answers. [ConInstruct](https://arxiv.org/html/2511.14342) supplies competing experiments; external dataset rights have not been audited.

**Possible contribution:** A validated clarification decision that improves correct execution without excessive questions, rather than another chatbot.

**Feasibility:** Moderate. Small local language models and CPU solvers are plausible; independently checking language and intent takes effort.

**Novelty status:** Conditional. Conflict detection and minimal-conflict repair already exist; question selection must add value.

**Main risk:** A simple parser may solve the controlled cases while the method fails on realistic wording.

## Three provisional recommendations

1. **Extraction confidence (T03):** Choose it for a concrete mechanism and a path to a useful calibrated decision rule on small models. Do not choose it merely to add a confidence threshold: existing code already does that, and exact overlap remains to be checked.
2. **Adaptation resets (N11):** Choose it to study why a model appears to fail and develop a better state-management decision. Do not choose it if existing imbalance-aware methods already resolve the effect or online-learning baselines cannot be reproduced.
3. **Person masks and pose (T07):** Choose it for an intuitive geometric question with practical consequences for crowded-image understanding. Do not choose it without a working mask-conditioned model and evidence on real mask mistakes.

The CPU annotation topic remains an alternative, not the default winner because it is inexpensive. The tracking topic starts after timestamp correctness and must beat acceleration-aware recovery. The team should select one direction after comparing the nearest methods and reproducing the essential baseline. Read [the detailed dossier](THESIS_TOPIC_SHORTLIST.md), [literature evidence](LITERATURE_EVIDENCE_MATRIX.md) and [feasibility plan](FEASIBILITY_AND_METHODOLOGY.md) before committing.


---

<details>
<summary>Superseded snapshot before the scientific-contribution reset of 24 October 2026; preserved history</summary>

<!-- SCIENTIFIC_RESET_SNAPSHOT_START -->
# Research Topics

These are ten research candidates under investigation for a three-student team using a laptop or free Colab. None is guaranteed novel or publication-ready. All novelty labels are **Conditional**: an important competing-study or experiment check remains. The core plan takes about five months, with a sixth month as buffer. Data links and stated terms were investigated; downloads and experiments remain untested.

| No. | Topic | Domain | Feasibility | Novelty evidence | Main risk |
|---|---|---|---|---|---|
| 1 | Can a small panel of human labels change which language model looks best? | NLP / evaluation statistics | High | Conditional | A previous study may already answer the same ranking question. |
| 2 | Tracking through burst frame loss at the same average frame rate | CV / video systems | High | Conditional | Correcting standard timestamp handling may remove the entire effect. |
| 3 | When output contracts force unsupported values in small-language-model extraction | LLM / NLP | High | Conditional | An ordinary instruction to return an empty value may work just as well. |
| 4 | Do formula-recognition scores distinguish harmless notation changes from mathematical mistakes? | CV + NLP / mathematical image processing | Moderate | Conditional | The existing CDM metric may already handle the intended cases. |
| 5 | Does splitting deletion requests change what a vision model forgets? | CV / machine unlearning | High | Conditional | The result may simply repeat known optimization path dependence. |
| 6 | Patch-sampling uncertainty in blind image-quality rankings | Image Processing / perceptual evaluation | Moderate | Conditional | More stable scores might still disagree with people, or existing methods may already solve the issue. |
| 7 | When equally accurate person masks cause different pose-estimation errors | CV / crowded-scene perception | Moderate | Conditional | Existing BBoxMaskPose experiments may already cover the same effect. |
| 8 | Do translation metrics hide one error when another is present? | NLP / machine-translation evaluation | High | Conditional | Artificial error combinations may be unnatural or may only change error severity. |
| 9 | When copy-move forgery detectors mistake repetition for manipulation | Image Processing / image forensics | Moderate | Conditional | The finding may merely restate known assumptions rather than add useful forensic evidence. |
| 10 | Does a wake-word detector remain reliable when its listening schedule changes? | NLP / speech and embedded inference | Moderate | Conditional | Standard trigger merging or correct state handling may explain every apparent improvement. |

### 1. Can a small panel of human labels change which language model looks best?

**Problem:** Language models are often judged using answers collected from a small group of people. People can reasonably disagree, so a different group might make a different model appear best.

**Approach:** Keep several models' answers unchanged and repeatedly sample smaller groups from an existing set of human judgments. Compare how often the winning model changes, then test a rule for deciding when there are enough labels.

**Data:** [ChaosNLI](https://github.com/easonnie/ChaosNLI) provides label counts and released model predictions. It permits non-commercial use under CC BY-NC 4.0. The download has not been tested.

**Possible contribution:** We could identify when evaluation rankings are unreliable and provide a reusable uncertainty report. We would not claim to have discovered human disagreement.

**Feasibility:** High. Most work uses saved predictions and runs on a laptop, with no new annotation or large-model training.

**Novelty status:** Conditional. Existing work already studies annotation budgets; the proposed distinction is changing evaluation labels while keeping model predictions fixed.

**Main risk:** A previous study may already answer the same ranking question.

### 2. Tracking through burst frame loss at the same average frame rate

**Problem:** A camera system can have an acceptable average frame rate while occasionally losing several frames together. Those gaps may cause a tracker to confuse people or forget their identities.

**Approach:** Give trackers the same detections, remove equal numbers of frames in different patterns, and measure identity mistakes. Compare ordinary trackers with versions that correctly account for elapsed time. Start with a small baseline before committing to the full study.

**Data:** [MOT17's official archive](https://motchallenge.net/data/MOT17/) supplies detections and identity labels. It is non-commercial under CC BY-NC-SA 3.0, with some additional source conditions. Downloads are untested; evaluation will run locally because server submissions are closed.

**Possible contribution:** We could show when average frame rate hides tracking failures and produce a fair test protocol or a small recovery improvement.

**Feasibility:** High. The main experiment processes saved detection files on CPU; video-model training is unnecessary.

**Novelty status:** Conditional. Low-rate tracking already exists. The unresolved comparison is clustered versus regular loss after time-handling controls.

**Main risk:** Correcting standard timestamp handling may remove the entire effect.

### 3. When output contracts force unsupported values in small-language-model extraction

**Problem:** A model can return perfectly valid structured data while inventing a value that the source never supplied. A software system may then trust that invented value.

**Approach:** Create short records with known facts and intentionally missing fields. Change whether the output format requires a value, permits an empty value, or allows the field to be omitted, while keeping the source fixed.

**Data:** We would generate our own plain-text records and exact answers, with no personal information or external document access. Existing ExtractBench studies supply competing methods, not PDF inputs.

**Possible contribution:** We could isolate whether output requirements cause unsupported answers and test a source-evidence-first extraction procedure.

**Feasibility:** High. Small open language models can be tested one at a time on free Colab; a smaller model provides a CPU fallback.

**Novelty status:** Conditional. Extraction hallucinations and empty-value handling are already studied. The proposed contribution is a controlled comparison of their causes.

**Main risk:** An ordinary instruction to return an empty value may work just as well.

### 4. Do formula-recognition scores distinguish harmless notation changes from mathematical mistakes?

**Problem:** Two different LaTeX strings can display the same formula. Conversely, changing one small sign or symbol can make the mathematics wrong even when the image still looks similar.

**Approach:** Build pairs containing harmless notation changes and genuine mathematical errors. Compare text-based, structure-based and image-based scoring methods, using different ways of drawing the same expression. Start with a small baseline before committing to the full study.

**Data:** [MathWriting](https://github.com/google-research/google-research/tree/master/mathwriting) contains handwritten pen strokes and formula labels. Its data uses CC BY-NC-SA 4.0 with stated upstream text terms. A small excerpt exists; downloads are untested. We would use PNG images, never PDFs.

**Possible contribution:** We could identify which evaluation methods overlook important errors or unfairly reject correct transcriptions.

**Feasibility:** Moderate. The core evaluates existing metrics rather than training a recognizer. Image-based comparisons may need free Colab and compatible rendering tools.

**Novelty status:** Conditional. Image-based formula scoring already exists; its behavior on these controlled pairs needs checking.

**Main risk:** The existing CDM metric may already handle the intended cases.

### 5. Does splitting deletion requests change what a vision model forgets?

**Problem:** A model may be asked to remove the influence of particular training images. Removing them all at once may behave differently from processing several smaller deletion requests.

**Approach:** Train a small image classifier, hold the final deleted images fixed, and vary how requests are divided. Match the total computation and compare with several models retrained without those images.

**Data:** [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist) contains labeled clothing images and has an MIT license. No new image collection is needed; the local download and baseline remain untested.

**Possible contribution:** We could reveal when request batching changes deletion quality beyond ordinary training variation and provide a fair comparison protocol.

**Feasibility:** High. A small classifier is realistic on free Colab, with a slower CPU fallback. A stronger natural-image extension would need a separate budget check.

**Novelty status:** Conditional. Sample ordering and unlearning benchmarks already exist. The narrower question controls request division, optimizer state and total work together.

**Main risk:** The result may simply repeat known optimization path dependence.

### 6. Patch-sampling uncertainty in blind image-quality rankings

**Problem:** Image-quality models often inspect only selected patches. Different patch choices might make the same model choose a different 'better' image.

**Approach:** Keep the model fixed, vary patch selection under equal computation, and measure both decision stability and agreement with human ratings. Compare simple grids with existing intelligent selectors. Start with a small baseline before committing to the full study.

**Data:** [KADID-10k](https://database.mmsp-kn.de/kadid-10k-database.html) contains distorted images and human ratings, with a roughly 3.1 GB archive. Research use is explicitly allowed; unrestricted redistribution was not verified. No download has run.

**Possible contribution:** We could show which quality decisions remain trustworthy under limited computation and which depend too heavily on sampled patches.

**Feasibility:** Moderate. Existing models and cached patch scores avoid training a large network. Some comparisons need free Colab.

**Novelty status:** Conditional. DPSF and ReLIQS already select useful patches. Our proposed question concerns decision repeatability and human-rating uncertainty.

**Main risk:** More stable scores might still disagree with people, or existing methods may already solve the issue.

### 7. When equally accurate person masks cause different pose-estimation errors

**Problem:** Two person masks can overlap the correct outline equally well but make different mistakes. Accidentally including a nearby person's arm may confuse pose estimation more than losing some background pixels.

**Approach:** Change masks while keeping the image and target person fixed. Match overall mask accuracy and measure whether predicted limbs belong to the intended person. Start with a small baseline before committing to the full study.

**Data:** [COCO](https://cocodataset.org/) supplies person masks and joint locations. Annotation licensing and individual image rights differ; those conditions must be preserved. Public routes are identified, but no data has been downloaded.

**Possible contribution:** We could show when an overall mask score hides identity mistakes and test a small mask-cleaning rule.

**Feasibility:** Moderate. Use existing small pose models on free Colab. No medical labels, large training run or three-dimensional reconstruction is needed.

**Novelty status:** Conditional. Mask-conditioned pose models already exist. The proposed comparison holds overall mask overlap fixed while changing the kind of mistake.

**Main risk:** Existing BBoxMaskPose experiments may already cover the same effect.

### 8. Do translation metrics hide one error when another is present?

**Problem:** A translation can contain more than one mistake. A scoring model might notice one error but become insensitive when a second error is added.

**Approach:** Compare four versions of each sentence: correct, error A, error B, and both errors. Check that the edits do not cancel or overlap, then compare standard translation scores. Start with a small baseline before committing to the full study.

**Data:** [ACES](https://huggingface.co/datasets/nikitam/ACES) supplies contrastive translations and error information under CC BY-NC-SA 4.0. We would select clear examples and manually check a small set of combinations. Downloads remain untested.

**Possible contribution:** We could identify error combinations that evaluation scores hide and provide a controlled diagnostic dataset.

**Feasibility:** High. String-based scores run on CPU; stronger existing scoring models can use Colab. No translation model must be trained.

**Novelty status:** Conditional. ACES and DEMETR already examine many errors, including some multi-error examples. Controlled error interactions remain the proposed distinction.

**Main risk:** Artificial error combinations may be unnatural or may only change error severity.

### 9. When copy-move forgery detectors mistake repetition for manipulation

**Problem:** A genuine image can contain repeated windows, tiles or similar objects. A detector may confuse those natural repetitions with a copied-and-pasted region.

**Approach:** Compare established detectors on authentic and manipulated images, then test whether their false-alarm controls transfer to more repetitive content. Keep image size and the number of searched matches comparable. Start with a small baseline before committing to the full study.

**Data:** [CoMoFoD](https://www.vcl.fer.hr/comofod/) provides originals, edited images and masks. It is free for research but prohibits redistribution and requires preserving downloaded originals. The small-category download is identified but untested.

**Possible contribution:** We could identify where existing reliability claims stop transferring and provide a better calibration procedure if evidence supports it.

**Feasibility:** Moderate. Classical image features run on CPU; optional pretrained descriptors use Colab. No forensic network training is required.

**Novelty status:** Conditional. False-alarm control and repetition filtering already exist. Their transfer limits are the proposed research question.

**Main risk:** The finding may merely restate known assumptions rather than add useful forensic evidence.

### 10. Does a wake-word detector remain reliable when its listening schedule changes?

**Problem:** A wake-word model can perform well on short commands but trigger accidentally during ordinary speech. How often it listens and how it combines repeated detections can change that behavior.

**Approach:** Keep model weights fixed and vary listening windows, state resets and trigger-merging rules under matched computation. Measure accidental activation events, missed words and delay. Start with a small baseline before committing to the full study.

**Data:** [Speech Commands](https://huggingface.co/datasets/google/speech_commands) supplies labeled short clips; [LibriSpeech](https://www.openslr.org/12/) supplies longer speech and transcripts. Both permit CC BY 4.0 use. Audio downloads and target-word filtering remain untested.

**Possible contribution:** We could provide a reproducible test of listening schedules and show whether a simple policy improves reliability without slowing detection.

**Feasibility:** Moderate. Small speech models can train on Colab and run on CPU. The supervisor should confirm that speech technology fits the NLP priority.

**Novelty status:** Conditional. Streaming detection and false-alarm suppression are established. The narrower question isolates scheduling with the same model.

**Main risk:** Standard trigger merging or correct state handling may explain every apparent improvement.

## Top three provisional recommendations

1. **Human-label panel size (T01).** Choose it for a clear question about fair model comparisons and useful statistical work on a laptop. Do not choose it if earlier research already studies the same ranking experiment; varying training-label counts is a different comparison.
2. **Burst frame loss in tracking (T02).** Choose it for a concrete camera-system problem with public detections and measurable identity mistakes. Do not choose it if standard handling of elapsed time already resolves the effect.
3. **Output contracts and unsupported extraction (T03).** Choose it for experiments where we know exactly which facts the source contains. Do not choose it if existing extraction benchmarks or a simple empty-value instruction already answer the question.

Before selecting one, confirm its closest competing experiment, obtain its permitted small data slice, and reproduce a baseline. An unsuccessful novelty check is a reason to change topic, not to rename the same idea. See [the detailed shortlist](THESIS_TOPIC_SHORTLIST.md), [evidence](LITERATURE_EVIDENCE_MATRIX.md) and [feasibility plan](FEASIBILITY_AND_METHODOLOGY.md).

<!-- SCIENTIFIC_RESET_SNAPSHOT_END -->
</details>
