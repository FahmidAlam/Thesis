---
name: thesis-proposal-review
description: Audits thesis proposals, Month-3 pre-defence decks, advisor materials, thesis chapters, and journal/conference manuscripts specifically for Fahmid, Nusaiba, and Anika against publication rejection traps, leakage, overclaims, and defence committee Q&A.
---

# Thesis Proposal, Chapter & Manuscript Review Skill

## 1. Active Scope & Review Standards

Before auditing any document, read [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md), [`RESEARCH_STANDARDS.md`](../../../active_thesis/shared/RESEARCH_STANDARDS.md), and [`TIMELINE_AND_FEASIBILITY.md`](../../../active_thesis/shared/TIMELINE_AND_FEASIBILITY.md).
- **Target Documents:** `active_thesis/advisor_submission/*`, `active_thesis/topics/<topic>/advisor_material/*` (e.g., `FAHMID_THESIS_MASTER_HANDBOOK.md`, `FAHMID_MEDICAL_VQA_RESEARCH_PROPOSAL.md`, `NUSAIBA_RARE_EVENT_VIDEO_PROPOSAL.md`), chapter drafts, Q1/Q2 manuscripts, and defence slides. Ignore archived discovery/shortlist files inside `archive/`.
- **Stage Calibration Rule:** Distinguish **Month-3 Pre-Defence** (requires verified gap differentiation, clear objectives, leakage-free methodology, dataset/license audit, `Gate 0` hardware plan, and optional pilot) from **Month 4–6 Final Defence / Manuscript Submission** (requires executed ablations, cluster CIs, stress sweeps, and error galleries). Never fail a pre-defence proposal solely because full VLM/video training isn't finished yet—and never pass unverified claims or fabricated metrics at *any* stage.

---

## 2. Topic-Specific Rejection Traps & Committee Q&A Audit Checklists

### A. Primary Audit 1 — Fahmid (`fahmid_medical_vqa_grounding`)
Check every draft against these six common rejection triggers:
1. **Citation Attribution Bug:** Verify `PubMedCLIP` (*Eslami et al., Findings of EACL 2023*) and `BiomedCLIP` (*Zhang et al., NEJM AI 2025*, `DOI: 10.1056/AIoa2400640`) are never conflated.
2. **Oracle Mask Circularity:** Flag any claim of "automated spatial grounding" if only ground-truth `SLAKE` masks (`Track A`) are evaluated; verify mask-free train-only `Track B` localizer (`+ VQA-RAD` transfer) is present.
3. **Conformal Leakage / Score Ordering (`BCEA` Rule):** Verify confidence and region-consistency ($s = d_R - \bar{d}_U$) are combined **before** split conformal calibration on $\mathcal{D}_{\text{cal}}$, and that distribution-shift runs report empirical coverage/risk violations honestly.
4. **Equal-Area & Soft Perturbation Controls:** Check for Gaussian blur + feathered local tissue fill (alongside zero-mask reference) contrasted against equal-area unrelated organ, random spot, whole-image, and mask-geometry controls.
5. **Novelty Overlap Honesty:** Ensure `LobA` (`IJCAI 2025`), `GEMeX` (`ICCV 2025`), `Byun et al. / HAC` (`COLM 2026`), `Adapt or Calibrate?` (`arXiv:2606.15910v3`), and `CARE-MVLM` (`medRxiv Sept 2026` — explicitly inspected or flagged!) are addressed directly rather than ignored.
6. **Clinical & Noise Overclaims:** Reject phrases implying clinical safety certification, autonomous radiology triage, or real CT scanner noise validation from $[0, 1]$ display-intensity Gaussian noise/contrast sweeps.

### B. Primary Audit 2 — Nusaiba (`nusaiba_rare_event_video_retrieval`)
Check every draft against these five rejection triggers:
1. **False Discovery Overclaims:** Reject claims that coarse-to-fine temporal search or VLM surveillance grounding is "first ever" despite `CONE` (ACL 2023), `SnAG`/`RGNet`/`VadCLIP`/`UCA` (2024), and `FlashVTG`/`AKS`/`T*`/`Holmes-VAU` (2025). Anchor the contribution on **matched-frame-budget hierarchical + rarity-aware normalization + calibrated absent-event rejection**.
2. **The Decoding-Bottleneck Illusion:** Flag any efficiency claim that measures only neural forward time while decoding 100% of video frames on CPU before Stage-1 filtering. Require decoded frames/min AND raw decode latency vs. scoring latency separately.
3. **Short-Clip Substitution Trap:** Flag any attempt to validate "long, untrimmed hour-scale rare-event retrieval" using only `~30s` `Charades-STA` clips. Require `UCA` (`110.7h` over `UCF-Crime`) or verified hour-scale surveillance benchmarks for primary claims.
4. **Missing Absent-Event (No-Match) Metrics:** Proposal Section 7.3 promises `"No Relevant Event Found"` refusal—verify empty-query negative trials, `AUROC`, and `FPR@90% Recall` are explicitly included alongside `R@K@tIoU`.
5. **Clip/Query Leakage:** Verify splits partition strictly by source video / camera scene (never splitting overlapping clips or multiple queries of the same video).

### C. Secondary Audit — Anika (`anika_image_manipulation_localization`)
Check every draft against these four rejection triggers:
1. **`CASIA v2` Training Exposure Conflict:** Flag evaluating `TruFor` on `CASIA v2` as an "unseen test benchmark" without disclosing that `TruFor`'s public training setup uses `CASIA v2`.
2. **Mask Meaning & Interpolation Errors:** Check Columbia colored camera-origin conversion rules (authentic edge markings $\neq$ tampering masks) and require `INTER_NEAREST` mask resizing + dev-frozen polarity/thresholds.
3. **Stability = Faithfulness Fallacy:** Require blurred-map and empty-mask controls so clean-vs.-transformed map agreement cannot be falsely equated with causal explanation faithfulness.
4. **Platform & Storage Claims:** Reject calling synthetic JPEG/resize tests proof of WhatsApp/X robustness, and flag unbudgeted `float32` spatial map storage dumps (`~12.5 GiB` hazard).

---

## 3. Hardware, Scope & Prose Reality Audit
- Verify desktop workstation references (**Ryzen 7 7700 / RTX 5060 Ti 16 GB VRAM / 16 GB system RAM**) consistently disclose unverified free disk, CUDA/PyTorch compatibility, and access schedule—never falsely claiming T4-only limits OR assuming effortless `7B` full fine-tuning before `Gate 0` (`low_cpu_mem_usage` within 16 GB RAM).
- Check that 4-month vs. 6-month plans match [`TIMELINE_AND_FEASIBILITY.md`](../../../active_thesis/shared/TIMELINE_AND_FEASIBILITY.md).
- Verify prose clarity: advise pairing formal formulas ($R_{c+r}(v)$, `E-AURC`, `tIoU`, `IoU`) with plain-English intuition (matching the readability standard of `Fahmid`'s handbook Part A + Part B).

---

## 4. Ordered Review Workflow
1. **Scope & Owner Verification:** Confirm exact title, owner, RQ, and directory alignment against [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md).
2. **Consistency Audit:** Map every Stated Objective ($O_i$) and Research Question to an exact Baseline, Control, Metric, and Dataset column. Flag orphans (promised features without evaluation metrics).
3. **Preemption & Citation Check:** Cross-check citations against verified entries under `active_thesis/topics/<topic>/literature/` and label all preprints accurately.
4. **Statistical & Independence Audit:** Confirm cluster units (`patient/image`, `video/scene`, `source photograph`), non-inflated sample counts, and honest handling of null/negative results.
5. **Simulated Defence Committee Cross-Examination:** Generate the 4 toughest examiner questions tailored to that specific draft, paired with concise, evidence-grounded rebuttal answers.

---

## 5. Expected Review Report Structure
```markdown
### Active Thesis Document Audit: [Owner — Document Name & Stage]
- **Readiness Verdict:** [Ready for Submission / Minor Targeted Fixes / Major Methodology or Novelty Fix Required]
- **RQ → Objective → Metric Alignment:** [Pass or exact orphan/mismatch list]
- **Flagged Overclaims, Traps & Citation Errors:** [Exact location/quote -> concrete fix]
- **Leakage, Controls & Gate-0 Check:** [Cluster unit, controls, unverified VRAM/disk/license flags]
- **Top 4 Defence Committee Questions & Suggested Rebuttals:** [Topic-specific hard questions + grounded answers]
- **Prioritized Action Checklist:** [Minimal highest-impact edits to raise publication/defence strength]
```
