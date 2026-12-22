---
name: nlp-llm-research
description: Guides multimodal text-vision grounding, question-only shortcut auditing, conformal selective abstention, VLM LoRA sizing, and natural-language video query debiasing strictly in service of Fahmid's Medical VQA, Nusaiba's video retrieval, and secondarily Anika's forensic explanation checks.
---

# Multimodal VLM, Calibration & Query-Text Research Skill

## 1. Non-Negotiable Scope & Activation Guardrail

Before using any procedure below, read [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md) and [`AGENTS.md`](../../../AGENTS.md).
- **Hard Guardrail:** **Never** create a standalone NLP, Bangla, sentiment, or document-RAG thesis topic. All legacy RAG (`NaturalQuestions` / `TransformerLens`), standalone text-QA (`AmbiQA` / `SQuAD 2.0`), and Bangla code-mixed (`BanglaBERT` / `SentiraBangla`) examples are retired to `archive/`.
- **Permitted Activation Only:** Activate NLP/VLM calibration, language-prior auditing, query encoding, and explanation verification **exclusively** for justified components of our three active computer-vision/multimodal theses:
  1. **Primary — Fahmid (Topic B):** Closed-answer normalization, question-only language-prior shortcut ceilings, confidence calibration vs. region-consistency refusal rules, **Split Conformal Risk Control**, and Gate-0-sized compact open VLM / LoRA overconfidence testing on Medical VQA.
  2. **Primary — Nusaiba (Topic A):** Free-form natural-language anomaly query encoding (`CLIP` / `SigLIP`), query-to-background cosine normalization, phrasing/synonym sensitivity on `UCA`, and calibrated absent-event (`No Relevant Event Found`) rejection gates.
  3. **Secondary — Anika (Topic C):** Bounded evaluation guardrails if textual forensic explanations (e.g., `FakeShield` / `ManipShield` outputs) are compared—ensuring fluent text verdicts never pass as spatial grounding without pixel mask accuracy.

---

## 2. Best Use Case, Publication & Practical Impact by Topic

### A. Primary Use Case 1 — Medical VQA Selective Abstention & Calibration (Fahmid)
- **Best Use Case & Societal Impact:** Intercepting "silent confident hallucinations" where a medical VLM issues 90%+ confidence answers driven by question word priors or blurry scans rather than anatomical evidence—routing uncertain cases safely for human review (never autonomous clinical diagnosis).
- **Ordered Protocol:**
  1. **Deterministic Closed-Answer Normalization (Zero Paid LLM Judges):** Build a version-controlled answer canonicalization table (lowercasing, whitespace/punctuation, singular/plural & synonymous organ/boolean aliases) for closed-ended visually answerable questions (`SLAKE` CT primary; `SLAKE` MRI/CXR & `VQA-RAD` evaluated separately). Score strictly deterministically—never use paid GPT APIs as graders.
  2. **Question-Only Shortcut Baseline (Mandatory):** Fit TF-IDF + linear/MLP and frozen text-encoder classifiers (`PubMedBERT` / `BiomedCLIP` text branch) on `(question -> answer)` *without* the image. Quantify exact language-prior accuracy so downstream multimodal improvements are measured above the linguistic shortcut ceiling.
  3. **Frozen Backbone Distinction (Zero Citation Bugs):** Maintain strict separation in code and citations:
     - `PubMedCLIP`: Eslami, Meinel, & de Melo (*Findings of EACL 2023*).
     - `BiomedCLIP`: Zhang et al. (*NEJM AI 2025*, `DOI: 10.1056/AIoa2400640`, `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`).
     - `CLIP ViT-B/16`: general baseline (`openai/clip-vit-base-patch16`).
  4. **Confidence-Only Calibration & Selective Baselines:** Evaluate raw maximum softmax probability, negative predictive entropy ($-\sum p \log p$), top-2 margin ($p_{(1)} - p_{(2)}$), temperature scaling (`Guo et al., ICML 2017` — noting explicitly that monotonic scalar scaling preserves test-ranking order and therefore cannot change rank-based risk-coverage curves by itself!), and `HAC`-style hallucination cues (`Byun et al., COLM 2026`). Match fitting capacity and calibration labels identically against the combined region-consistency selector.
  5. **Conformal Risk Control — Fold Signals *Before* Calibration (`BCEA` Fix):** Recent conformal evidence work (*Look Again Before You Abstain*, 2026) demonstrates that checking visual evidence *after* setting a conformal threshold breaks finite-sample exchangeability guarantees. Therefore:
     - Combine confidence $c$ and equal-area region consistency $s = d_R - \bar{d}_U$ into unified selector $f(c, s)$ **on the calibration split first**.
     - Compute split-conformal thresholds $\hat{\lambda}$ for target risks $\alpha \in \{0.05, 0.10, 0.15, 0.20\}$ on clean calibration groups, **freeze** all weights and thresholds, and separately measure empirical risk/coverage shift violations under Gaussian noise and contrast drops where exchangeability breaks.
  6. **Compact Open VLM & LoRA Overconfidence Ablation (Conditional on `Gate 0`):** Only after RTX 5060 Ti (`16 GB` VRAM), `16 GB` system RAM loading, PyTorch/CUDA, and license checks pass (`HARDWARE_PROFILE.md`), evaluate one compact VLM (`Qwen2.5-VL-3B/7B`, `PaliGemma-3B`, `SmolVLM-2B`, or `LLaVA-Med` zero-shot + LoRA) testing whether supervised LoRA improves accuracy *while degrading confidence calibration/visual reliance*, and optionally test lightweight counterfactual consistency regularization. On the **4-month fast track**, keep focus on frozen `BiomedCLIP`/`PubMedCLIP` + `Track B` + Conformal Risk Control.

### B. Primary Use Case 2 — Video Query Alignment & Absent-Event Text Gating (Nusaiba)
- **Best Use Case & Societal Impact:** Allowing traffic, safety, workplace, or wildlife reviewers to retrieve fleeting moments via ordinary sentences instead of fixed class tags—while reliably abstaining (`No Relevant Event Found`) on absent-event queries so routine background footage does not trigger constant false alerts.
- **Ordered Protocol:**
  1. **Query-Text Representation & Truncation Audit:** Inspect `UCA` sentence lengths against `CLIP` (`77` tokens) and `SigLIP` (`64` tokens) context caps; flag any truncated rare-event clauses before similarity scoring.
  2. **Background Prompt / Routine-Baseline Normalization:** Pretrained `CLIP`/`SigLIP` assigns persistently high cosine similarity to scene-level background phrases (`"cars moving on a road"`, `"people walking in store"`). Normalize candidate-segment text similarity against within-video routine segment distributions (video-level mean/median subtraction or z-score normalization) or generic scene-activity reference prompts so rare momentary deviations rise in rank without fine-tuning a massive LLM.
  3. **Calibrated Absent-Event (No-Match) Text Rejection:** Construct balanced absent-event test trials by pairing real untrimmed videos with plausible but non-occurring anomaly descriptions from held-out classes/videos plus normal-only recordings. Combine peak segment score with peak-to-median background margin on **development data only** and freeze acceptance gates before evaluating empty-query `AUROC` and `FPR@90% True-Event Recall`.
  4. **Paraphrase & Action-Verb Sensitivity Test:** Generate controlled paraphrased queries (changing verb phrasing or camera-viewpoint wording without altering meaning) within held-out test videos to quantify semantic wording sensitivity and expose bag-of-nouns reliance (where encoder matches `"car"` or `"person"` while ignoring `"falling"` or `"wrong-way"`).

### C. Secondary Use Case 3 — Forensic Text Explanation Restraint (Anika)
- Keep Anika's core focus firmly on **spatial pixel correctness vs. transformation stability** (`TruFor`, `CAT-Net v2`).
- If comparing against MLLM-based forensic explainers (`FakeShield` ICLR 2025, `ManipShield` preprint), apply a strict separation check: evaluate generated text separately from binary pixel masks (`IoU`/`Dice`/`Pixel AUROC`). Never cite persuasive natural-language explanations as proof that the highlighted pixels are accurate or causally faithful.

---

## 3. Feasibility & Compute Safeguards
- **Zero Essential Paid APIs:** Never depend on proprietary OpenAI/Anthropic/Gemini judge calls inside automated evaluation loops; use deterministic closed-answer normalization (Fahmid) and embedding cosine/threshold scoring (Nusaiba).
- **Pretrained Memory Discipline:** Record checkpoint identifier, tokenizer limits, precision (`FP16`/`BF16`/`INT4` — noting that `INT4` quantization can distort calibration probabilities), sequence length, and measured peak VRAM during `Gate 0` before running full sweeps.
- **Readable Communication Standard:** Always translate technical metrics (`matched coverage`, `selective risk`, `E-AURC`, `conformal calibration`, `rarity normalization`, `tIoU`) into plain English alongside equations so proposals and defence slides stay crystal clear to non-specialist examiners.

---

## 4. Expected Output Structure (`active_thesis/topics/<topic>/methodology/`)
```markdown
### Multimodal Text / Calibration Protocol: [Owner — Approved Topic]
- **Justified Approved-Topic Link:** [Exact role in Fahmid / Nusaiba / Anika without scope drift]
- **Text Inputs & Normalization:** [Closed-answer table or query truncation/paraphrase audit]
- **Shortcut / Baseline Controls:** [Question-only ceiling or raw cosine + uniform sampling]
- **Calibration & Refusal Rule:** [Pre-conformal score folding $f(c,s)$ or dev-frozen empty-query gate]
- **Matched Comparison & Metrics:** [Matched coverage $v \in [0.50,1.00]$, AURC, $\Phi_c$, ECE/Brier, empty AUROC]
- **Hardware & API Boundary:** [Measured memory/precision, zero paid APIs, 4-month fallback]
```
