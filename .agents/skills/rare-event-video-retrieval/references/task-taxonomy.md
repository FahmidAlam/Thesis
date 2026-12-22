# Task taxonomy: where our thesis sits

Use these names consistently in the review paper and thesis. The definitions are standard usage. **Representative works** are pointers to verify before citing; they are not an exhaustive or verified list.

| Task | Input → output | Typical granularity | Representative works (verify) |
|---|---|---|---|
| **Text-to-video retrieval (TVR)** | query → ranked list of whole videos/clips from a corpus | clip-level, short videos | CLIP4Clip; MSR-VTT benchmark |
| **Video moment retrieval / temporal sentence grounding (VMR/TSG)** | (one video, query) → `[t_start, t_end]` | moment-level within one video | TALL/Charades-STA; Moment-DETR/QVHighlights |
| **Video corpus moment retrieval (VCMR)** | query → (video, moment) from a corpus | moment-level across videos | TVR (TV show retrieval) dataset |
| **Long-video temporal grounding** | VMR on videos lasting tens of minutes to hours | needle-in-haystack | MAD; CONE; SnAG; RGNet |
| **Highlight detection** | video (+ query) → per-clip saliency | clip saliency | QVHighlights |
| **Video anomaly detection (VAD)** | video → per-frame anomaly score (usually weakly supervised) | frame-level, class-agnostic | UCF-Crime (Sultani et al.); XD-Violence |
| **Open-vocabulary / language-guided VAD** | video + text descriptions of anomaly types → scores | frame/segment | VadCLIP; LAVAD; Holmes-VAU |
| **Video anomaly retrieval** | free-text anomaly description → matching videos/moments | video or moment | UCA; anomaly retrieval benchmarks |
| **Keyframe / frame selection for long-video understanding** | (long video, question) → subset of frames for a VLM | frame subset | AKS; T* / LV-Haystack |
| **Long-video QA / video RAG / agents** | (long video, question) → answer, often via retrieval of segments | answer | VideoRAG; video agents (e.g. V-Agent) |

## Our position

The thesis is **long-video temporal grounding of rare events with free-text queries under a compute budget, with absent-event rejection**. It borrows from:
- *VMR/TSG*: the output format and R@K/tIoU metrics.
- *VAD*: rare-event data (UCF-Crime/UCA) and the background-vs-anomaly framing.
- *Keyframe selection*: efficiency through query-guided sampling.
- *Selective prediction*: abstaining when nothing matches.

## Suggested review-paper taxonomy axes

1. Task formulation (above table).
2. Supervision: fully supervised / weakly supervised / zero-shot (frozen VLMs) / LLM-agent-based.
3. Architecture: two-stage propose-and-rank · proposal-free regression · DETR-style query decoders · coarse-to-fine/hierarchical · retrieval-augmented VLM.
4. Efficiency strategy: uniform sampling · learned/adaptive keyframe selection · feature caching · token compression.
5. Domain: generic (activities, movies, egocentric) vs. surveillance/traffic.
6. Reliability: calibration, absent-event handling, robustness (lighting, occlusion), bias and privacy.
