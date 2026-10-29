---
name: nlp-llm-research
description: Guides research in NLP, LLMs, RAG knowledge conflicts, mechanistic interpretability, model calibration, and low-resource/Bangla language technology with rigorous baselines.
---

# NLP & LLM Research Skill

## 1. When to Activate
Activate this skill when:
- Designing or auditing research studies in Natural Language Processing (NLP), Large Language Models (LLMs), Small Language Models (SLMs), and Vision-Language Models (VLMs).
- Investigating RAG parametric vs. contextual knowledge conflicts, mechanistic interpretability, and layer-wise activation patching.
- Formulating calibrated abstention, selective question answering, or conformal prediction frameworks.
- Evaluating low-resource Indic or Bangla-English code-mixed language technologies.
- Auditing against "toy project" LLM wrappers (rejecting simple prompt templates or canned fine-tuning).

## 2. Required Inputs
Before formulating an NLP/LLM experiment, gather:
- **Task Archetype & Hypothesis:** Precise research question (e.g., mechanistic localization of knowledge conflict, calibrated abstention under ambiguity, subword token fertility in code-mixed text).
- **Target Open Models:** Open-weights models (e.g., `Llama-3.2-1B/3B`, `Qwen-2.5-3B/7B`, `Gemma-2-2B/9B`, `BanglaBERT`).
- **Benchmark Datasets:** Public datasets (e.g., `NaturalQuestions`, `AmbiQA`, `SQuAD 2.0`, `SentiraBangla`).
- **Computational Envelope:** Student VRAM budget (Colab T4 $\le 15$ GB VRAM; pure forward-pass inference or LoRA parameter-efficient tuning).

## 3. Ordered Workflow

### Step 1: The "Toy Wrapper" Elimination Test
- Reject generic prompt engineering or standard LangChain RAG pipelines as standalone thesis contributions.
- Enforce scientific research depth:
  - Does the study isolate an internal mechanism (e.g., residual stream activations via `TransformerLens`)?
  - Does it provide mathematical calibration guarantees (e.g., Conformal Risk Control)?
  - Does it address a fundamental linguistic failure mode (e.g., tokenization explosion and semantic drift in transliteration)?

### Step 2: Model Sizing and Quantization Controls
- Select model architectures matching student hardware:
  - 1B to 3B models (`Llama-3.2-3B`, `Qwen-2.5-3B`) run comfortably in FP16 or INT4 on free Colab T4.
  - 7B models require 4-bit quantization (bitsandbytes / AWQ) for forward activation caching.
- Document precision strictly: FP16, BF16, or INT4 (note that quantization can rotate semantic directions).

### Step 3: Experimental Protocol Formulation
- **For RAG Knowledge Conflicts (Candidate 3):**
  - Formulate counterfactual entity substitution benchmarks (swapping ground-truth entities with plausible foils).
  - Use causal mediation analysis: patch activations from conflicting runs into clean runs to locate the exact transformer layer where context overrides parametric memory.
  - Implement entropy-gated decoding to steer attention toward retrieved context.
- **For Calibrated Abstention (Candidate 5):**
  - Evaluate both ambiguous (`AmbiQA`) and unanswerable (`SQuAD 2.0`) queries.
  - Generate multiple samples ($K=5$) at temperature $T=0.7$; compute Semantic Entropy via bidirectional NLI clustering.
  - Apply split-conformal calibration on $\mathcal{D}_{\text{cal}}$ to set a threshold guaranteeing selective error $\le \alpha$.
- **For Low-Resource & Code-Mixed NLP (Candidate 7):**
  - Quantify subword token fertility (tokens per word) across multiple tokenizers.
  - Extract hidden states across all layers; compute Centered Kernel Alignment (CKA) between parallel native and Romanized sentences.

### Step 4: Metric and Baseline Standardization
- Enforce rigorous evaluation metrics:
  - Do not report only raw accuracy. Report: Context Reliance Ratio (CRR), Parametric Leakage Rate, Expected Calibration Error (ECE), Risk-Coverage AUC, and Macro-F1.
  - Compare against established baselines: Softmax thresholding, Verbalized confidence, Self-consistency voting, vanilla RAG.

### Step 5: Month-3 Pre-Defence Deliverable Verification
- Define the exact week-12 pre-defence milestone: e.g., layer-wise causal mediation plots on 1,000 queries, or risk-coverage trade-off curves on AmbiQA.

## 4. Expected Output Structure
When presenting an NLP/LLM experimental design, produce:
```markdown
### NLP/LLM Research Protocol: [Study Title]
- **Core Scientific Question:** [e.g., Mechanistic Localization of Knowledge Conflict in SLM RAG]
- **Target Architectures:** [Llama-3.2-3B-Instruct (FP16), Qwen-2.5-3B-Instruct (FP16)]
- **Datasets & Splits:** [NaturalQuestions + Counterfactual Entity-Conflict benchmark; 1,000 QA pairs]
- **Mechanistic / Algorithmic Intervention:** [Causal activation patching via TransformerLens; entropy-gated cross-attention decoding]
- **Baselines:** [Standard greedy decoding, context-prepended prompting, self-consistency]
- **Evaluation Metrics:** [Context Reliance Ratio (CRR), Parametric Memory Leakage Rate (PMLR), Factual Accuracy]
- **Compute Feasibility:** [Colab T4: ~7.5 GB VRAM peak; ~35 mins forward runtime for 1,000 pairs]
- **Pre-Defence Deliverable (Month 3):** [Layer-wise causal mediation heatmap showing conflict resolution layers]
```

## 5. Source Verification and Evidence Requirements
- Never invent model benchmark numbers or cite hallucinated NLP papers.
- Ground open-weights models in verified Hugging Face Model Hub identifiers.
- Ensure all linguistic datasets used have permissible academic licenses.
- Distinguish verbalized model claims from verified internal activation states.

## 6. Common Failure Modes
- **The Black-Box Trap:** Treating an LLM as an uninspectable prompt API rather than analyzing representation geometry or logits.
- **Overconfidence Confounding:** Relying on verbalized self-evaluation (*"On a scale of 1-10, how confident are you?"*), which models drastically overestimate.
- **Tokenization Overhead Blindness:** Forgetting that low-resource Romanized scripts cause $3\times$ token inflation, confounding latency measurements.
- **Overfitting to Prompt Templates:** Drawing broad conclusions based on a single prompt template without prompt perturbation controls.

## 7. Reporting Uncertainty and Missing Information
- If an open model’s tokenizer training details are not disclosed, state: `Tokenizer Vocabulary Provenance: Partially Undocumented by Authors`.
- If semantic clustering produces borderline entailment classifications, document the NLI model threshold and sensitivity.

