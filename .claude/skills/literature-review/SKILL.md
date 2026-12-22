---
name: literature-review
description: Conducts systematic academic literature reviews, preemption audits, counterevidence tracking, dataset license checks, and Q1/Q2 venue alignment under active_thesis/topics/<topic>/literature/ for Fahmid, Nusaiba, and Anika.
---

# Literature Review Skill

## 1. Active Scope Routing & Output Destination

Before running any literature search or auditing any paper, read [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md) and [`RESEARCH_STANDARDS.md`](../../../active_thesis/shared/RESEARCH_STANDARDS.md).
- **Save ALL new audited matrices** directly under the owner's topic folder:
  - **Primary — Fahmid (`active_thesis/topics/fahmid_medical_vqa_grounding/literature/`):** Medical VQA spatial grounding, confidence calibration, selective abstention, conformal risk control, and corruption robustness.
  - **Primary — Nusaiba (`active_thesis/topics/nusaiba_rare_event_video_retrieval/literature/`):** Query-guided hierarchical long-video retrieval, temporal moment localization, adaptive keyframe sampling, background rarity scoring, and absent-event rejection.
  - **Secondary — Anika (`active_thesis/topics/anika_image_manipulation_localization/literature/`):** Explainable image manipulation localization, compression/resizing stability, and authenticity controls.
- Legacy root/archive evidence matrices live strictly inside `archive/` and must never be modified or cited as newly audited proof. Never reopen rejected directions (`ESM-2`, Bangla handwriting, standalone RAG, or Nusaiba's retired image retrieval).

---

## 2. Mandatory Search Queries & 2021–2026 Competitor Watchlists

### A. Fahmid — Medical VQA Spatial Grounding & Selective Abstention
- **Structured Search Strings:**
  - `("Medical VQA" OR "Biomedical VLM") AND ("selective prediction" OR "abstention" OR "conformal") AND ("grounding" OR "counterfactual" OR "region")`
  - `("SLAKE" OR "VQA-RAD") AND ("calibration" OR "hallucination" OR "artifact" OR "noise" OR "contrast")`
- **Core Competitor & Provenance Watchlist:**
  - *Foundational & Selective VQA:* Whitehead et al. (`Reliable VQA`, ECCV 2022, `arXiv:2204.13631`); Guo et al. (`Temperature Scaling`, ICML 2017); Srinivasan et al. (`ReCoVERR`, Findings ACL 2024); Tayebati et al. (`CAP`, ACML 2025).
  - *Biomedical Encoders (Keep Strictly Separated):* **PubMedCLIP** (`Eslami, Meinel & de Melo`, Findings EACL 2023) vs. **BiomedCLIP** (`Zhang et al.`, NEJM AI 2025, `DOI: 10.1056/AIoa2400640`) — never swap or conflate these two citations.
  - *Direct 2025–2026 Grounding & Calibration Competitors:* `LobA` & `HEAL-MedVQA` (Nguyen et al., IJCAI 2025, `DOI: 10.24963/ijcai.2025/853`); `GEMeX` (Liu et al., ICCV 2025); `Yu et al.` (AAAI 2025, `DOI: 10.1609/aaai.v39i9.33047`); `Cheng et al.` (`npj Digital Medicine` 2025, `DOI: 10.1038/s41746-025-02108-w`); `Byun et al.` (`COLM 2026`, *HAC*); **Preprints to flag explicitly:** *Adapt or Calibrate?* (Khanmohammadi et al., `arXiv:2606.15910v3` Oct 2026), *Look Again Before You Abstain / BCEA* (`arXiv 2026`), and **High Collision Alert:** *CARE-MVLM* (`Qu et al.`, `medRxiv` Sept 2026, `DOI: 10.64898/2026.09.23.26363835` — verify full text before finalizing novelty claims!).
  - *Dataset License & Access Watchlist:* `SLAKE` (`arXiv:2102.09542`, Hugging Face CC BY 4.0 card vs. upstream source image rights); `VQA-RAD` (`DOI: 10.1038/sdata.2018.251`, OSF original terms vs. third-party mirrors); `MIMIC-CXR` credential/DUA gates if considering `GEMeX` or `HEAL-MedVQA`.

### B. Nusaiba — Query-Guided Hierarchical Rare-Event Video Retrieval
- **Structured Search Strings:**
  - `("long video" OR "untrimmed video" OR "surveillance") AND ("temporal grounding" OR "moment retrieval") AND ("coarse-to-fine" OR "keyframe sampling" OR "budget")`
  - `("UCA" OR "UCF-Crime") AND ("vision-language" OR "anomaly retrieval" OR "absent event" OR "negative query")`
- **Core Competitor & Provenance Watchlist:**
  - *Temporal Grounding & Moment Retrieval:* `Moment-DETR & QVHighlights` (Lei et al., NeurIPS 2021, `arXiv:2107.09609`); `CONE` (Hou et al., ACL 2023); `RGNet` (Hannan et al., ECCV 2024); `SnAG` (Mu et al., CVPR 2024, `arXiv:2404.02257`); `FlashVTG` (Cao et al., WACV 2025, `arXiv:2412.13441`).
  - *Adaptive Long-Video Sampling & VLM Anomaly Benchmarks:* `VadCLIP` (Wu et al., AAAI 2024); `UCA` (Yuan et al., CVPR 2024 — `1,854` videos, `110.7h`, `23,542` queries, Apache 2.0 annotations over `UCF-Crime` Sultani et al., CVPR 2018 CRCV non-commercial terms); `LAVAD` (CVPR 2024, `arXiv:2404.01014`); `AKS` (Tang et al., CVPR 2025, `arXiv:2502.21271`); `T* & LV-Haystack` (Ye et al., CVPR 2025); `Holmes-VAU / HIVAU-70k` (Zhang et al., CVPR 2025, MIT code); `Charades-STA` (Gao et al., ICCV 2017 — verify strictly as short `~30s` sanity benchmark!).
  - *Gap Preemption Focus:* Check `2025–2026` arXiv/CVPR/ICCV/MM preprints combining `UCA`/`UCF-Crime`, matched frame-budget hierarchical search, background rarity score normalization, and empty-query rejection before locking final baselines.

### C. Anika — Explainable Image Manipulation Localization
- **Structured Search Strings:**
  - `("image manipulation localization" OR "image forgery") AND ("JPEG" OR "resize" OR "robustness" OR "explainable") AND ("TruFor" OR "IMDL-BenCo" OR "MLLM")`
- **Core Competitor & Provenance Watchlist:**
  - `MVSS-Net` (Chen et al., ICCV 2021); `CAT-Net v2` (Kwon et al., IJCV 2022, `DOI: 10.1007/s11263-022-01617-5`); `TruFor` (Guillaro et al., CVPR 2023 — **critical leakage alert:** `TruFor` training documentation includes `CASIA v2`); `IMDL-BenCo` (Ma et al., NeurIPS 2024); `FakeShield` (Xu et al., ICLR 2025); `DiffIML` (Wang et al., ICMR 2026, `DOI: 10.1145/3805622.3810759`); `ManipShield` (`arXiv:2511.14259v4` Oct 2026 unreviewed preprint).
  - **Retraction/Withdrawal Alert:** Explicitly exclude withdrawn `NeXT-IMDL` (`arXiv:2512.23374`) as supporting evidence!
  - *Dataset Checks:* `Columbia Uncompressed` (Hsu & Chang, ICME 2006; colored camera-origin boundary rule) and `CASIA v2` (Dong et al., ChinaSIP 2013 + `namtpham/casia2groundtruth` exposure & mirror rights check).

---

## 3. Publication Venue Targeting (Qualitative Fit, No False Promises)
Assess venue alignment using actual reviewer expectations recorded in the topic dossiers—never promise acceptance or fabricate SJR quartiles for unverified journals:
- **Fahmid (Medical VQA Reliability):** Top medical-AI/health-informatics venues (*Computers in Biology and Medicine*, *Artificial Intelligence in Medicine*, *IEEE JBHI*, *Biomedical Signal Processing and Control*, *BMC Medical Imaging*, plus workshops at MICCAI/EMNLP/CVPR or *PeerJ Computer Science* if findings are nuanced/mixed) prioritize **mask-free `Track B` testing**, **multiple frozen + open-VLM backbones**, **explicit `2025–2026` calibration/grounding baselines (`COLM 2026`, `Adapt or Calibrate?`)**, **cross-modality (`CT`/`MRI`/`CXR`) breakdown**, and **patient/image-cluster 95% CIs**.
- **Nusaiba (Efficient Rare-Event Video Localization):** Multimedia/CV/retrieval venues (CVPR/ICCV/WACV/ACM MM workshops & main tracks, *Pattern Recognition Letters*, *IEEE Access* / *MTAP* / *CVIU*) prioritize **equal-frame-budget Pareto curves**, **decode I/O vs. scoring runtime separation**, **multi-hour `UCA` testing (never `Charades-STA` alone)**, **empty-query false-alarm AUROC**, and **video-disjoint bootstrap error bars**.
- **Anika (Forensic Map Correctness vs. Stability):** Forensics/CV venues (*IEEE TIFS* workshops, *Pattern Recognition Letters*, *Forensic Science International: Digital Investigation*, WACV/ICIP) require **unseen split integrity (no `CASIA v2` test leakage on `TruFor`)**, **blurred-map/empty controls**, and **clear authentic FP separation**.

---

## 4. Ordered Workflow
1. **Verify Active Tools First:** Check web search / file-reading / arXiv availability in the current session before claiming external verification.
2. **Formulate Query & Log Date:** Save search strings, databases (`arXiv`, publisher portals, DBLP, Semantic Scholar, official GitHub/Hugging Face cards), and check date inside `active_thesis/topics/<topic>/literature/`.
3. **Classify Venue Rigorously:** Label every entry accurately as *Peer-Reviewed Proceedings/Journal*, *Workshop*, *Preprint (Unreviewed)*, or *Withdrawn/Retracted (Excluded)*.
4. **Extract Claim-Level Provenance:** Record author/year/title/venue/DOI or stable URL plus the **exact section/table/page** verified—distinguishing full-text inspection from abstract-only inspection.
5. **Counterevidence & Preemption Audit:** Explicitly log where a paper weakens our claim, shows the gap is partial/incremental, or restricts dataset usage—then summarize concrete differentiation experiments rather than abandoning a topic blindly.

---

## 5. Standard Literature Entry Format (`active_thesis/topics/<topic>/literature/LITERATURE_EVIDENCE_MATRIX.md`)
```markdown
### [Author et al., Venue Year — Status]
- **Full Citation & Identifier:** [Author(s), Year, Title, Venue, Status, DOI or stable URL]
- **Inspection Depth:** [Full paper / Abstract + official repo / Metadata only]
- **Approved Topic Fit:** [Fahmid / Nusaiba / Anika — exact RQ link]
- **Method, Data & Key Findings:** [Checked numbers/protocols + split/license conditions]
- **Supporting Gap / Preemption Risk:** [What open question holds vs. what baseline we must beat or differentiate]
```
