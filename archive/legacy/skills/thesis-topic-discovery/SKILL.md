---
name: thesis-topic-discovery
description: Frozen legacy discovery reference (allow_implicit_invocation false). Activate only upon explicit user and advisor instruction to explore brand-new topics; never invoke for routine research on Fahmid's, Nusaiba's, or Anika's active approved theses.
---

# Thesis Topic Discovery Skill *(Dormant Reference Only)*

## 1. Strict Activation Lock

This skill is **frozen and excluded from automatic invocation** (`agents/openai.yaml`: `allow_implicit_invocation: false`).
- Our team's active research focus is **100% locked** on the three advisor-approved topics defined in [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md) and [`AGENTS.md`](../../../AGENTS.md):
  1. **Fahmid (Topic B — Primary):** *Spatial Grounding and Selective Abstention for Medical Visual Question Answering*
  2. **Nusaiba (Topic A — Primary):** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*
  3. **Anika (Topic C — Secondary):** *Can AI Explain Which Pixels Make a Photograph Suspicious?*
- **Do NOT trigger this skill** when asked to review literature, design experiments, write code, refine methodology, prepare pre-defence slides, or write papers for any of these three topics—route directly to `computer-vision-image-processing`, `nlp-llm-research`, `experimental-design-reproducibility`, `literature-review`, `thesis-proposal-review`, and `gravitas`.
- All historical discovery reports, topic rankings, ESM-2 rejections, Bangla handwriting ideas, and legacy shortlists have been archived under `archive/` (`original_research/` and `legacy_pre_active_focus/`). Never re-introduce archived candidates into the active workspace root.

---

## 2. Explicit-Override Reference Protocol *(Activate Only If User + Advisor Explicitly Reopen Discovery)*

If and only if the user explicitly requests brand-new topic exploration and confirms advisor readiness to consider a replacement/extension:
1. **Resolve Current Constraints First:** Read [`AGENTS.md`](../../../AGENTS.md), [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md), [`HARDWARE_PROFILE.md`](../../../active_thesis/shared/HARDWARE_PROFILE.md), and [`TIMELINE_AND_FEASIBILITY.md`](../../../active_thesis/shared/TIMELINE_AND_FEASIBILITY.md) before touching any legacy ideas. Never automatically overwrite or merge existing owner briefs.
2. **Avoid Both Failure Traps:** Reject thin LLM/CV wrappers or bug fixes disguised as contributions, while also rejecting tiny trivial heuristics driven by over-defensiveness about prior work.
3. **Mandatory Verification Gates Before Recommending Any New Topic:**
   - Primary source metadata & 24–36 month preemption check (distinguishing peer-reviewed venues vs. arXiv/medRxiv preprints, excluding withdrawn papers).
   - Verified dataset licensing, access (e.g., credential/DUA barriers), label alignment, and leakage-free split unit.
   - Explicit `Gate 0` hardware & storage feasibility on available hardware (`Ryzen 7 7700 / RTX 5060 Ti 16 GB VRAM / 16 GB RAM`, unverified disk/CUDA/access, zero mandatory paid APIs).
   - Falsifiable $H_0/H_1$ pilot feasible before Month-3 pre-defence without promising publication acceptance or invented scores.
4. **Deliverable Hygiene:** Present exploratory outputs directly in chat or in an explicitly designated sandbox/exploration path requested by the user—never re-clutter the repository root or corrupt active `active_thesis/topics/*` workspaces.
