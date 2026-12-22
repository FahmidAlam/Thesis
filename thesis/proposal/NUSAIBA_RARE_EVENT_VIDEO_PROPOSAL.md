# An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos

**Owner:** Nusaiba  
**Source:** Preserved Markdown record of the 5-page advisor-updated topic proposal submitted `2026-11-18`.  
**Research Question:** *"How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?"*

---

## 1. Introduction

Video cameras are used in many areas, including road monitoring, public safety, factories, hospitals, and wildlife research. These cameras can produce large amounts of video every day. Most of the recorded footage may contain routine activities, while an important event may occur only once and last for a few seconds.

For example, a road camera may record a full day of traffic. If an investigator needs to find the moment when a person falls or a vehicle makes an unusual movement, the investigator may need to review a large part of the recording. This process is time-consuming and inefficient.

Video retrieval aims to find relevant video content in response to a user's search request. In this research, the user will describe an event in ordinary language, such as *"Find the moment when a person falls while crossing the road."* The system will analyze the video, identify segments that may match the description, and return the most relevant clips with timestamps.

The focus is on rare events in long, untrimmed videos. The research will investigate how pretrained visual and language models, temporal information, and hierarchical searching can be combined to retrieve relevant events efficiently.

## 2. Problem Statement

Long, untrimmed videos contain many frames and extended periods of ordinary activity. Rare events may appear only briefly and may be difficult to locate without watching the complete recording. Manual review requires time and effort. Automated systems can also face difficulties when an event is short, visually similar to ordinary activity, recorded under poor conditions, or described using wording that differs from the labels used during model development.

There is a need for a system that can accept a natural-language event description, search a long video, identify relevant moments, and return their temporal locations. The system should also avoid processing every frame at the same level of detail when this is unnecessary.

Therefore, this research will investigate how an efficient, query-guided retrieval framework can identify and temporally localize rare events in long, untrimmed videos while controlling computational cost.

## 3. Motivation

- Reduce the time and effort required to search hours of recorded footage.
- Make it easier to locate rare but important events that occur briefly.
- Allow users to search videos using ordinary language rather than only fixed event labels.
- Investigate ways to reduce unnecessary frame processing and computational cost.
- Support research in video understanding, temporal localization, and multimodal information retrieval.
- Explore whether pretrained models can be adapted to practical video-search tasks without training a large model from scratch.

## 4. Applications

| Application area | Possible use |
|---|---|
| Traffic monitoring | Find road accidents, wrong-way driving, sudden stops, and unusual vehicle activity. |
| Security monitoring | Search for unauthorized entry, abandoned objects, or restricted-area access. |
| Industrial safety | Locate falls, unsafe actions, or entry into dangerous zones. |
| Wildlife research | Find rare animal appearances or unusual animal behaviour in camera recordings. |
| Emergency investigation | Locate important moments in recordings after an incident. |
| Video investigation | Help authorized reviewers search large collections of recorded footage. |

## 5. Research Aim and Objectives

**Aim:** To develop and evaluate a prototype that retrieves rare events from long, untrimmed videos using natural-language queries and returns the relevant clips with temporal boundaries.

**Specific objectives:**
- To develop a natural-language-based video retrieval system using pretrained vision-language models to identify rare events in long, untrimmed videos.
- To investigate hierarchical searching and rarity-aware ranking to improve retrieval accuracy and distinguish rare events from visually similar normal activities.
- To evaluate the system's retrieval performance, temporal localization accuracy, and computational efficiency, including its ability to reject unreliable matches.

## 6. Procedure and Workflow

- Review literature on long-video retrieval, temporal grounding, anomaly detection, and vision-language models.
- Select datasets, event categories, and evaluation methods.
- Prepare videos, annotations, queries, and data splits.
- Extract video frames or segments with timestamps.
- Generate visual and text embeddings using pretrained encoders.
- Calculate similarity scores and rank candidate segments.
- Develop a baseline retrieval system.
- Implement hierarchical search and rarity-aware ranking.
- Identify event start and end timestamps.
- Evaluate retrieval accuracy, localization, and computational efficiency.
- Analyze results, limitations, and document findings.

## 7. Sample Input, Output, and Expected System Behaviour

### 7.1 Sample input

| Input item | Example |
|---|---|
| Video file | `Road_CCTV_Recording.mp4` |
| Video duration | `2 hours` |
| Natural-language query | *"Find the moment when a person falls while crossing the road."* |

### 7.2 Illustrative output

| Output field | Illustrative result |
|---|---|
| Retrieved event | Person falling while crossing the road |
| Start time | `01:14:32` |
| End time | `01:14:39` |
| Clip duration | `7 seconds` |
| Video clip | Extracted segment from `01:14:32` to `01:14:39` |

*(The timestamps and output above are illustrative examples only. Actual results will depend on the video, model, sampling strategy, and evaluation process.)*

### 7.3 Expected Behaviour

If the event is present, the system should return one or more relevant clips with timestamps. If the event is not present, the system should ideally indicate that no sufficiently relevant result was found instead of presenting an unrelated clip as a correct match.

## 8. Expected Outputs

- A working prototype for searching long videos using natural-language queries.
- A video preprocessing and frame/segment feature extraction pipeline.
- A retrieval module based on pretrained visual and text representations.
- A hierarchical search module for refining promising video intervals.
- A temporal localization component that returns start and end timestamps.
- A results interface showing retrieved clips and relevant scores.
- Experimental results comparing the proposed approach with baseline methods.
- A documented analysis of performance, limitations, and possible future improvements.

## 9. Expected Outcomes

- Demonstrate whether pretrained vision-language models can retrieve specified events from long videos.
- Measure whether hierarchical search can reduce processing requirements while preserving retrieval quality.
- Determine whether rarity-aware ranking and temporal context provide measurable benefits.
- Quantify the accuracy of event localization using temporal metrics.
- Identify conditions in which the system performs poorly, such as low lighting, occlusion, or visually similar activities.

## 10. Scope of the Research

The research will focus on offline retrieval from existing long, untrimmed videos. It will accept a natural-language query and return relevant video intervals with timestamps. The initial experiments will use a limited set of event types and publicly available datasets.

- Long, untrimmed video recordings rather than only short, pre-trimmed clips.
- Natural-language queries describing events.
- Pretrained vision-language or video encoders.
- Semantic similarity-based candidate retrieval.
- Hierarchical temporal search and candidate refinement.
- Rare-event ranking and temporal localization.
- Evaluation of retrieval quality and computational efficiency.

## 11. Contribution to Society and Potential Impact

The proposed research may support people who need to review large amounts of recorded video. By reducing manual search time, it may help authorized users locate important events more efficiently.

- **Public safety:** help authorized reviewers locate relevant incidents in traffic or public-area recordings.
- **Accident investigation:** reduce the time required to find possible accident moments.
- **Workplace safety:** support review of recordings for unsafe activities or incidents.
- **Wildlife research:** help researchers locate rare animal appearances in long recordings.
- **Reduced workload:** reduce repetitive manual review of footage.
- **Research development:** contribute experimental evidence to video retrieval and long-video understanding research.

## 12. Conclusion

This research aims to develop an efficient system for retrieving rare events from long videos using natural-language queries. It will use pretrained vision-language models, hierarchical searching, and rarity-aware ranking. The system will identify relevant video clips and estimate their exact timestamps. The expected outcome is more accurate, reliable, and efficient video retrieval with reduced manual effort.
