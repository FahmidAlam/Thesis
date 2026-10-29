---
name: experimental-design-reproducibility
description: Converts research hypotheses into rigorous, reproducible experimental protocols with seed controls, ablation plans, statistical tests, and artifact preservation.
---

# Experimental Design & Reproducibility Skill

## 1. When to Activate
Activate this skill when:
- Converting an approved thesis topic or research question into a concrete, executable experimental protocol.
- Setting up multi-seed statistical significance testing and ablation suites.
- Standardizing software environments, dependency pinning, and artifact archiving.
- Auditing research methodology against reproducibility standards before defence presentations.
- Updating or auditing `FEASIBILITY_AND_METHODOLOGY.md`.

## 2. Required Inputs
Before formulating an experimental protocol, gather:
- **Research Question & Hypothesis ($H_1$ vs. $H_0$):** Falsifiable statement of expected effect.
- **Data & Model Specifications:** Official dataset names, access paths, model weights, and baseline implementations.
- **Hardware Profile:** Student GPU memory limits (Colab T4 15 GB VRAM, laptop CPU).
- **Evaluation Criteria:** Specific quantitative performance metrics.

## 3. Ordered Workflow

### Step 1: Formal Hypothesis Specification
- Define the primary null hypothesis ($H_0$) and alternative hypothesis ($H_1$):
  - *Example:* $H_0$: Spatial-frequency contrastive decoding yields no statistically significant difference in POPE F1 score compared to greedy decoding on `Qwen2-VL-2B` ($p \ge 0.01$).
  - *Example:* $H_1$: Spatial-frequency contrastive decoding improves POPE F1 score by $\ge 10\%$ over greedy decoding ($p < 0.01$).

### Step 2: Deterministic Data Partitioning & Leakage Prevention
- Establish strict data partitioning:
  - Fix deterministic random seeds (`42`, `1337`, `2026`, `31415`, `99999`).
  - Enforce disjoint group splitting (zero scene, patient, document, or sequence overlap between splits).
  - Save split index files (`train_ids.json`, `val_ids.json`, `test_ids.json`) to guarantee identical splits across all baseline runs.

### Step 3: Multi-Seed Execution and Statistical Significance Testing
- Execute all training or stochastic inference sweeps across all 5 seeds.
- Report all metrics as mean and standard deviation: $\mu \pm \sigma$.
- Conduct formal statistical testing:
  - Use the two-tailed **Wilcoxon signed-rank test** for paired non-parametric data (recommended for NLP/CV benchmark scores).
  - Set formal threshold at $p < 0.01$ for claims of statistical significance; reject claims where $p \ge 0.05$.

### Step 4: Systematic Ablation Study Design
- Formulate a factorial ablation matrix isolating every proposed component:
  - Full Proposed System
  - Without Component A (e.g., without high-frequency residual filtering)
  - Without Component B (e.g., without entropy gating)
  - Replacing Component A with Naive Alternative (e.g., replacing frequency filtering with isotropic Gaussian noise)
  - Baseline model alone

### Step 5: Environment Pinning and Artifact Preservation
- Pin exact software versions in `requirements.txt` (Python 3.10+, PyTorch, Transformers, CUDA versions).
- Protocol for artifact persistence:
  - Log all command invocations, configurations (YAML), git commit hashes, and random seeds.
  - Export cached representations (embeddings, activations) as compressed `.npz` / `.pt` files.
  - Save all raw predictions (`preds_seed42.json`) alongside ground-truth labels for transparent verification.

## 4. Expected Output Structure
When documenting an experimental protocol, produce:
```markdown
### Reproducible Experimental Protocol: [Experiment Identifier]
- **Formal Hypotheses:** [$H_0$ vs. $H_1$ with explicit statistical boundary]
- **Data Provenance & Splits:** [Dataset source, license, total samples, split ratios, split seed]
- **Hardware Envelope:** [Target device, peak VRAM allocated, batch size, epoch/step runtime]
- **Execution Matrix:** [5 seeds: 42, 1337, 2026, 31415, 99999; total 5 runs]
- **Ablation Suite:** [Table listing 4–6 component ablations with isolated parameters]
- **Statistical Significance Plan:** [Paired Wilcoxon signed-rank test, alpha = 0.01]
- **Artifact Preservation Plan:** [Paths to cached embeddings, config YAMLs, and prediction JSONs]
- **Pre-Defence Checkpoint (Month 3):** [Exact verifiable output required for supervisor sign-off]
```

## 5. Source Verification and Evidence Requirements
- Never claim an experiment or baseline was reproduced unless the script actually ran and produced logs.
- Never report simulated or synthetic numbers as real experimental data.
- Ensure all public baseline codes are referenced to their official open repositories.
- Keep raw execution logs (`stdout`, TensorBoard/WandB event files) preserved in the project directory.

## 6. Common Failure Modes
- **Single-Seed Opportunism:** Reporting results from a single lucky seed without checking variance.
- **Uncontrolled Hyperparameter Tuning:** Heavily tuning hyperparameters on the proposed method while testing baselines with default settings.
- **Silent Environment Drift:** Failing to pin library versions, causing code to break when packages update.
- **Missing Raw Predictions:** Discarding raw outputs, making it impossible for reviewers to audit false-positive vs. false-negative cases.

## 7. Reporting Uncertainty and Missing Information
- If an experiment fails to reach statistical significance ($p \ge 0.05$), state clearly: `Empirical Result: Difference not statistically significant at alpha = 0.01; H0 cannot be rejected`.
- If GPU VRAM limits force reduced batch size or gradient accumulation, explicitly document: `Compute Adaptation: Batch size reduced from 32 to 8 with 4-step gradient accumulation`.

