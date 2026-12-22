# Pipeline design and compute budgeting

Hardware (see `thesis/standards/HARDWARE_PROFILE.md`): shared desktop with RTX 5060 Ti **16 GB VRAM** and **16 GB system RAM**. Free disk, CUDA/PyTorch compatibility and access schedule are **unverified**. Run `python tools/gate0_probe.py --out thesis/experiments/gate0/ --label lab-desktop` on it first.

## Reference pipeline (hypothesis)

```
video ──decode @ budgeted fps──► frames ──image/video encoder──► embeddings (cache to disk, float16)
query ──text encoder──► query embedding
Stage 1: window scores = sim(query, window embeddings) → rarity normalization → top-K candidate windows
Stage 2: decode candidates densely (remaining budget) → refine [t_start, t_end] (peak / boundary regression)
Gate:    accept if calibrated score ≥ τ (τ tuned on dev only) else "No Relevant Event Found"
```

## Decoding (usually the real bottleneck on CPU)

- Seek-and-decode keyframes instead of decoding everything. Measure ffmpeg/PyAV/decord/OpenCV seek cost on our actual files; it differs by codec and GOP length.
- Count decoded frames in code (a counter), not from the configured fps.
- Pre-extract once, cache features, then iterate on search/scoring in RAM. That is the fast loop.

## Storage / memory arithmetic (estimates, to confirm by measurement)

| Item | Formula | Example |
|---|---|---|
| Feature cache | hours × 3600 × fps × dim × bytes | 110.7 h × 1 fps × 512-d × fp16 ≈ **389 MiB** |
| Same at 4 fps | ×4 | ≈ 1.5 GiB |
| Raw UCF-Crime videos | from official source | tens of GB (team notes: ~27–30 GB, verify) |

16 GB RAM: stream per video and memory-map caches (`numpy.memmap`) rather than loading everything. The page file is not a substitute for RAM.

## Encoder choices (verify model cards and licences before use)

| Family | Examples | Notes |
|---|---|---|
| Image–text (frame-level) | CLIP ViT-B/16, SigLIP-Base | Cheap, strong on objects/scenes, weak on motion; good zero-shot baseline |
| Video–text | X-CLIP, InternVideo2, LanguageBind (check availability/size) | Capture motion; heavier; check VRAM at batch size |
| Captioner / VLM reranker | compact open VLMs (Gate-0 first) | Optional Stage-2 reranking; expensive per window |

Record checkpoint name, precision, input resolution, batch size and measured peak VRAM for every model.

## Rarity-aware normalization ideas (to test, not assumed to work)

- z-score window similarity against the same video's distribution (mean/std or median/MAD).
- Subtract similarity to generic "routine scene" prompts.
- Temporal contrast: window score minus the average of its neighbours.
Each needs an ablation at equal budget against raw cosine.

## Environment hygiene

- One `requirements.txt` / lockfile per experiment folder; record OS, driver, CUDA and PyTorch versions (the probe records most).
- Do not install system software on the shared desktop without the owner's permission.
- Long jobs: checkpoint and make them resumable; the desktop is shared.
