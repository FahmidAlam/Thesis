# Deep Research & Protocol: Collecting Original Data for Rare-Event Retrieval and Temporal Localization in Long, Untrimmed Videos

**Owner:** Nusaiba (Topic A) | **Date:** 28 November 2026  
**Topic:** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*  
**Status:** Pre-collection feasibility analysis and protocol design. No campus filming, CCTV export, or IRB filing has been executed yet.

---

## 1. Core Epistemic Reality: Why Original Rare-Event Video Collection Differs From Static Image Domains

In medical imaging (Fahmid's Topic B), hospitals already archive real abnormalities inside PACS databases ready for retrospective export. In **rare-event video retrieval**, collecting original data faces a structural paradox:

1. **The Natural Frequency Paradox:** Recording 10–30 hours of genuine unscripted campus or street CCTV typically captures **almost zero** serious anomalies (accidents, falls, thefts, fights). You get authentic background footage, but not enough positive rare events to evaluate `R@K@tIoU` reliably.
2. **The Artificial Staging Paradox:** Conversely, if volunteers stage 30 events back-to-back inside a 15-minute video, the events are **no longer rare** and the recording is no longer a realistic long, untrimmed stream.
3. **Safety, Legal, and Privacy Constraints:** Real dangerous anomalies (vehicle collisions, physical assaults, fires, unconsented theft) **cannot** be staged safely or recorded secretly on non-consenting citizens.

Because of these constraints, top peer-reviewed computer vision benchmarks solved original video collection in specific, documented ways—and **those precedents dictate what is actually feasible and scientifically valid for an undergraduate CSE thesis.**

---

## 2. Five Original Data Collection Pathways (Evaluated Honestly)

| Pathway & Peer-Reviewed Precedent | How It Works | Strengths | Fatal Traps / Limitations | Verdict for B.Sc. Thesis |
|---|---|---|---|---|
| **1. "Needle-in-a-Natural-Haystack" Controlled Campus / Lot Filming**<br>*(Precedents: `NWPU Campus` CVPR 2023; `CUHK Avenue` ICCV 2013; `MEVA` WACV 2021)* | Record long, continuous **15–45 minute** sessions of normal real campus/corridor/lot activity on static tripods (with institutional permission & notice), embedding **1–2 scripted, safe, non-injurious rare events** performed by consenting volunteers wearing consistent everyday clothing. | True unbroken long continuous streams (fixes `UCF-Crime`'s short `~3.6 min` average clip length & YouTube compilation cuts); exact ground-truth `[t_start, t_end]`; zero physical danger; explicit consent from actors; tests local lighting/crowds. | Risk of actor/wardrobe shortcuts, awkward "camera-aware acting", or time-of-day lighting mismatch if not strictly controlled; still requires IRB/permission and bystander face blurring. | **PRIMARY RECOMMENDED ORIGINAL VIDEO PATHWAY** (as an **external validation cohort** alongside `UCA`/`UCF-Crime`). |
| **2. Retrospective Institutional CCTV Archive Export**<br>*(Campus security / building / parking lot DVR exports)* | Request 20–50 hours of pre-recorded campus or building CCTV footage from university security/administration. | 100% authentic CCTV compression, frame rate (`10–15 fps`), elevation angle, and real unscripted crowd dynamics. | Almost 100% normal background with few/zero dramatic anomalies unless security logs rare incidents; strict administrative clearance, non-redistribution rules, and heavy bystander face redaction burdens. | **USEFUL SUPPLEMENT FOR NEGATIVE/ABSENT-EVENT FALSE-ALARM TESTING ONLY** (if admin grants written access). |
| **3. Roadside / Dashcam Natural Street Observation**<br>*(Precedents: `VIRAT` CVPR 2011; `DoTA` TPAMI)* | Mount a tripod or dashcam along public streets/intersections to record 15–30+ hours of real local traffic and extract natural anomalies (sudden braking, wrong-way riding, stalled vehicles, awkward crossings). | Authentic real-world traffic chaos, day/dusk/night glare, and local vehicles (e.g., rickshaws, motorbikes, pedestrians). | Extremely time-consuming (many hours of filming + manual watching just to find 15–20 real events); severe privacy redaction burden (license plates + hundreds of unconsented bystander faces). | **FEASIBLE ONLY AS SMALL NATURAL TRAFFIC SUBSET** if you budget 15–25h of screening + automated face/plate blurring. |
| **4. Original Natural-Language Query & Paraphrase Layer Over Un-Captioned Real Surveillance Videos**<br>*(Target corpora: `MEVA` CC BY-4.0 328h ground, `VIRAT` 8.6h HD, `NWPU Campus` 16.3h, `ShanghaiTech`)* | These major public surveillance benchmarks already contain **authentic long untrimmed footage** and action/frame labels—but **zero free-form natural-language retrieval queries**. Authoring verified NL queries, viewpoint paraphrases, exact `[t_start, t_end]` bounds, and hard-negative absent queries creates an original multimodal benchmark. | Zero filming safety risks; zero bystander IRB liability; genuine multi-camera untrimmed hours (`MEVA` is CC BY-4.0); directly creates a genuinely missing multimodal annotation resource. | Produces original **annotations/queries**, not original local pixels—so clarify upfront whether the advisor requires *original local video pixels* or *original benchmark curation*. | **HIGHEST SCIENTIFIC ROI / LOWEST LEGAL RISK** (can be paired with Option 1's 10–15h local video cohort!). |
| **5. Synthetic 3D Game-Engine Video**<br>*(Precedent: `UBnormal` CVPR 2022)* | Generate rare crashes, falls, or intrusions in Unreal/CARLA/Unity with exact frame timestamps. | Unlimited safe dangerous anomalies and exact ground-truth masks/bounds. | Large sim-to-real appearance gap (`CLIP`/`SigLIP` behaves very differently on clean 3D renders than compressed noisy CCTV). | **SECONDARY STRESS TEST ONLY**; never a substitute for real camera video. |

---

## 3. Comprehensive Considerations Checklist

### A. Scientific & Methodological Considerations (Preventing Invalid Data)

If you film original footage using **Pathway 1 (Controlled Campus / Lot Filming)** or **Pathway 3 (Roadside)**, seven scientific failure modes must be engineered out *before* pressing record:

1. **Actor & Outfit Shortcut Leakage (`NWPU Campus` Contrast Control):**
   - *Trap:* Random passersby walk in normal clips while 3 teammates in distinct clothes perform all anomalies. Vision-language or temporal adapters quickly memorize those 3 people or shirt colors instead of the event!
   - *Protocol:* Volunteers must appear in **both** normal routine segments (walking past calmly, sitting on the bench, standing near the gate and leaving normally—the exact contrast-action design used in `NWPU Campus`, CVPR 2023) and rare-event segments, rotating outfits and roles across scenes.
2. **Time-of-Day, Shadow, and Weather Confounding:**
   - *Trap:* Recording 3 hours of normal footage at 10:00 AM and all staged anomalies at 4:30 PM lets models distinguish normal vs. anomaly by sun angle or shadow length.
   - *Protocol:* Shoot normal background and target events continuously inside the **same recording block** (e.g., 25 minutes continuous: minutes 0–11 normal activity, 8-second event at minute 11:30, minutes 12–25 normal activity).
3. **Preserving True Event Rarity ("Long Untrimmed" Validity):**
   - *Trap:* Creating 30-second acted clips (which repeats the `Charades-STA` short-clip trap!).
   - *Protocol:* Keep individual continuous takes **15–45 minutes long** with **0, 1, or at most 2** rare events (`4–20 seconds` each), maintaining an anomaly density of **`< 2–3%` of total frames**, plus at least **25–30% completely normal recordings (0 anomalies)** specifically to test `"No Relevant Event Found"` abstention.
4. **Eliminating Camera-Aware Acting Bias:**
   - *Trap:* Actors looking directly at a phone held at eye level, waiting for a `"3-2-1 action"` cue, or falling in slow motion looks fake.
   - *Protocol:* Mount cameras elevated at realistic CCTV perspective (`2.5–4.0 meters` high on tall tripods, stair landings, or balconies), record continuously for long blocks so volunteers move naturally at normal speed, never stare at the lens, and discard obvious theatrical takes.
5. **Strict Scene / Camera-Disjoint Splitting (Zero Background Leakage):**
   - *Trap:* Splitting two 15-minute clips from the *same* stationary camera across `dev` (calibration) and `test` leaks static scene geometry and lighting.
   - *Protocol:* Partition strictly by **physical camera scene ID** (e.g., Scenes 1–2 for threshold/gate calibration; Scenes 3–8 strictly held out for unseen-scene testing).
6. **The Privacy-vs.-Utility Paradox (Face Blurring Impact on `CLIP` / `SigLIP`):**
   - *Research Evidence:* Computer vision privacy studies (`STPrivacy` ICCV; `Privacy Beyond Pixels` ICLR) prove that heavy pixel blurring/black-boxing degrades spatiotemporal representation quality—and worse, **selective blurring** (blurring only bystanders or only actors) creates an instant visual shortcut for detectors!
   - *Protocol:*
     - Keep unblurred foreground faces *only* for consenting actors in controlled closed/quiet areas if IRB permits thesis-only evaluation; OR
     - If any non-consenting bystanders appear (or if preparing footage for wider sharing), run **uniform automated face + license-plate detection & Gaussian blurring across 100% of frames** (actors AND bystanders, normal AND anomaly frames alike—just as `NWPU Campus` and `Ego4D` enforce!).
     - Even better: evaluate **unblurred (consent-only scenes) vs. uniformly blurred** as an explicit ablation to measure whether privacy redaction hurts rare-event retrieval accuracy!
7. **Standardizing Video Codec & Surveillance Bitrate Profile:**
   - *Trap:* Modern smartphones default to `4K 60fps HEVC/H.265` VFR (variable frame rate) HDR `.mov`/`.mp4` files, which differ drastically from real CCTV and cause `PyAV`/`OpenCV` frame-seek drift.
   - *Protocol:* Record at `1080p 30fps` CFR if possible, then transcode archived master analysis files to a uniform surveillance profile: **`1280×720` (720p), constant `15 fps` or `25 fps`, `H.264` (`libx264`), fixed keyframe interval (`GOP = 30` frames / 1–2s), and stripped audio (`-an`)**.

---

### B. Legal, Ethical, Privacy & Safety Considerations

In Bangladesh (and standard international university research ethics), recording human subjects on video carries specific legal and IRB obligations:

1. **Institutional Review Board (IRB) / Ethics Approval:**
   - Recording video of human subjects for academic research normally requires **prior ethical clearance** from your university/departmental IRB or Research Ethics Committee (following Belmont / BMRC human-subject principles).
2. **Bilingual Written Informed Consent (`Bengali + English`):**
   - Every consenting actor/volunteer must sign a written consent form specifying: what actions are recorded, how data are stored (encrypted local drive), who may view the footage, retention/deletion timeline, and **whether footage is restricted strictly to internal thesis evaluation/defense vs. blurred public release**.
   - **No Coercion Rule:** Volunteers (fellow students/friends) must participate purely voluntarily with explicit right to withdraw and have their clips deleted.
3. **Non-Consenting Bystander Protection & Legal Boundaries:**
   - Under constitutional privacy principles (e.g., Article 43 in Bangladesh) and campus governance rules:
     - **Obtain Written Campus/Property Permission** from university administration / proctor / lab authority before mounting tripods in corridors, gates, or parking lots.
     - **No Covert / Hidden Recording:** Place clear visible signage (`"Academic Computer Vision Research Filming in Progress"`) near tripod zones, or schedule filming during quiet off-peak campus hours so passersby can avoid the corridor if they wish.
     - **Audio Stripping (`Ego4D` Standard):** Strip all microphone audio immediately (`ffmpeg -an`) so incidental private conversations are never stored.
     - **Strict No-Go Zones & Vulnerable Groups:** Never record washrooms, dorm interiors, medical rooms, prayer spaces, or identifiable minors/children.
     - **Mandatory De-Identification:** Blur all non-consenting bystander faces and vehicle license plates before analysis/sharing; keep unredacted files strictly offline (never upload raw footage to Google Drive public links, YouTube, or third-party cloud LLM APIs).
4. **Physical Safety Protocol During Staging:**
   - **Safe Anomaly Taxonomy Only:** Use **only zero-harm scenarios** (`abandoned backpack`, `sudden calm collapse onto grass/padded mat`, `wrong-way bicycle in pedestrian lane`, `unauthorized gate/cone crossing`, `dropping/leaving box`, `sudden running/chase`, `blocked walkway`, `erratic parked-car door unloading with spotter`).
   - **Strictly Prohibited:** Zero real road accidents, zero moving-car stunt tests, zero real physical hits/fighting, zero weapon props in public view (to avoid panic or security intervention).

---

### C. Technical Design: Safe Rare-Event Taxonomy & Annotation Protocol

#### 1. Recommended Target Rare-Event Categories (8 Safe, Visually Distinct + Subtle Classes)
Design classes that directly test both **noun/object visibility** AND **motion/temporal change** (exposing frozen `CLIP`/`SigLIP` strengths and weaknesses!):

| Category | Example Scripted Safe Scenario | Visual Cue Type | Why Scientifically Valuable |
|---|---|---|---|
| **1. Sudden Fall / Collapse** | Pedestrian trips or slowly collapses onto grass/mat and remains down `8–15s` | Sudden posture + temporal stillness | Tests whether frame-level `CLIP` spots a lying person vs. brief falling motion |
| **2. Abandoned Object** | Person sets backpack/box down near wall/bench and walks out of frame for `20s+` | Actor leaves + persistent object | Classic surveillance query requiring temporal context (not single-frame detection!) |
| **3. Wrong-Way / Lane Intrusion** | Cyclist or scooter rides against marked pedestrian flow or inside restricted corridor | Motion direction / context rule | Tests whether frozen image encoders fail on directionality (`"wrong way"`) |
| **4. Restricted Zone Entry** | Person steps over safety tape / enters marked off-limits corner or climbs low barrier | Spatial boundary + contrast normal walk | Directly supports `NWPU`-style contrast pairs (walk near tape vs. cross tape) |
| **5. Sudden Sprint / Chasing** | Person abruptly breaks from normal walking crowd into fast sprint or chase | Sudden velocity spike | Stress-tests sparse `0.25–0.5 fps` sampling (`< 5s` duration window!) |
| **6. Suspicious Drop / Handoff** | Two people meet briefly, swap/drop bag behind pillar, and split quickly | Brief multi-person interaction | Tests occlusion and subtle multi-person query phrasing |
| **7. Walkway / Exit Obstruction** | Person places large carton/bicycle blocking doorway/stairs and walks away | Object blocking functional path | Realistic workplace/campus safety event |
| **8. Parked-Zone / Curb Anomaly** | In controlled quiet lot: vehicle stops hazardously blocking path or door left wide open | Outdoor lighting / vehicle scale | Connects to road/parking monitoring without traffic danger |

#### 2. Query & Temporal Boundary Annotation Rules
- **Tool:** Use **`VIA v3` (VGG Image Annotator, [`http://www.robots.ox.ac.uk/~vgg/software/via/`](http://www.robots.ox.ac.uk/~vgg/software/via/))**—runs 100% locally offline as a single HTML file in a browser, exports clean JSON/CSV temporal intervals `[t_start, t_end]` without uploading videos to any cloud server.
- **Blind Query Authoring:** Have an annotator *who did not read the shooting script* watch the video and write natural-language descriptions (e.g., *"A person in a dark jacket leaves a black backpack next to the concrete bench and walks away to the right"*), marking exact `[t_start, t_end]` down to `0.5s` precision.
- **Paraphrase Variants (Robustness Test):** Write **1 alternate paraphrase per event** changing verb phrasing or omitting clothing color (`"Someone abandons a bag beside a walkway bench and exits"`) so you can measure **bag-of-nouns vs. action-verb sensitivity**!
- **Hard-Negative Absent-Event Queries (`No Relevant Event Found`):** For every video (both normal-only videos and positive videos), pair **at least 2–3 plausible but non-occurring queries** matching the *same scene nouns* (`"A cyclist rides through the corridor"` tested on a corridor video where people only walk!). This builds hard absent-event trials rather than trivial mismatches.
- **Inter-Annotator Agreement (IAA):** Have a second independent annotator mark `[t_start, t_end]` on **30–50% of positive events** and report **mean pairwise temporal IoU (`tIoU`)** in the thesis!

---

### D. Practical Scale, Equipment, Storage & Timeline Arithmetic

#### 1. Realistic Target Dataset Scale (Scoped as Independent Local External Validation Cohort)
- **Total Duration:** **10–15 hours** of continuous recordings across **24–36 long videos** (`15–40 minutes` each).
- **Scenes & Conditions:** **6–8 distinct campus/lot camera viewpoints** (indoor corridor, building lobby/exit, outdoor walkway, gate entrance, parking bay), including **daylight, shaded/indoor low-light, and evening/dusk** lighting slices.
- **Events & Queries:**
  - **40–60 positive rare-event intervals** (`4–20 seconds` each; `< 2.5%` anomaly frame ratio across the dataset) + **8–10 purely normal 20–30 min recordings** (0 events).
  - **~150–200 natural-language queries** (positive + paraphrases + hard-negative absent queries).

#### 2. Storage, Equipment & Compute Arithmetic (Verified Math)
- **Equipment Needed (Zero Extra Cost):** 1–2 smartphones (`1080p`), 1–2 standard tripods/clamp mounts + power banks (for 45-min takes), props (backpack, cardboard box, safety cones/tape, bicycle), local PC for `ffmpeg` conversion.
- **Disk Footprint (`H.264` Standardized `720p @ 15 fps`, `~2–3 Mbps`):**
  $$\frac{2.5\text{ Mbps} \times 3600\text{ s}}{8} \approx 1.125\text{ GB/hour}$$
  - **12 hours** standardized video $\approx \mathbf{13.5\text{ GB}}$ (easily fits alongside the scoped `UCA` subset on local SSD).
  - **Cached `1 fps` `CLIP/SigLIP` `512-d float16` Embeddings (12 hours = 43,200 frames):**
    $$43{,}200 \times 512 \times 2\text{ bytes} \approx \mathbf{42.2\text{ MiB}}$$
- **Recording & Annotation Labor Estimate:**
  - Filming 12–15 hours across 6–8 scenes (with 2–3 volunteers): **~3–4 afternoon/evening sessions** (~16–20 hours total calendar time, running long continuous takes while sitting nearby).
  - Transcoding, audio stripping, automated face-blur pass & manual audit (`ffmpeg` + local Python): **~4–6 hours**.
  - Blind temporal annotation in `VIA v3` + IAA double-pass + query paraphrasing: **~10–15 hours**.
  - **Total effort:** **~30–40 person-hours (~2.5–3 weeks)** if campus permission & IRB review clear cleanly.

---

## 4. Recommended Hybrid Research Architecture (Public + Original)

**Never replace `UCA`/`UCF-Crime` with a 12-hour student-filmed dataset, and never mix them blindly into one shuffled pool.** Instead, structure the thesis cleanly in two layers:

1. **Primary Benchmark & Calibration (`Public`):** Stratified video-disjoint `UCA` (`UCF-Crime`) subset (400–600 real surveillance videos, plus optional `MEVA`/`VIRAT` NL-annotated supplement) for large-scale matched-budget ablations (`Uniform Sparse` vs. `Stage-1/Stage-2`, rarity normalization, calibrated no-match gate, and `CLIP`/`SigLIP`/`VadCLIP` comparisons).
2. **Independent Local Out-of-Distribution Test Cohort (`Original`, 10–15 Hours):** Keep the original campus/lot recordings **100% held out from training/threshold tuning**. Evaluate the *frozen* pipeline and *`UCA`-calibrated* thresholds on your unbroken 15–45 min continuous recordings to answer three high-value scientific questions:
   - Do speedups and localization (`R@1@tIoU=0.5`) hold on **truly unbroken 20–40 minute streams** (vs. `UCF-Crime`'s shorter ~3.6 min average clips)?
   - Does **rarity normalization** transfer across unseen local camera viewpoints, local clothing, and dusk lighting?
   - Does a threshold tuned on `UCA` keep false alarms low (`FPR@90% Recall`) on **100% normal continuous campus footage**, or does domain shift require local threshold calibration?
   - *(Bonus diagnostic if anonymized):* How much does uniform bystander face blurring affect `CLIP`/`SigLIP` rare-event recall vs. unblurred consent-only recordings?

---

## 5. Decision Gates Before Committing to Original Filming

1. **Gate 1 (Week 1–2): Advisor Alignment** — Confirm whether the advisor expects (a) **original local video pixels** (Pathway 1: 10–15h controlled campus/lot recordings) or (b) **original NL queries/paraphrases over `MEVA`/`VIRAT`/`NWPU`** (Pathway 4), or both.
2. **Gate 2 (Week 2–4): Campus Permission & IRB Clearance** — Secure written departmental/campus filming permission and IRB/ethics review + bilingual consent forms *before* recording any human subjects. If IRB/campus approval stalls past **Week 5**, fall back cleanly to **Pathway 4** (original NL query + paraphrase + hard-negative curation over `MEVA`/`VIRAT`/`NWPU`) + `UCA` so your Month-3 Pre-Defence and 4–6 month graduation timeline remain 100% protected.
3. **Gate 3 (Pilot Take):** Film **one 20-minute pilot session** (1 scene, 2 safe events + contrast walks), run `ffmpeg` standardization + face blurring + `VIA v3` annotation + `PyAV` seek timing on your local PC/RTX 5060 Ti workstation before filming all 6–8 scenes!
