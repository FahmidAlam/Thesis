# Can AI Explain Which Pixels Make a Photograph Suspicious?

**Student:** Anika  
**Research direction:** Explainable Image Manipulation Localization  
**Proposal date and literature cutoff:** 31 October 2026  
**Status:** Proposed study; no experiments, checkpoint execution or dataset download have been completed for this proposal.

The approved question is preserved: **How accurately do AI explanation/localization maps identify the true manipulated region, and how robust are these explanations after realistic image transformations?** “Localization” means identifying where an edit occurred. A “heatmap” assigns a score to each location; its appearance alone does not explain why a detector made its decision.

## 1. Motivation

An image-level verdict can be correct while its highlighted region is wrong. Consequently, a useful forensic evaluation should assess both the decision and the marked pixels. MVSS-Net explicitly studies pixel-level and image-level detection, and TruFor supplies separate localization, reliability and image-level outputs. Neither a correct verdict nor a smooth visualization establishes a faithful explanation of the detector's reasoning. [MVSS-Net](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Image_Manipulation_Detection_by_Multi-View_Multi-Scale_Supervision_ICCV_2021_paper.html), [TruFor paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf).

This project will investigate when spatial outputs remain accurate after JPEG compression and resizing, rather than assume that “robust explanations” are an unexplored topic. Such transformations are already evaluated in TruFor and the IMDL-BenCo benchmark. The undergraduate opportunity is a carefully controlled, reproducible analysis of **correctness versus stability**, with image-level errors and evaluation conventions made explicit. This is manageable without training a large model, but its scientific value depends on finding an informative failure pattern beyond an expected reduction in scores. [IMDL-BenCo](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f280a398c243b5fdaa09f57ece880fc9-Abstract-Datasets_and_Benchmarks_Track.html).

## 2. Specific objectives

| Objective | Action and purpose | Completion evidence |
|---|---|---|
| O1: Establish a trustworthy spatial evaluation set | Audit image rights, mask meaning, source overlap and checkpoint training exposure; create a documented eligible subset | Release/version manifest, exclusions, source-group split and manually checked image-mask pairs |
| O2: Measure localization correctness independently of detection | Evaluate one primary spatial model and, if executable, one complementary baseline on identical images | IoU, Dice, pixel precision/recall and AUROC tables, with image-level detection reported separately |
| O3: Separate spatial stability from useful localization | Compare clean and transformed maps against both the transformed ground truth and each other | Paired correctness/stability plots, smoothing control and failure categories across JPEG/resize conditions |
| O4: Document when a highlighted area is misleading | Examine confident detection with poor localization, stable-but-wrong maps and authentic-image false alarms | Auditable visual examples and a concise reporting procedure with uncertainty and limitations |

## 3. Sample and expected outcome

### A. Research sample / input data

One evaluation sample is an image with an authentic/manipulated label and, for manipulated images, a checked region annotation. Its transformed versions are repeated observations of the same source, not new independent samples. Candidate public resources differ substantially:

| Resource | Verified information | Suitability and remaining condition |
|---|---|---|
| Columbia **Uncompressed** Splicing dataset | Official documentation lists 183 authentic and 180 spliced TIFF/BMP images, with manually created colored edge/region annotations; total data approximately 800 MB | Manageable candidate external evaluation set. Its colored camera-origin regions require an explicit mask conversion; authentic annotations include a deliberately selected suspicious boundary and must **not** be treated as real tampering. [Official release](https://www.ee.columbia.edu/ln/dvmm/downloads/authsplcuncmp/) |
| CASIA v2 with revised masks | The cited annotation-maintainer repository reports 5,123 manipulated images and supplies revised ground truth; it documents naming/classification corrections and duplicate authentic images | Useful background and compatibility checks, but not automatically an unseen test set: TruFor's training instructions include CASIA v2. The original dataset server is reported unavailable, and underlying image/mask redistribution rights remain unresolved. [Mask-maintainer repository](https://github.com/namtpham/casia2groundtruth), [TruFor training data](https://raw.githubusercontent.com/grip-unina/TruFor/main/TruFor_train_test/README.md) |
| Self-created controlled edits | Proposed, not collected: approximately 60 source scenes, one spliced derivative per scene, plus the originals | Preferred rights-controlled supplement. Save editing layers, donor/target IDs and exact pasted-region masks; the final count depends on capture and quality checks |

The self-created collection would target 20 source groups for development and 40 for final testing, with scenes and donor-target connections separated. These are planning counts, not a representative general-purpose benchmark or a power calculation. Use donors only within their assigned split. Public and self-created datasets will be reported separately, not merged into a single unexplained score.

### B. Experimental output / outcome

For each image, the pipeline will save a floating-point suspicious-region map, a thresholded binary mask, and an image-level score where the model provides one. The research outcome will be evidence about localization failures, transformation sensitivity and whether stable maps remain correct. Improvement over existing methods is not promised.

## 4. Procedure and workflow

1. **Verify the focused gap.** Compare the protocol below against TruFor, IMDL-BenCo and recent detection/localization/explanation studies. Record the incremental question rather than claim novelty from using another dataset.
2. **Resolve data rights and exposure.** Obtain permitted releases through their published access routes; inspect checkpoint training lists and image overlap. Do not bypass request forms or republish restricted images.
3. **Validate annotations.** Check dimensions, mask polarity (which values mark edited pixels), boundary ambiguity, source relationships and authentic labels. Columbia camera-origin colors are not interchangeable with a binary edited-object mask. Use an audited conversion, or evaluate the explicitly defined boundary/source-partition task separately. Never choose the mask polarity that scores best on the test image.
4. **Select executable models.** Begin with TruFor's released inference path. Add CAT-Net v2 only after confirming weights, dependencies, output polarity and permitted use. Validate a small set of image/map pairs before a full run.
5. **Fix the test conditions.** Proposed grid: clean; JPEG qualities 90, 70 and 50; downscale factors 0.75 and 0.5; and the two downscale factors followed by JPEG quality 70. This gives eight conditions, not eight independent datasets. Record JPEG implementation, chroma subsampling, resize filter and operation order.
6. **Generate paired predictions.** Apply each transformation to the whole edited image after manipulation. JPEG alone leaves the mask geometry unchanged; resizing applies the same coordinates to the mask using nearest-neighbor interpolation. Document any ignored uncertain boundary band before scoring.
7. **Compare correctness and stability.** Evaluate maps against the aligned ground truth and compare transformed predictions with aligned clean predictions. Add a deliberately blurred clean-map control to show that visual smoothness or agreement can increase without better localization.
8. **Analyze paired differences.** Report changes with source-group uncertainty intervals, stratified by edit size, texture and model. Include authentic-image false alarms and all failed runs.
9. **Inspect errors.** Show representative successes and failures using one fixed color scale. Review low-score as well as visually attractive examples.
10. **Preserve the study.** Save model/version hashes, split IDs, raw maps, transformation settings and evaluation code; write the thesis around the actual findings.

```mermaid
flowchart TD
    A[Verify closest work and data rights] --> B[Check masks and source groups]
    B --> C[Select executable pretrained models]
    C --> D[Create clean and transformed image pairs]
    D --> E[Save spatial maps and image scores]
    E --> F[Measure localization correctness]
    E --> G[Measure map stability and smoothing control]
    F --> H[Paired analysis and visual errors]
    G --> H
    H --> I[Reproducible thesis and limitations]
```

## 5. Expected output

- An executable evaluation pipeline and model adapters; pretrained weights remain third-party assets under their own terms.
- A permitted image/mask manifest, checked mask-conversion procedure and, if completed, original controlled edits with documented rights.
- Separate localization, image-detection and transformation-stability tables, paired curves and annotated error examples.
- Reproducible configurations, raw predictions and a thesis; a paper manuscript may be prepared if the findings warrant it. New model training, a new checkpoint and publication are not required or guaranteed.

## 6. Impact on society

The findings could help researchers and image-verification practitioners recognize when a suspicious-region display is unreliable. Reporting false alarms and uncertainty is especially relevant because a highlighted region may wrongly direct attention to an innocent image. The study cannot establish authenticity, intent, provenance or legal proof. Its controlled transformations and limited edit types do not cover all online media.

## 7. Applications

**Directly supported:** evaluating spatial forensic tools, comparing model outputs under a declared image-processing pipeline, and teaching the distinction between detection and localization.

**Possible future applications:** assisting newsroom or forensic-review workflows, after broader validation, user studies and appropriate rights checks. Automated authenticity certification, attribution of an editor and conclusions about a person's honesty are outside this design.

## A. Proposed research question and hypothesis

The approved question remains unchanged. The primary hypothesis is that clean-to-transformed map agreement is an incomplete indicator of correct localization: some maps will remain stable while missing the edited region. A second hypothesis is that transformations change localization quality differently from image-level detection performance.

Support would be a reproducible set of stable-but-inaccurate cases and paired discrepancies that persist across meaningful source groups. A consistent association between stability and accuracy, no material detection/localization discrepancy, or effects confined to a few erroneous masks would limit these hypotheses. Define any “material difference” before viewing test results, using the development pilot and advisor judgment; do not invent an expected effect size.

## B. Existing research and identified gap

| Closest work | Established contribution | Consequence for this proposal |
|---|---|---|
| Chen et al., MVSS-Net, ICCV 2021 | Joint pixel/image evaluation and attention to authentic-image false alarms | These distinctions are established, not our novelty |
| Guillaro et al., TruFor, CVPR 2023 | Spatial localization with reliability information; compression/resizing experiments | A simple robustness sweep would substantially repeat existing work |
| Ma et al., IMDL-BenCo, NeurIPS 2024 | Standardized models, metrics, protocols and robustness evaluation | Follow comparable conventions and explain deviations |
| Xu et al., FakeShield, ICLR 2025 | Outputs a detection decision, a tampered-region mask and a textual judgment basis | Explainable forgery detection/localization is already a published task; our spatial-map study does not evaluate the truth of textual explanations. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4d4e0ab9d8ff180bf5b95c258842d16e-Abstract-Conference.html) |
| Wang et al., DiffIML, ICMR 2026 | A score-based localization method evaluated across manipulation benchmarks | A recent method to consider during final model selection; no checkpoint fit is assumed. [Publication](https://doi.org/10.1145/3805622.3810759) |
| Xu et al., ManipShield, arXiv v4, October 2026 | Explicitly combines detection, localization and explanation | Broad explanation claims overlap recent work; its latest full-text preprint was inspected, but peer-reviewed status is not established here. [Preprint](https://arxiv.org/abs/2511.14259v4) |

**Potential incremental gap:** whether transformation-stable spatial outputs remain spatially correct under fixed decision thresholds, authentic controls and a smoothing control, with training exposure and annotation conversion documented. This is a bounded evaluation question, not an established untouched gap. The advisor should approve whether that analysis is sufficient, or requires a justified mitigation within the same direction. A closest-work protocol already answering this exact comparison would remove the novelty claim. NeXT-IMDL was encountered but excluded as supporting evidence because its arXiv record is withdrawn. [Withdrawal record](https://arxiv.org/abs/2512.23374).

## C. Dataset justification

Columbia's uncompressed source images allow controlled addition of compression, but its camera-origin annotations demand care and its four-camera, mostly indoor setting limits generality. Its official terms permit free non-commercial research with acknowledgment; the request/download route must still be followed. Do not confuse it with Columbia's older 128×128 block-classification collection. [Official terms](https://www.ee.columbia.edu/ln/dvmm/downloads/authsplcuncmp/dlform.html).

CASIA masks are a later annotation resource, not proof that every original image has a clean, unambiguous edited-area mask. License uncertainty and known training exposure prevent treating a convenient mirror as an unrestricted, independent test benchmark. Self-created edits provide clearer region provenance but may be easy or biased; preserve diverse textures, edit sizes and same-camera as well as cross-source cases. Count eligible examples only after auditing. No downloaded release was inspected byte-for-byte for this proposal.

## D. Baselines and comparison methods

| Method | Why included | Verified availability and unresolved gate |
|---|---|---|
| TruFor, released phase-3 inference weights | Primary localizer with separate reliability and image outputs | Official instructions link weights and describe `.npz` outputs and CPU inference; software is restricted to informational/nonprofit purposes. Download integrity, Windows compatibility and peak VRAM are untested. [Code](https://github.com/grip-unina/TruFor) |
| CAT-Net v2 | Complementary model emphasizing compression artifacts | Official repository links weights and inference heatmaps. Its August 2026 notice lists Apache-2.0 code and CC BY 4.0 weights, subject to original assets/dependencies. The legacy CUDA/PyTorch environment needs porting checks. [Repository](https://github.com/mjkwon2021/CAT-Net) |
| Blurred-map and empty-mask controls | Test whether smoothness/agreement or class imbalance creates misleading impressions | Deterministic analysis controls, not competitive trained systems |

MVSS-Net remains a documented alternative, not a mandatory third model: its public instructions use an old Ubuntu/CUDA/Apex stack and require compatibility/terms review. Compare raw numerical maps, not color-rendered screenshots. Each adapter must preserve image coordinates, declared foreground polarity and model-specific preprocessing.

## E. Evaluation plan

Let TP, FP and FN count correctly marked manipulated pixels, incorrectly marked pixels and missed manipulated pixels. Use:

- **IoU = TP/(TP+FP+FN):** overlap relative to the combined predicted/true region.
- **Dice/F1 = 2TP/(2TP+FP+FN):** balances missing and excess marked area.
- **Precision = TP/(TP+FP)** and **recall = TP/(TP+FN):** distinguish false accusations of pixels from missed edits.
- **Pixel AUROC:** whether suspicious pixels rank above authentic pixels without fixing a threshold. It is undefined on all-authentic masks and can conceal weak boundary localization; report it on eligible manipulated images, with macro-averaging across images.
- **Normalized localization error:** FP+FN divided by image area. It is secondary because a small edited region can make an empty prediction look good.

IoU/Dice of an empty predicted mask against a nonempty edited mask are zero; undefined precision is flagged rather than silently dropped. Authentic images use separate false-positive pixel area and image-level false-alarm rate. Set binary thresholds on development data and freeze them across transformation levels; report a fixed 0.5 threshold as a secondary convention where the score semantics support it. Do not optimize a threshold or invert a prediction using test ground truth. Published best-polarity/boundary-exclusion conventions differ, so results under our protocol are not automatically comparable to published tables. [TruFor evaluation conventions](https://raw.githubusercontent.com/grip-unina/TruFor/main/TruFor_train_test/README.md).

Map stability is overlap between aligned binary clean/transformed predictions, accompanied by each prediction's true-mask score; empty/empty agreement is flagged explicitly. Smoothed-map controls and ground-truth accuracy prevent equating stability with faithfulness. No causal explanation claim follows from these measurements. Optional deletion tests would need equal-area/random controls and an artifact analysis, beyond the minimum study.

Use paired bootstrap intervals (repeatedly resample independent scene/donor groups to estimate uncertainty), keeping all transforms together. Pixel count is not sample size. Report sample counts and interval widths; use a prespecified primary comparison and multiplicity control for additional claims. Frozen deterministic inference does not require repeated identical runs. Keep source scenes and all descendants in one partition and disclose unresolved pretraining contamination.

## F. Hardware and feasibility

The [shared hardware profile](../shared/HARDWARE_PROFILE.md) records a Ryzen 7 7700, RTX 5060 Ti (16 GB VRAM, user-confirmed) and 16 GB system RAM; CUDA compatibility, storage, and regular access remain unverified. No performance estimate below is a measured benchmark.

| Stage | Proposed requirement / budget basis |
|---|---|
| Storage | Columbia documentation reports approximately 800 MB unpacked; allocate **10–20 GB** planning space for sources, limited checkpoints and compressed maps, then measure actual needs |
| Preprocessing | CPU decoding, mask validation and transformations; stream images rather than load the dataset into RAM |
| Loading/inference | One model at a time, batch size 1 initially; record actual checkpoint bytes, resident memory and peak GPU allocation at native/model-supported resolution |
| Training | No full-network training in the minimum; optional adaptation only after resources, data and scientific purpose are established |
| Evaluation | Proposed 200 eligible images × 8 conditions × 2 models = 3,200 inference cases; one model halves this. Actual eligible count and wall time follow the pilot |
| Saved maps | A float32 1024×1024 map occupies 4 MiB before compression; 3,200 such maps need about 12.5 GiB, so save compact outputs or adjust the planning budget rather than assume maps are free |

**Minimum:** one executable pretrained localizer, rights-cleared data and the complete correctness/stability controls. **Stronger desktop study:** two models, more source groups and native-resolution evaluation. **Optional extension:** a recent model or justified cross-dataset analysis. **Fallback:** documented CPU inference, fewer sources/conditions, or available free Colab; disclose any resolution reduction. If weights or valid masks cannot be obtained, record that blocker rather than substitute guessed predictions or ground truth. Legacy package pins must not be assumed compatible with this GPU.

## G. Limitations and risk management

The main scientific risk is limited novelty: robustness and localization already have substantial benchmarks. Emphasize a tested distinction and informative error analysis, not another score table. Manage mask ambiguity through prespecified conversion and manual checks; use self-created edits if public rights or annotations remain unsuitable. Manage source and checkpoint exposure with explicit provenance. Do not call synthetic JPEG/resize experiments proof of social-platform robustness. Small self-created data and convenience benchmarks support scoped conclusions only.

## H. Timeline

| Month | Planned work |
|---|---|
| 1 | Review nearest methods; resolve dataset/mask rights and source exposure |
| 2 | Finalize correctness/stability definitions, controls and collection plan; optional inference pilot |
| 3, around pre-defence | Present literature, potential gap, objectives, mask audit, methodology and resource plan; pilot results only if actually obtained |
| 4 | Complete collection/preparation and primary model evaluation; start writing results |
| 5 | Add second model if viable; paired robustness and failure analysis |
| 6 | Recheck conclusions, package permitted artifacts and complete thesis/defence |

For a four-month deadline, run the minimum one-model study and integrate the core transformation/error analysis into Month 4; omit optional models and adaptation. Pre-defence does not require final experiments.

## I. Intended contribution

The intended contribution is a reproducible assessment of when manipulation-localization maps remain both stable and correct after specified transformations, with separate detection results, authentic-image controls and auditable annotations. A useful finding may be a systematic failure mode or a well-supported boundary on existing methods; a new architecture and a positive improvement are not promised. The advisor must confirm that this bounded contribution is sufficient relative to the closest benchmarks.

## References and source status

1. Xinru Chen, Chengbo Dong, Jiaqi Ji, Juan Cao and Xirong Li. 2021. *Image Manipulation Detection by Multi-View Multi-Scale Supervision*. ICCV. [Publication](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Image_Manipulation_Detection_by_Multi-View_Multi-Scale_Supervision_ICCV_2021_paper.html). Joint spatial/image baseline.
2. Fabrizio Guillaro, Davide Cozzolino, Avneesh Sud, Nicholas Dufour and Luisa Verdoliva. 2023. *TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization*. CVPR. [Paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf). Primary model and direct robustness overlap; paper and official inference documentation inspected.
3. Xiaochen Ma et al. 2024. *IMDL-BenCo: A Comprehensive Benchmark and Codebase for Image Manipulation Detection & Localization*. NeurIPS, Datasets and Benchmarks. [Publication](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f280a398c243b5fdaa09f57ece880fc9-Abstract-Datasets_and_Benchmarks_Track.html). Standardization and robustness counterevidence.
4. Myung-Joon Kwon, Seung-Hun Nam, In-Jae Yu, Heung-Kyu Lee and Changick Kim. 2022. *Learning JPEG Compression Artifacts for Image Manipulation Detection and Localization*. IJCV 130, 1875–1895. [DOI](https://doi.org/10.1007/s11263-022-01617-5). CAT-Net v2 comparator; implementation/terms inspected, checkpoint not executed.
5. Yunfei Wang, Bo Du, Zhe Yang, Xin Liu, Zhiyu Lin, Tianxin Xu and Ji-Zhe Zhou. 2026. *Towards Generalized Image Manipulation Localization via Score-based Model*. ICMR. [DOI](https://doi.org/10.1145/3805622.3810759). Recent generalization competitor; publication text inspected.
6. Zitong Xu, Huiyu Duan, Xiaoyu Wang, Zhaolin Cai, Kaiwei Zhang, Xiongkuo Min and Guangtao Zhai. 2025, revised 2026. *ManipShield: A Unified Framework for Image Manipulation Detection, Localization and Explanation*. arXiv:2511.14259v4, preprint. [Full text](https://arxiv.org/html/2511.14259v4). Closest explanation overlap; not presented as verified peer-reviewed work.
7. Jing Dong, Wei Wang and Tieniu Tan. 2013. *CASIA Image Tampering Detection Evaluation Database*. IEEE ChinaSIP. [DOI](https://doi.org/10.1109/ChinaSIP.2013.6625374). Dataset provenance; later masks and corrections are separately maintained.
8. Yu-Feng Hsu and Shih-Fu Chang. 2006. *Detecting Image Splicing Using Geometry Invariants and Camera Characteristics Consistency*. ICME. [Author-hosted paper](https://www.ee.columbia.edu/dvmm/publications/06/hsu06ICMEcrf.pdf). Columbia dataset and camera-origin annotation context.
9. Zhipei Xu, Xuanyu Zhang, Runyi Li, Zecheng Tang, Qing Huang and Jian Zhang. 2025. *FakeShield: Explainable Image Forgery Detection and Localization via Multi-modal Large Language Models*. ICLR. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4d4e0ab9d8ff180bf5b95c258842d16e-Abstract-Conference.html). Direct explanation-task overlap; publication and paper text inspected, not a required large-model replication.

Public-source checks were performed on 31 October 2026. Data archives, weights and performance were not independently reproduced. Unresolved rights, mask interpretation and the incremental contribution require advisor review before experimental commitment.
