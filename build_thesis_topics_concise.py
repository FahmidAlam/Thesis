"""Build the concise topic brief using the original PDF's Arial/Letter style.

Editorial condensation of thesis_topics.pdf, not a new literature assessment.
Dataset identifiers and proposed methods come from that document. Feasibility
is phrased as a resource requirement, rather than an experimentally verified claim.
"""

from pathlib import Path
import re

from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "thesis_topics_concise.pdf"

TOPICS = [
    {
        "title": "Screenshot- and Code-Graph-Guided Software Bug Localization",
        "domains": "AI for Software Engineering · Computer Vision · Static Analysis",
        "problem": "A screenshot may show a software bug without revealing which source file or function causes it.",
        "approach": "Combine issue text, screenshots, code syntax trees (ASTs), and dependency graphs. Link visual components and error messages to interface elements, files, and functions, then rank likely locations. Use a separate development set screened for prior model exposure.",
        "data": "<b>MM-IssueLoc</b>; <b>SWE-bench Multimodal</b>; recent open-source frontend issues (development set).",
        "contribution": "A localization method combining visual evidence with code structure, including a rule for down-weighting unhelpful screenshots.",
        "questions": [
            "When do screenshots improve file- and function-level localization?",
            "Does graph-based fusion beat text-only, image-only, and caption-only baselines?",
            "Can the method identify irrelevant or noisy screenshots?",
        ],
        "feasibility": "Use quantized local models and lightweight static analysis; check model memory and runtime on available hardware.",
    },
    {
        "title": "Neuro-Symbolic Test Synthesis for Filtering Incorrect LLM Code Patches",
        "domains": "Software Engineering · LLMs / NLP · Program Verification",
        "problem": "Large language model (LLM) patches can pass existing tests while still breaking program behavior or missing edge cases.",
        "approach": "Use issue text, the buggy function, and candidate patches to identify uncovered branches through AST analysis. Generate targeted edge-case and mutation tests, then combine behavioral tests with symbolic invariant checks to filter patches. Run repositories in reproducible Docker containers.",
        "data": "<b>SWE-bench Lite / Verified</b>; <b>Defects4J-Trans</b>.",
        "contribution": "A patch-filtering pipeline to measure and reduce repairs that pass tests but remain incorrect.",
        "questions": [
            "How many patches pass original tests but fail targeted tests?",
            "Does branch-guided testing catch more errors than unguided generation?",
            "Does filtering retain valid fixes on transformed or decontaminated code?",
        ],
        "feasibility": "Requires compact local coding models, AST tools, and Docker; test execution is a main workload.",
    },
    {
        "title": "Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation",
        "domains": "Knowledge Graphs · Information Retrieval · NLP / LLMs · Data Management",
        "problem": "Retrieval-augmented generation (RAG) can mix documentation from incompatible releases and produce unusable technical answers.",
        "approach": "Combine vector retrieval with a knowledge graph recording version-validity intervals and deprecations. Enforce version constraints with structured Cypher queries, relax constraints explicitly when needed, and flag conflicts. Update changed graph entries incrementally rather than rebuilding the entire index.",
        "data": "Multi-version docs, changelogs, and migration guides for 2–3 frameworks (FastAPI/Pydantic, LangChain, or Flutter/Dart); manually verified version-specific questions (to be curated).",
        "contribution": "A training-free retrieval method with traceable versions and measured trade-offs between update cost and answer correctness.",
        "questions": [
            "How often do dense RAG and unversioned GraphRAG mix releases?",
            "Do version constraints reduce incorrect API usage?",
            "Can incremental updates remove stale facts more cheaply than rebuilding?",
        ],
        "feasibility": "No model training; needs local Neo4j/vector indexing, documentation curation, and query engineering.",
    },
    {
        "title": "Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance",
        "domains": "Computer Vision · Image Processing · Digital Forensics",
        "problem": "Visual detectors, watermarks, and origin metadata may disagree or disappear; missing evidence does not establish authenticity.",
        "approach": "Test real, AI-generated, and locally AI-edited images under cropping, JPEG/WebP recompression, screenshots, and C2PA provenance-metadata stripping. Log watermark and edit histories. Compare individual signals and majority voting with confidence-aware fusion using conformal prediction or Dempster–Shafer evidence theory; allow an inconclusive result.",
        "data": "<b>SAFE</b> or <b>GenImage</b> subsets; controlled self-generated and edited images.",
        "contribution": "A calibrated evidence-fusion protocol that aims to reduce false accusations and identify each signal's failure thresholds.",
        "questions": [
            "Which sharing transformations cause signals to fail or disagree?",
            "Does conflict-aware fusion outperform single signals and majority voting?",
            "Can abstention isolate uncertainty while retaining verifiable images?",
        ],
        "feasibility": "Use pretrained detectors, open watermarking tools, and controlled test splits; no detector pretraining is required.",
    },
    {
        "title": "Spatial Grounding and Selective Abstention for Medical Visual Question Answering",
        "domains": "Computer Vision · Image Processing · Vision-Language Models · Biomedical Informatics",
        "problem": "Vision-language models (VLMs) may answer medical questions using language patterns instead of relevant image evidence, especially on degraded scans.",
        "approach": "Test contrast normalization or denoising under simulated scanner shifts. Require a supporting image region, then mask or perturb it to check whether the answer changes as expected. Abstain when the calibrated grounding score is insufficient; compare against cautious prompting.",
        "data": "<b>SLAKE</b>; <b>VQA-RAD</b>.",
        "contribution": "A verification procedure linking answers to spatial evidence and measuring unsupported answers, abstention, and degradation robustness.",
        "questions": [
            "How often are correct answers based on irrelevant image regions?",
            "Does region masking reduce unsupported answers more than cautious prompting?",
            "Does contrast normalization preserve grounding reliability under simulated degradation?",
        ],
        "feasibility": "Compact datasets suit single-GPU prompting or lightweight adapters; use spatial annotations where available.",
    },
    {
        "title": "Adaptive Image Preprocessing for Energy-Efficient TinyML Vision",
        "domains": "Computer Vision · Image Processing · TinyML / Embedded Systems · Hardware–Software Co-design",
        "problem": "Low light, blur, and noise reduce microcontroller vision accuracy; always-on preprocessing wastes energy and can harm clean images.",
        "approach": "Use simple rules on image statistics to bypass preprocessing or select integer gamma correction or median filtering before an INT8 model in TFLite Micro. Under controlled lighting, noise, and blur, compare adaptive, fixed, and no preprocessing on accuracy, memory (SRAM), latency, energy, and energy-delay product.",
        "data": "<b>Visual Wake Words</b>; <b>CIFAR-10 / TinyImageNet-C</b>.",
        "contribution": "A hardware-validated preprocessing policy balancing degraded-image accuracy against strict memory, time, and energy budgets.",
        "questions": [
            "Which corruptions most reduce INT8 model accuracy?",
            "Can adaptive routing improve accuracy at lower average latency and energy?",
            "When does preprocessing cost outweigh its accuracy gain?",
        ],
        "feasibility": "Tiny models suit laptop/Colab training; MLPerf Tiny hardware validation requires a microcontroller and power meter.",
    },
    {
        "title": "Region-Level Visual Trust Tracking Against Prompt Injection in Computer-Use Agents",
        "domains": "Cybersecurity · Computer Vision · Multimodal AI / VLMs · Trustworthy Computing",
        "problem": "Malicious instructions inside webpages, emails, or PDFs can redirect screenshot-driven agents toward unauthorized actions.",
        "approach": "Segment screenshots into interface and third-party content regions using layout detection and text recognition (OCR). Assign region trust levels and trace proposed action parameters to their source. Check untrusted instructions against the user's goal; compare region-to-action checks with prompt-only guardrails in a sandbox.",
        "data": "<b>VPI-Bench</b>; <b>MIRAGE</b>.",
        "contribution": "A visual trust-tracking layer that aims to block indirect prompt injection while preserving legitimate task completion.",
        "questions": [
            "Which layouts and injection placements most often redirect agents?",
            "Do region trust boundaries reduce attacks more than prompt-only guardrails?",
            "How much does requiring confirmation reduce legitimate task completion?",
        ],
        "feasibility": "Scope to offline screenshot–action replay and one sandboxed browser controller using local models.",
    },
    {
        "title": "Span-Level Detection of Human-Edited AI Text in Bangla",
        "domains": "NLP · LLMs · Authorship Analysis · Low-Resource Languages",
        "problem": "Whole-document human/AI classifiers miss mixed-authorship Bangla writing and may fail on unfamiliar generators or human edits.",
        "approach": "Create logged examples of human writing, AI text, AI-polished human drafts, and human-edited AI passages. Label token or sentence spans. Compare BanglaBERT/XLM-R sequence labeling and boundary detection with writing-style/perplexity features; hold out an entire generator family for testing.",
        "data": "<b>2026 Bengali Human-and-AI benchmark</b> (4,000 paired texts; Mendeley Data; CC BY 4.0); mixed-span annotated subset (to be extended).",
        "contribution": "A reproducible Bangla span-detection model and benchmark protocol measuring robustness to human editing and unseen generators.",
        "questions": [
            "How accurately can models locate AI-rewritten spans?",
            "How much does performance fall on an unseen generator family?",
            "Which edits—word substitution, clause reordering, or dialect changes—erase signals?",
        ],
        "feasibility": "Low storage needs; fine-tune public encoders on Colab. Human editing and span annotation remain essential work.",
    },
]


def build():
    pdfmetrics.registerFont(TTFont("Arial", "C:/Windows/Fonts/arial.ttf"))
    pdfmetrics.registerFont(TTFont("Arial-Bold", "C:/Windows/Fonts/arialbd.ttf"))
    pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold")
    base = dict(fontName="Arial", fontSize=12, leading=13.8, alignment=TA_LEFT)
    styles = {
        "title": ParagraphStyle("title", **{**base, "fontName": "Arial-Bold"}),
        "domains": ParagraphStyle("domains", **{**base, "fontSize": 9.96}),
        "body": ParagraphStyle("body", **base),
    }
    pdf = canvas.Canvas(str(OUTPUT), pagesize=(612, 792), pageCompression=1)
    pdf.setTitle("Thesis Topics — Concise Edition")
    pdf.setAuthor("FAHMID ALAM")
    pdf.setSubject("Eight proposed thesis topics condensed from thesis_topics.pdf")
    page_heights = []

    def paragraph(text, kind, x, y):
        item = Paragraph(text, styles[kind])
        _, height = item.wrap(540 - x, 720)
        item.drawOn(pdf, x, y - height)
        return y - height

    def bullet(label, value, y):
        pdf.setFont("Arial", 9.96)
        pdf.drawString(90.024, y - 11.1, "•")
        return paragraph(f"<b>{label}:</b> {value}", "body", 108.02, y)

    for pair in range(4):
        y = 722.25
        for index in range(pair * 2, pair * 2 + 2):
            t = TOPICS[index]
            y = paragraph(f"{index + 1}. {t['title']}", "title", 72.024, y)
            y -= 10.2
            y = paragraph(t["domains"], "domains", 72.024, y)
            y -= 10.2
            for label, field in [("Problem", "problem"), ("Approach", "approach"),
                                 ("Data", "data"), ("Possible contribution", "contribution")]:
                y = bullet(label, t[field], y)
            y = bullet("Research questions", "", y)
            for n, question in enumerate(t["questions"], start=1):
                pdf.setFont("Arial", 12)
                pdf.drawString(126.02, y - 11.1, f"{n}.")
                y = paragraph(question, "body", 144.02, y)
            y = bullet("Feasibility", t["feasibility"], y)
            if index % 2 == 0:
                y -= 18
        page_heights.append(round(722.25 - y, 1))
        if y < 71:
            raise ValueError(f"Page {pair + 1} exceeds the original bottom margin: y={y:.1f}")
        pdf.showPage()
    pdf.save()
    print(f"Created {OUTPUT.name}: 4 pages; content heights {page_heights} pt")
    print("Words:", sum(len(re.sub('<[^>]+>', '', str(t)).split()) for t in TOPICS))


if __name__ == "__main__":
    build()
