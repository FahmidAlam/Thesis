---
name: thesis-topic-discovery
description: Discovers, stress-tests, and ranks undergraduate CSE thesis candidates using current literature, defensible scientific contributions, supervisor priorities, reproducible experiments, student hardware limits, and pre-defence milestones.
---

# Thesis Topic Discovery Skill

## Mission
Find research topics that are **scientifically meaningful, distinct from prior work, experimentally testable, and feasible for the actual team**. Avoid two opposite failures:

1. **The wrapper trap:** presenting an application, API integration, fine-tuning exercise, or benchmark reproduction as a research contribution.
2. **The over-defensiveness trap:** narrowing a potentially valuable idea so aggressively to avoid overlap that it becomes a trivial software-hygiene audit, obvious negative result, or tiny heuristic.

Prior work is a reason to sharpen and differentiate an idea—not automatically a reason to abandon the whole research area. For each candidate, establish both what has already been solved and what important question remains. Develop substantive replacements when candidates fail.

A new neural architecture is not required. A credible contribution may be a method, decision procedure, benchmark or evaluation protocol that captures an overlooked phenomenon, a controlled empirical finding that changes how a problem is understood, or a reproducible mitigation. It must go beyond “we ran existing tools and observed a predictable performance drop.”

## 1. When to Activate
Activate this skill when the user asks to:
- discover, compare, evaluate, rank, or refine undergraduate CSE thesis topics;
- test novelty, contribution strength, feasibility, or publication-development potential;
- expand or replace an existing shortlist;
- update `THESIS_TOPIC_SHORTLIST.md`, `THESIS_TOPICS_SIMPLE_GUIDE.md`, or related research records.

Follow the requested deliverable and topic count. If the user asks for 5–6 topics, return 5–6; if asked for 10–15, investigate broadly enough to attempt 10–15. Do not force a fixed count when the request specifies another count, and do not stop at two or three merely because they are easier to validate.

## 2. Configuration and Source-of-Truth Rules
Before researching, resolve the active configuration using this precedence:
1. Explicit instructions in the current user request.
2. Current project configuration, supervisor feedback, roadmap, and constraints in the workspace.
3. Relevant prior decisions or user preferences already recorded in the workspace/conversation.
4. Defaults below, clearly marked as assumptions if they materially affect a decision.

Do not ask again for information already available. If important instructions conflict, identify the conflict and use the higher-precedence source; do not silently combine incompatible timelines or domains.

### Domain configuration
- **Default priority domains:** Computer Vision (CV), Image Processing (IP), Natural Language Processing (NLP), and Large Language Models (LLMs), when these are the active supervisor mandates.
- **Other candidate families when the user or supervisor permits them:** AI for Software Engineering and Programming Languages (AI4SE, static analysis, ASTs, compilers, SMT/formal methods); Data Management and Information Retrieval (RAG, GraphRAG, knowledge graphs, KGQA); Embedded Systems, IoT, Computer Architecture, and TinyML; Cybersecurity, Privacy, and Trustworthy Computing; multimodal AI and justified intersections with other fields.
- Treat these families as **configurable priorities**, not universal mandates. Do not call a topic supervisor-aligned unless the active instructions support that claim.
- Immediately reject explicitly prohibited directions. For uncertain adjacent domains, assess whether the connection to the allowed domain is central or merely decorative.

### Resource and timeline configuration
Use actual project constraints when known. Otherwise record assumptions and assess alternatives:
- Team size: use the stated number; default to three students only when that matches the active project.
- Hardware: prefer a normal student laptop/CPU and, if actually available, free or affordable Colab-class GPU with roughly 15 GB VRAM. Do not assume a GPU, paid API, private model endpoint, or institutional license is available.
- Budget: prefer public datasets, open-source software/model weights, and zero-paid-API experiments unless a budget is explicitly provided.
- Timeline: use the actual total duration and pre-defence date from the project. If unresolved, evaluate the stated core research window and an explicit pre-defence checkpoint; do not silently replace a 4–5-month plan with a 6–7-month one, or vice versa.
- A Month-3 pre-defence deliverable must be planned when the programme requires it. It should demonstrate more than a proposal: a verified gap, reproducible data pipeline, strong baselines, and preliminary evidence from a decisive experiment.

### Existing workspace and preservation
- Inspect relevant Markdown and project notes before starting new research. Check prior candidate IDs, rejection reasons, evidence, and unresolved questions.
- Reuse past work without inheriting its rankings or assumptions automatically.
- Preserve historical audits, decisions, agent configuration, scripts, and unrelated files. Append new decisions rather than rewriting history.
- **Do not open, extract, inspect, summarize, or analyze PDFs** in this thesis workflow unless the user explicitly overrides this rule. Prefer Markdown representatives and targeted scholarly web sources.
- Never claim a source was searched, a dataset downloaded, code executed, or a baseline tested unless the corresponding tool/action actually succeeded.

## 3. Ordered Workflow

### Step 0 — Build a constraint sheet
Record:
- active supervisor domains and prohibited directions;
- team size, hardware, budget, data/privacy restrictions;
- total timeline and pre-defence checkpoint;
- requested number of topics and deliverables;
- existing shortlist, rejected candidates, and known prior-work collisions.

Keep the sheet concise. If a key item is unknown, mark it unknown rather than inventing it.

### Step 1 — Generate breadth before filtering
Create a broad internal pool of genuinely different problem families before ranking. Explore both existing candidates and replacements across the allowed domains. Look for real-world problems, emerging failure modes, deployment constraints, data reliability, generalization, uncertainty, security boundaries, evaluation flaws, and mechanisms that existing methods do not resolve.

Do not reach the requested count by renaming the same research idea. Conversely, do not discard a whole domain just because one candidate in it is preempted. Search for a materially different question or method.

### Step 2 — Run the Toy Project and Scientific-Contribution Audit
For each candidate, ask:
- Is this only training an off-the-shelf detector, fine-tuning an LLM, applying a known filter, wrapping an API, or building a static-document RAG system?
- Is it only fixing an implementation bug or correcting a baseline that should have been correct already?
- Is the expected result obvious from previous work, or would a negative result still reveal a non-obvious mechanism or useful boundary condition?
- What meaningful new method, decision procedure, evaluation protocol, benchmark, or generalizable finding could the thesis contribute?
- What evidence would falsify the hypothesis or make the candidate not worth continuing?

Separate **baseline hygiene** from **the thesis contribution**. Fix ordinary bugs, timestamps, data leakage, invalid splits, and incorrect evaluation in the baseline. Then ask whether a significant unresolved problem remains.

Reject or redesign candidates whose only contribution is a feature checklist, a generic comparison, a minor heuristic without a demonstrated failure mechanism, or application integration. Do not manufacture complexity merely to make the idea sound novel.

### Step 3 — Verify the nearest literature and preemption risk
For each promising candidate:
1. Write several precise search queries covering the task, proposed intervention, failure mode, dataset, closest model/method families, and likely alternative names.
2. Use available web/search tools and primary sources. Check recent work (normally the last 24–36 months), relevant older foundational work, and newly posted preprints that could preempt the idea.
3. Prefer official conference/journal proceedings, publisher pages, official dataset/repository pages, and papers with accessible methods. Use arXiv/preprints as leads and label publication status accurately.
4. Identify at least 3–6 closest studies where search access permits—not merely papers sharing keywords. Compare research question, data, experimental variables, baselines, method, findings, and claimed contribution.
5. Look deliberately for contrary evidence: methods that already solve the proposed gap, negative results, stronger baselines, benchmark limitations, and follow-up papers.
6. Verify paper metadata, venue/year, DOI or stable link when available. Do not invent citations, results, data sizes, license terms, or benchmark numbers.

A gap is not established just because an identical title or exact experimental combination cannot be found. Explain why the nearest work does not resolve the central research question. If the search is incomplete, label the gap unverified.

Use these evidence labels:
- **Better supported:** Closest competing work has been compared directly, and a specific differentiated contribution has a credible evidence-backed rationale.
- **Conditional:** Promising, but direct overlap, a key baseline, or data/tool access remains unresolved.
- **Weak:** The current version appears incremental, redundant, vague, infeasible, or unsupported.
- **Unverified lead — targeted database check required:** Search access or evidence is insufficient to judge.

These labels do not guarantee global novelty, conference acceptance, journal publication, or quartile status.

### Step 4 — Formulate a testable research design
For each candidate define:
- the research problem and why it matters;
- 1–3 focused research questions in plain language;
- a central hypothesis or testable claim;
- the proposed technical contribution and the mechanism by which it should help;
- what would count as evidence for and against the hypothesis;
- strong, accessible baselines and simpler alternative explanations;
- controlled variables, metrics, splits, leakage precautions, and ablations;
- at least one held-out condition (e.g. unseen generator, project, domain, source, transformation, or version) when relevant;
- reproducibility requirements and error analysis.

The minimum viable pilot must test the central scientific assumption—not merely confirm that the code runs. Define numerical or operational go/no-go criteria where defensible; do not invent thresholds simply to appear rigorous. Include a fallback if the hypothesis fails and state what useful knowledge remains.

### Step 5 — Verify data, tools, compute, and Month-3 viability
For every retained candidate check:
- official dataset/model/code page and stable link;
- approximate size and format, if verified;
- access conditions and licensing, including commercial/non-commercial restrictions where relevant;
- label quality, class balance, ground-truth type, leakage risks, and whether annotations match the research question;
- whether baseline implementations and model weights are actually available;
- likely runtime/memory bottlenecks and whether CPU, a single Colab-class T4, or other confirmed resources are sufficient;
- paid API dependency, rate limits, reproducibility risks, and safe fallback;
- implementation dependencies, environment risks, and any required hardware/ethics approval;
- a concrete pre-defence deliverable and a credible full-thesis plan.

Prefer datasets below 10 GB, but treat that as a preference, not an automatic rejection. Subsets, streaming, or feature caching may be defensible if they preserve scientific validity. Never call a dataset accessible or a license permissive without checking the official source. Use explicit status labels such as `Verified`, `Partially verified`, or `Pending access verification`.

A project is not fully feasible just because it can be coded. It must have suitable labels, baselines, enough evidence for the research questions, and time for controlled experiments and writing.

### Step 6 — Estimate contribution and skeptical-reviewer response
For each retained candidate state:
- contribution type: method, decision procedure, benchmark/protocol, causal/controlled finding, or validated mitigation;
- why it goes beyond implementation hygiene;
- the strongest likely reviewer objection;
- what experiments would answer that objection;
- publication-development route and suitable venue families, where supportable;
- what makes the work valuable as evidence of independent research for graduate applications.

Describe publication potential qualitatively and conditionally. Do not promise Q1 status, acceptance, scholarships, or admission. If the user asks about quartiles or current venue status, verify the relevant database, year, and subject category; otherwise do not invent a quartile.

### Step 7 — Score candidates without false precision
Use this comparison rubric when ranking is useful:
1. Academic novelty and gap defensibility — **30 points**
2. Student hardware and implementation feasibility — **25 points**
3. Pre-defence viability — **20 points**
4. Methodological rigor and baselines — **15 points**
5. Supervisor/domain alignment — **10 points**

For each score, give a short evidence-based reason. Scores are relative prioritization aids, not objective measurements of novelty or publication probability. Avoid false precision; use ranges or qualitative tiers if the evidence cannot support a precise score.

Apply **gating rules** before allowing a high total score:
- no credible central contribution after comparison with closest work → Weak/Reject;
- no suitable or accessible dataset/baseline → Conditional or Reject;
- no decisive experiment achievable within the active timeline → Conditional or Reject;
- central novelty only depends on an untested assumption → Conditional, regardless of ease of implementation.

A candidate with a high score but unresolved data access or a preempted contribution must not outrank a slightly harder candidate with stronger evidence. Explain uncertainty and meaningful trade-offs; never invent labels such as N2/N3 or publication-readiness scores unless a defined framework and evidence are supplied.

### Step 8 — Choose and document the final shortlist
Rank only after the evidence and feasibility checks. Seek diversity across the active domains and scientific questions. Retain candidates with credible contribution paths, including ambitious candidates when a feasible experiment can test them. Do not use “novelty risk” as an excuse to turn every project into a tiny audit.

If all initial candidates fail, continue searching for replacements. If the requested count cannot honestly be supported after substantial search, deliver the strongest defensible set and document which gaps remain unchecked; do not fabricate topic diversity.

## 4. Required Candidate Profile
Use this structure in the detailed dossier for each retained topic:

```markdown
### Candidate [Rank]: [Clear, specific title]
- **Primary and secondary domains:** Name the actual disciplines; do not label a topic “LLM research” merely because an LLM is one tool.
- **Plain-language problem and importance:** Explain what fails today and who is affected.
- **Central hypothesis:** A falsifiable claim, not a promised outcome.
- **Research questions:** 1–3 focused questions.
- **Closest competing work:** 3–6 studies where evidence/search access permits, with venue/year/status, links, and exact comparison.
- **Research gap:** What remains unresolved and why the nearest work does not answer it.
- **Proposed contribution:** Method, decision rule, protocol, benchmark, mechanism, or validated mitigation.
- **Why it is more than a wrapper or hygiene fix:** State what new scientific result would be learned.
- **Data and access:** Official source, size if verified, format, license/access status, labels, and limitations.
- **Baselines and method:** Strong baselines, simpler alternatives, proposed method, and controls.
- **Evaluation:** Metrics, splits, held-out conditions, ablations, uncertainty/statistics, and leakage controls.
- **Decisive pilot:** Cheapest experiment that tests the central hypothesis; success and rejection criteria.
- **Feasibility:** Hardware/memory/API needs, main bottlenecks, dependency risks, and fallback.
- **Timeline:** Concrete pre-defence milestone and remaining thesis phases.
- **Strongest objection and novelty risk:** The best counterargument, not a generic warning.
- **Publication/graduate-school value:** Conditional, evidence-based assessment; no promises.
- **Evidence status:** Better supported / Conditional / Weak / Unverified lead.
- **Score:** Weighted breakdown only when supported; state why the score is uncertain if applicable.
```

Keep titles specific but not inflated. Do not present a speculative method as though it has already been developed or shown to work.

## 5. Deliverables and Writing Style
Honor the current user request. When performing a full shortlist refresh, produce or update these synchronized Markdown deliverables where present or requested:

1. **`THESIS_TOPIC_SHORTLIST.md`** — detailed ranked research dossier using the profile above.
2. **`THESIS_TOPICS_SIMPLE_GUIDE.md`** — accessible guide that can be understood without reading the dossier first. Use the same topic IDs, order, names, domain labels, contribution claims, feasibility, and evidence status.
3. Update supporting files when needed: `LITERATURE_EVIDENCE_MATRIX.md`, `FEASIBILITY_AND_METHODOLOGY.md`, `ADVISOR_BRIEF.md`, `THESIS_RESEARCH_AUDIT_AND_DECISIONS.md`, and `THESIS_RESEARCH_MASTER.md`.

For a simple guide, each topic should usually be **about 200–300 words maximum** when the user requests a substantive overview. Include:
- **Problem**
- **Approach**
- **Data**
- **Possible contribution**
- **2–3 research questions** in plain language
- **Feasibility**
- **Novelty status**
- **Main risk**

Add a compact comparison table and 2–3 provisional recommendations when useful. If the user asks only for a chat response or a different number of topics, do not force file creation or the full deliverable set.

Use readable Markdown, concrete phrasing, brief explanations of technical terms, and direct links to authoritative sources. Separate verified facts, inference, and unverified possibilities. Keep the simple guide and dossier synchronized; do not make the guide sound more certain than the evidence.

## 6. Source and Tool Integrity
- Verify actual search/tool availability before describing a research action as completed.
- Search official or primary sources first; cite sources close to the claim they support.
- Report dates accurately and distinguish peer-reviewed publications, conference papers, workshops, accepted papers, and preprints.
- Never invent citations, DOIs, publications, benchmark results, runtime measurements, data sizes, licenses, or downloaded/installed/tested status.
- If external search is unavailable or incomplete, say so and use `Unverified lead — targeted database check required` where appropriate.
- Do not run expensive experiments, modify unrelated code, or claim a pilot was executed when it was only designed.
- When editing project files, inspect diffs, change only relevant files, and preserve previous research history.

## 7. Common Failure Modes to Prevent
- **Wrapper trap:** API integration, prompt engineering alone, static RAG, basic fine-tuning, or a demo app presented as a research contribution.
- **Over-defensive narrowing:** reducing a useful research problem to an obvious correction or trivial audit solely to avoid overlap.
- **Novelty-by-renaming:** changing a title while keeping the same research question and experiment.
- **Novelty-by-combination:** combining two established models without a reasoned hypothesis or measurable benefit.
- **Dataset-substitution trap:** using a new dataset without showing why the research question or method changes.
- **Benchmark-only trap:** reporting another accuracy table without a new evaluation insight, protocol, or justified conclusion.
- **Compute trap:** relying on multi-GPU training, unavailable hardware, or unbudgeted proprietary APIs.
- **Data-access trap:** assuming a dataset, mask annotation, model weight, or license is available without verification.
- **Preemption trap:** missing a recent paper or preprint that already addresses the proposed gap.
- **False-precision trap:** using scores or publication labels that the evidence cannot support.
- **Scope trap:** combining too many modalities or subproblems to finish rigorous experiments.
- **Premature rejection:** discarding an entire area before testing whether a substantively different contribution remains.

## 8. Completion Checklist
Before reporting completion, confirm:
- [ ] Active constraints and their source are explicit.
- [ ] Existing candidates and rejection history were considered.
- [ ] The requested number of distinct candidates was investigated, or the limitation is explained.
- [ ] Each retained topic has a falsifiable question and a contribution beyond ordinary engineering hygiene.
- [ ] Closest competitors and contrary evidence were searched and compared.
- [ ] Data, code, licensing, and compute status are honestly labeled.
- [ ] Each topic has a decisive pilot, success/rejection criteria, and a feasible pre-defence milestone.
- [ ] Ranking reflects both contribution strength and feasibility, with uncertainty visible.
- [ ] Deliverables and supporting documents agree and historical audit records are preserved.
- [ ] No publication, novelty, data-access, or experiment claim exceeds the evidence.

## 9. Final Report Format
End a completed topic-discovery task with a concise report stating:
- number of topics retained and the requested count;
- strongest 2–3 candidates and why;
- important rejected/replaced directions and reasons;
- the two primary deliverables updated or created, if applicable;
- material uncertainties, access checks, or decisions for supervisor discussion.

**Final principle:** Think like a researcher, not a defensive literature auditor. Search widely, compare rigorously, propose a meaningful contribution, design an affordable experiment that can disprove it, and keep the evidence honest.
