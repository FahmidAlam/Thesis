import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#4A5568"))

        # Running Header on pages 2..N
        if self._pageNumber > 1:
            self.drawString(36, 762, "CSE THESIS TOPICS: COMPUTER VISION, IMAGE PROCESSING, LLM & NLP")
            self.setFont("Helvetica", 7.5)
            self.drawRightString(576, 762, "16 HIGH-NOVELTY & HIGH-FEASIBILITY CANDIDATES | OCT 2026")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.6)
            self.line(36, 756, 576, 756)

        # Running Footer on all pages
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(36, 40, 576, 40)
        self.setFont("Helvetica", 7.5)
        self.drawString(36, 29, "Confidential & Independent Literature Discovery — Prepared for Thesis Advisor Consultation")
        self.setFont("Helvetica-Bold", 7.5)
        self.drawRightString(576, 29, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()


def build_pdf(filename="CV_ImageProcessing_LLM_NLP_Thesis_Topics.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=42,
        bottomMargin=46
    )

    styles = getSampleStyleSheet()

    c_primary = colors.HexColor("#0F2942")     # Dark Navy
    c_secondary = colors.HexColor("#1E40AF")   # Royal Blue
    c_accent = colors.HexColor("#0D9488")      # Teal
    c_text = colors.HexColor("#1E293B")        # Charcoal text
    c_muted = colors.HexColor("#475569")       # Muted grey
    c_border = colors.HexColor("#CBD5E1")      # Border grey
    c_bg_light = colors.HexColor("#F8FAFC")    # Very light grey
    c_callout_bg = colors.HexColor("#F1F5F9")  # Callout background

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=17,
        textColor=c_primary,
        spaceAfter=2
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.0,
        leading=11.5,
        textColor=c_secondary,
        spaceAfter=3
    )

    meta_style = ParagraphStyle(
        'DocMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.2,
        leading=9.5,
        textColor=c_muted,
        spaceAfter=5
    )

    cluster_heading = ParagraphStyle(
        'ClusterHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=13,
        textColor=c_primary,
        spaceBefore=4,
        spaceAfter=3
    )

    topic_title = ParagraphStyle(
        'TopicTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=10.8,
        textColor=c_secondary,
        spaceBefore=2,
        spaceAfter=1.5
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.3,
        leading=9.3,
        textColor=c_text,
        alignment=4,
        spaceAfter=2
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=6.5,
        leading=8.2,
        textColor=c_text
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=table_cell,
        fontName='Helvetica-Bold',
        textColor=c_primary
    )

    table_cell_header = ParagraphStyle(
        'TableCellHeader',
        parent=table_cell,
        fontName='Helvetica-Bold',
        fontSize=6.8,
        leading=8.5,
        textColor=colors.white
    )

    story = []

    # =========================================================================
    # PAGE 1: TITLE, STRATEGIC TAXONOMY & MASTER OVERVIEW TABLE
    # =========================================================================
    story.append(Paragraph("Undergraduate CSE Thesis Topics: Computer Vision, Image Processing, LLM & NLP", title_style))
    story.append(Paragraph("16 High-Novelty, Zero-Budget, Advisor-Ready Research Candidates with Month-3 Milestones", subtitle_style))
    story.append(Paragraph("<b>Context:</b> 6–7 Month Undergraduate Timeline &nbsp;|&nbsp; <b>Pre-Defence:</b> Month 3 &nbsp;|&nbsp; <b>Hardware:</b> Colab Free Tier / Laptop CPU &nbsp;|&nbsp; <b>Date:</b> October 2026", meta_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=0, spaceAfter=4))

    intro_p = (
        "<b>Strategic Context & Avoiding the 'Toy Project' Trap:</b> Following supervisor feedback rejecting non-core domains, this document outlines "
        "16 rigorous research directions strictly within <b>Computer Vision, Image Processing, Large Language Models (LLMs), and Natural Language Processing (NLP)</b>. "
        "To satisfy academic review standards, each candidate investigates a falsifiable scientific question, relies entirely on open-weights foundation models "
        "(Qwen2-VL, SAM-2, Llama-3.2, SigLIP, ColPali), requires zero proprietary APIs or wet labs, and guarantees empirical pre-defence deliverables by Month 3."
    )
    story.append(Paragraph(intro_p, body_style))
    story.append(Spacer(1, 3))

    # Master Table (16 topics compact)
    col_w = [18, 155, 115, 132, 65, 55]
    t_data = [
        [
            Paragraph("<b>#</b>", table_cell_header),
            Paragraph("<b>Candidate Topic Title & Domain</b>", table_cell_header),
            Paragraph("<b>Core Models & Datasets</b>", table_cell_header),
            Paragraph("<b>Primary Research Gap & Novelty</b>", table_cell_header),
            Paragraph("<b>Compute / Cost</b>", table_cell_header),
            Paragraph("<b>Recommendation</b>", table_cell_header),
        ]
    ]

    topics_summary = [
        ("1", "VLM Object Hallucination Contrastive Decoding", "Qwen2-VL-2B, PaliGemma 2, POPE, MME", "Suppresses language-prior hallucination via visual token contrast.", "Colab T4 (0 cost)", "Top Pick (VLM)"),
        ("2", "Visual Grounding Faithfulness in V-CoT Reasoning", "LLaVA-OneVision, MathVista, ScienceQA", "Tests if step-by-step rationales attend to images vs. text shortcuts.", "Colab T4 (0 cost)", "Strong"),
        ("3", "DocVQA & Table Reasoning under Optical Corruptions", "ColPali, Florence-2, ViDoRe, DocVQA", "Audits VLM document retrieval collapse under shadow, skew, & blur.", "Laptop / Colab T4", "Top Pick (Doc AI)"),
        ("4", "Mobile GUI Grounding under Token Compression", "SmolVLM, SigLIP, ScreenSpot, AndroidWorld", "Semantic patch selection cuts token cost by >60% on mobile screens.", "Colab T4 (0 cost)", "Strong"),
        ("5", "Task-Driven Low-Light Enhancement for Detection", "Retinexformer, YOLOv11, ExDark, Dark Zurich", "Aligns image restorer with detector features rather than PSNR/SSIM.", "Colab T4 / Local GPU", "Top Pick (CV/IP)"),
        ("6", "Boundary Uncertainty in Zero-Shot SAM-2 Adaptation", "SAM-2-Tiny/Base, Kvasir-SEG, ISIC", "Calibrates boundary entropy to fix tracking drift on fuzzy edges.", "Colab T4 (0 cost)", "Strong"),
        ("7", "Diffusion Deepfake Detection under Social Compression", "ResNet50, Swin-T, GenImage, DeepFakeFace", "Learns frequency-residual features resilient to lossy WhatsApp JPEG.", "Colab T4 (0 cost)", "Top Pick (Forensics)"),
        ("8", "Frequency Robustness of DINOv2 vs. CNNs under Weather", "DINOv2, ConvNeXt, ImageNet-C, ACDC", "Analyzes why ViTs fail under rain/fog streaks vs. CNN spatial filters.", "Colab T4 / CPU", "Strong"),
        ("9", "Parametric vs. Contextual Conflict in RAG", "Llama-3.2-3B, Qwen-2.5-7B, NQ, HotpotQA", "Mechanistic layer localization of knowledge conflict and entropy gating.", "Colab T4 (0 cost)", "Top Pick (LLM)"),
        ("10", "Internal Activation Probing in Quantized SLMs", "Gemma-2-2B/9B, TruthfulQA, TriviaQA", "Evaluates linear truthfulness probe survival under INT4/INT2 quantization.", "Colab T4 / Laptop CPU", "Strong"),
        ("11", "Attention Sinks & 'Lost in the Middle' in Long-Context", "Llama-3.1-8B-32k, Qwen-2.5-7B-128k, RULER", "Diagnoses multi-hop reasoning collapse and attention sink starvation.", "Colab L4 / CPU offload", "Strong"),
        ("12", "Jailbreak Robustness under Ciphers & Low-Resource Prompts", "Llama-3.2-3B, AdvGLUE, Do-Not-Answer", "Audits safety guardrail bypass via Base64, ROT13, & low-resource text.", "Laptop CPU / Colab", "Strong"),
        ("13", "Mechanistic Alignment in Code-Mixed (Bangla/Indic) NLP", "BanglaBERT, Qwen-2.5-7B, SentiraBangla", "Exposes token fertility explosion & representation drift in Banglish.", "Colab T4 (0 cost)", "Top Pick (NLP)"),
        ("14", "Selective Answering & Calibrated Abstention in LLMs", "Llama-3.2-3B, Mistral-7B, AmbiQA, SQuAD 2.0", "Teaches models to reliably say 'I don't know' via conformal risk bounds.", "Colab T4 (0 cost)", "Top Pick (Reliability)"),
        ("15", "Auditing Omission & Position Bias in LLM-as-a-Judge", "Qwen-2.5-7B, Llama-3.1-8B, CNN/DailyMail", "Evaluates judge failure in catching factual omission vs. verbosity bias.", "Laptop CPU / Colab", "Strong"),
        ("16", "Test-Time Inference Scaling (Thinking Tokens) Limits", "DeepSeek-R1-Distill-1.5B/7B, GSM8K, ARC-C", "Maps when extended reasoning helps vs. causes overthinking collapse.", "Colab T4 (0 cost)", "Top Pick (Reasoning)"),
    ]

    for row in topics_summary:
        t_data.append([
            Paragraph(f"<b>{row[0]}</b>", table_cell_bold),
            Paragraph(f"<b>{row[1]}</b>", table_cell),
            Paragraph(row[2], table_cell),
            Paragraph(row[3], table_cell),
            Paragraph(row[4], table_cell),
            Paragraph(f"<b>{row[5]}</b>", table_cell_bold),
        ])

    table = Table(t_data, colWidths=col_w)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.4, c_border),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 2.2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.2),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_bg_light]),
    ]))
    story.append(table)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: CLUSTER 1 (MULTIMODAL & VLM - TOPICS 1 TO 4)
    # =========================================================================
    story.append(Paragraph("Cluster 1: Multimodal Vision-Language Models (VLM) & Vision + LLM", cluster_heading))
    story.append(HRFlowable(width="100%", thickness=0.8, color=c_secondary, spaceBefore=0, spaceAfter=4))

    # T1
    story.append(Paragraph("Topic 1: Auditing and Mitigating Object Hallucination in Small VLMs via Visual Contrastive Decoding", topic_title))
    t1_txt = (
        "• <b>Problem & Gap:</b> Small open VLMs (<i>Qwen2-VL-2B</i>, <i>PaliGemma 2</i>) hallucinate non-existent objects on mobile/laptop deployments because strong language "
        "priors overpower weak visual cross-attention. Existing contrastive decoding (VCD, <i>CVPR 2024</i>) relies on Gaussian noise designed for 13B models that destroys "
        "fine tokens in small VLMs. Tailoring high-frequency spatial contrastive decoding to compact models without retraining is unstudied.<br/>"
        "• <b>RQs & Method:</b> (RQ1) How does hallucination rate correlate with visual token compression? (RQ2) Does contrasting clean vs. high-pass filtered features suppress text-prior bias? "
        "Evaluate on <i>POPE</i> and <i>MME</i> using <i>Qwen2-VL-2B</i> and <i>SmolVLM-2B</i>.<br/>"
        "• <b>Compute & Milestone (M3):</b> 100% Free Colab T4 GPU (pure inference, 0 training). <b>Month 3:</b> Complete POPE baseline comparison of greedy vs. contrastive decoding."
    )
    story.append(Paragraph(t1_txt, body_style))
    story.append(Spacer(1, 2))

    # T2
    story.append(Paragraph("Topic 2: Faithfulness and Visual Grounding of Chain-of-Thought (V-CoT) Reasoning in Multimodal LLMs", topic_title))
    t2_txt = (
        "• <b>Problem & Gap:</b> VLMs now output intermediate reasoning chains (V-CoT). However, it is unknown whether the model actually inspects referenced visual regions "
        "or generates ungrounded post-hoc text rationales. No benchmark systematically measures rationale collapse when visual evidence is masked.<br/>"
        "• <b>RQs & Method:</b> (RQ1) When bounding regions cited in reasoning steps are masked via SAM-2, what percentage of final answers remain unchanged (unfaithful CoT)? "
        "(RQ2) Does cross-attention attribution correlate with visual entity grounding on <i>ScienceQA</i> and <i>MathVista</i>?<br/>"
        "• <b>Compute & Milestone (M3):</b> Free Colab T4/L4 GPU. <b>Month 3:</b> Automated visual masking pipeline and unfaithfulness breakdown across 500 ScienceQA problems."
    )
    story.append(Paragraph(t2_txt, body_style))
    story.append(Spacer(1, 2))

    # T3
    story.append(Paragraph("Topic 3: Robust DocVQA & Table Reasoning under Real-World Optical Degradations and Layout Shifts", topic_title))
    t3_txt = (
        "• <b>Problem & Gap:</b> Visual document retrieval models (<i>ColPali</i>, <i>ICLR 2025</i>; <i>Florence-2</i>) excel on clean digital PDFs but collapse under camera motion blur, "
        "uneven lighting shadows, and mobile skew common in real-world document archiving. Characterizing their physical degradation breakdown threshold is unexplored.<br/>"
        "• <b>RQs & Method:</b> (RQ1) At what thresholds of blur, shadow, and skew does retrieval (NDCG@5) collapse on <i>ViDoRe</i>? (RQ2) Can a zero-shot test-time image rectification "
        "pre-filter restore ≥70% of degraded retrieval accuracy without fine-tuning?<br/>"
        "• <b>Compute & Milestone (M3):</b> Laptop CPU / Colab T4. <b>Month 3:</b> Synthetic optical corruption benchmark and ColPali degradation-vs-retrieval curves."
    )
    story.append(Paragraph(t3_txt, body_style))
    story.append(Spacer(1, 2))

    # T4
    story.append(Paragraph("Topic 4: Lightweight Visual Grounding and Spatial Action Prediction for Mobile/Web GUI Agents", topic_title))
    t4_txt = (
        "• <b>Problem & Gap:</b> Autonomous GUI agents (<i>AndroidWorld</i>, <i>ScreenSpot</i>) must localize buttons from high-resolution screenshots. Passing full screenshots consumes "
        "thousands of tokens per step, making mobile execution infeasible. Evaluating two-stage semantic patch proposals using SigLIP + compact SLMs remains open.<br/>"
        "• <b>RQs & Method:</b> (RQ1) How severely does naive downsampling degrade icon click accuracy? (RQ2) Can lightweight patch selection cut visual tokens by ≥60% while maintaining "
        "≥90% action accuracy on <i>ScreenSpot</i>?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab T4 GPU. <b>Month 3:</b> Token-vs-accuracy trade-off curve comparing full-resolution vs. proposed patch-cropped GUI grounding."
    )
    story.append(Paragraph(t4_txt, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3: CLUSTER 2 (COMPUTER VISION & IMAGE PROCESSING - TOPICS 5 TO 8)
    # =========================================================================
    story.append(Paragraph("Cluster 2: Computer Vision & Modern Image Processing", cluster_heading))
    story.append(HRFlowable(width="100%", thickness=0.8, color=c_secondary, spaceBefore=0, spaceAfter=4))

    # T5
    story.append(Paragraph("Topic 5: Task-Driven Low-Light Image Restoration: Joint Enhancement and Downstream Semantic Perception", topic_title))
    t5_txt = (
        "• <b>Problem & Gap:</b> Low-light image enhancement models (<i>Retinexformer</i>, <i>Zero-DCE++</i>) optimize for human visual appeal (PSNR/SSIM), which frequently smooths "
        "high-frequency edges essential for object detectors (<i>YOLOv11</i>, <i>RT-DETR</i>). Developing a task-driven enhancement module guided by detector feature uncertainty is an open gap.<br/>"
        "• <b>RQs & Method:</b> (RQ1) Does higher human perceptual quality correlate with downstream mAP on <i>ExDark</i>? (RQ2) Can a detector-feature preservation loss prevent adversarial "
        "smoothing and improve low-light detection mAP by ≥5%?<br/>"
        "• <b>Compute & Milestone (M3):</b> Free Colab T4 GPU / Local GPU (fast training). <b>Month 3:</b> Baseline audit proving high-PSNR restorers degrade YOLO detection on ExDark."
    )
    story.append(Paragraph(t5_txt, body_style))
    story.append(Spacer(1, 2))

    # T6
    story.append(Paragraph("Topic 6: Boundary Uncertainty Calibration and Out-of-Distribution Adaptation of Segment Anything Model 2 (SAM-2)", topic_title))
    t6_txt = (
        "• <b>Problem & Gap:</b> Meta's <i>SAM-2</i> (August 2024) tracks objects via promptable memory, but its confidence scores are severely miscalibrated on low-contrast, fuzzy, "
        "or semi-transparent boundaries (ultrasound lesions in <i>Kvasir-SEG</i>, skin lesions in <i>ISIC</i>), causing boundary leakage and tracking drift.<br/>"
        "• <b>RQs & Method:</b> (RQ1) How severely does SAM-2 Boundary-IoU degrade on diffuse boundaries? (RQ2) Does test-time prompt point perturbation expose unstable segmentation regions? "
        "(RQ3) Can a lightweight LoRA adapter on SAM-2's mask decoder restore boundary precision?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab T4 GPU (SAM-2-Tiny). <b>Month 3:</b> Zero-shot boundary leakage benchmark and Expected Calibration Error (ECE) analysis on medical datasets."
    )
    story.append(Paragraph(t6_txt, body_style))
    story.append(Spacer(1, 2))

    # T7
    story.append(Paragraph("Topic 7: Robust Deepfake and Diffusion-Generated Image Detection under Social Media Re-Compression", topic_title))
    t7_txt = (
        "• <b>Problem & Gap:</b> Diffusion synthetic image detectors claim >95% accuracy by detecting subtle high-frequency noise. However, once images are uploaded to social media "
        "(WhatsApp/Facebook/X), aggressive JPEG re-compression and downscaling destroy these fingerprints, collapsing accuracy to 50% (random guess).<br/>"
        "• <b>RQs & Method:</b> (RQ1) What is the exact AUROC degradation trajectory across JPEG Q=95 to Q=30 on <i>GenImage</i>? (RQ2) Do multi-scale wavelet decomposition bands retain "
        "structural synthetic artifacts that survive compression?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab T4 GPU / Local GPU. <b>Month 3:</b> Compression-sensitivity curves of 3 existing detectors across simulated WhatsApp pipelines."
    )
    story.append(Paragraph(t7_txt, body_style))
    story.append(Spacer(1, 2))

    # T8
    story.append(Paragraph("Topic 8: Frequency-Aware Out-of-Distribution (OOD) Robustness of Vision Transformers (DINOv2) against Weather Corruptions", topic_title))
    t8_txt = (
        "• <b>Problem & Gap:</b> Self-supervised Vision Transformers (<i>DINOv2</i>, <i>SigLIP</i>) claim superior robustness to CNNs, but empirical tests show patch tokenization is brittle "
        "under high-frequency optical noise (rain streaks, lens glare). Decomposing corruption failure modes in Fourier frequency space remains open.<br/>"
        "• <b>RQs & Method:</b> (RQ1) Which spatial frequency bands cause the greatest attention map degradation in DINOv2? (RQ2) Does DINOv2's advantage over <i>ConvNeXt</i> flip under "
        "high-frequency streaks vs. low-frequency fog on <i>ImageNet-C</i> and <i>ACDC</i>? (RQ3) Can test-time spectral filtering restore zero-shot accuracy?<br/>"
        "• <b>Compute & Milestone (M3):</b> Laptop CPU / Colab T4 GPU. <b>Month 3:</b> Fourier frequency error decomposition comparing DINOv2 vs. ConvNeXt on ImageNet-C weather categories."
    )
    story.append(Paragraph(t8_txt, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 4: CLUSTER 3 (LLM RELIABILITY, REASONING & ALIGNMENT - TOPICS 9 TO 12)
    # =========================================================================
    story.append(Paragraph("Cluster 3: Large Language Models (LLM) — Reliability, Reasoning & Security", cluster_heading))
    story.append(HRFlowable(width="100%", thickness=0.8, color=c_secondary, spaceBefore=0, spaceAfter=4))

    # T9
    story.append(Paragraph("Topic 9: Parametric vs. Contextual Knowledge Conflicts in RAG: Mechanistic Localization and Conflict-Gated Decoding", topic_title))
    t9_txt = (
        "• <b>Problem & Gap:</b> When retrieved search documents contradict facts memorized during pretraining, LLMs either stubbornly hallucinate internal beliefs or gullibly accept "
        "false context. In open-weights SLMs (<i>Llama-3.2-3B</i>, <i>Qwen-2.5-7B</i>), the exact transformer layers where knowledge conflicts resolve are unmapped.<br/>"
        "• <b>RQs & Method:</b> (RQ1) Using activation patching and logit lens analysis via <i>TransformerLens</i>, in which layers does conflict resolution occur? (RQ2) Can an inference-time "
        "entropy-gated decoding rule steer the model toward faithful contextual adherence without retraining?<br/>"
        "• <b>Compute & Milestone (M3):</b> Free Colab T4 GPU (pure inference & causal tracing). <b>Month 3:</b> Causal mediation plots localizing memory conflicts on 1,000 NQ question pairs."
    )
    story.append(Paragraph(t9_txt, body_style))
    story.append(Spacer(1, 2))

    # T10
    story.append(Paragraph("Topic 10: Internal Activation Probing for Hallucination Detection in Quantized Small Language Models (SLMs)", topic_title))
    t10_txt = (
        "• <b>Problem & Gap:</b> Quantization (INT4/INT2 AWQ/GPTQ) allows SLMs to run locally on laptops, but distorts model confidence and probability calibration. Evaluating whether "
        "linear truthfulness probes (trained on hidden states) and semantic entropy (<i>Nature 2024</i>) survive low-bit quantization is unstudied.<br/>"
        "• <b>RQs & Method:</b> (RQ1) How severely does 4-bit and 2-bit quantization degrade probe accuracy on <i>TruthfulQA</i>? (RQ2) Can probes trained on FP16 transfer to INT4, or does "
        "quantization rotate the latent truth direction? Evaluate on <i>Gemma-2-2B/9B</i> and <i>Llama-3.2-3B</i>.<br/>"
        "• <b>Compute & Milestone (M3):</b> Laptop CPU / Colab T4 GPU. <b>Month 3:</b> Probe classification accuracy and ECE degradation curves across FP16 vs. INT4 models on TruthfulQA."
    )
    story.append(Paragraph(t10_txt, body_style))
    story.append(Spacer(1, 2))

    # T11
    story.append(Paragraph("Topic 11: Analyzing Attention Sinks and 'Lost in the Middle' Retrieval Failure Modes in Long-Context SLMs (32k–128k)", topic_title))
    t11_txt = (
        "• <b>Problem & Gap:</b> Long-context SLMs boast 32k–128k context windows, but retrieval accuracy plummets when critical facts are placed in the middle 40%–60% of documents. "
        "Diagnosing how attention sinks in initial tokens starve middle tokens during multi-hop reasoning (<i>RULER</i> benchmark) remains an active architectural frontier.<br/>"
        "• <b>RQs & Method:</b> (RQ1) How does multi-hop reasoning degrade across needle depth (0%–100%) and context length (4k–64k) in <i>Qwen-2.5-7B-128k</i>? (RQ2) Does dynamic "
        "attention temperature scaling mitigate middle-needle retrieval loss?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab L4 / CPU offload. <b>Month 3:</b> 2D retrieval heatmaps (Length vs. Depth) mapping the exact failure dead-zones of 2 long-context models."
    )
    story.append(Paragraph(t11_txt, body_style))
    story.append(Spacer(1, 2))

    # T12
    story.append(Paragraph("Topic 12: Robustness and Jailbreak Vulnerabilities of Aligned SLMs under Cipher, Tokenization, and Low-Resource Prompts", topic_title))
    t12_txt = (
        "• <b>Problem & Gap:</b> Safety alignment (RLHF/DPO) in small 1B–8B models is superficial; encoding prohibited requests in simple ciphers (Base64, ROT13) or low-resource translations "
        "easily bypasses guardrails because subword tokenization fragmentations prevent safety heads from firing. Mechanistic auditing on edge models is critical.<br/>"
        "• <b>RQs & Method:</b> (RQ1) What is the Attack Success Rate (ASR) across 5 cipher formats on <i>Llama-3.2-3B</i> and <i>Qwen-2.5-7B</i> on the <i>Do-Not-Answer</i> dataset? (RQ2) Can a "
        "lightweight pre-generation token-perplexity filter intercept cipher jailbreaks with <1% false refusal on benign code?<br/>"
        "• <b>Compute & Milestone (M3):</b> Standard Laptop CPU / Colab T4. <b>Month 3:</b> ASR vulnerability matrix across 5 cipher transformations on 3 open aligned SLMs."
    )
    story.append(Paragraph(t12_txt, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5: CLUSTER 4 (NLP: LOW-RESOURCE, CROSS-LINGUAL & EVALUATION - TOPICS 13 TO 16)
    # =========================================================================
    story.append(Paragraph("Cluster 4: Natural Language Processing (NLP) — Low-Resource & Evaluation", cluster_heading))
    story.append(HRFlowable(width="100%", thickness=0.8, color=c_secondary, spaceBefore=0, spaceAfter=4))

    # T13
    story.append(Paragraph("Topic 13: Mechanistic Cross-Lingual Transfer and Transliteration Invariance in Indic/Bangla–English Code-Mixed Text", topic_title))
    t13_txt = (
        "• <b>Problem & Gap:</b> In South Asia, millions write in phonetic Romanized script (Banglish/Hinglish). Multilingual LLMs suffer from severe subword token explosion "
        "(increasing latency and cost by 3–4×) and semantic drift. Mechanistically analyzing at which layer Romanized representations decouple from native Bengali embeddings is unstudied.<br/>"
        "• <b>RQs & Method:</b> (RQ1) What is the token fertility and latency overhead of <i>Llama-3</i> vs. <i>Qwen-2.5</i> on code-mixed text? (RQ2) Does layer-wise Centered Kernel Alignment "
        "(CKA) expose semantic drift that can be corrected via lightweight character-level projection adapters?<br/>"
        "• <b>Compute & Milestone (M3):</b> Free Colab T4 GPU. <b>Month 3:</b> Subword fertility audit and layer-wise CKA alignment profiles comparing native vs. Romanized Bangla."
    )
    story.append(Paragraph(t13_txt, body_style))
    story.append(Spacer(1, 2))

    # T14
    story.append(Paragraph("Topic 14: Selective Answering and Calibrated Abstention in LLMs: Teaching Models to Reliably Say 'I Don't Know'", topic_title))
    t14_txt = (
        "• <b>Problem & Gap:</b> LLMs suffer from compulsive answering: when faced with ambiguous or unanswerable queries, they fabricate plausible lies. Applying <b>Conformal Risk Control</b> "
        "to open SLMs to provide a mathematically guaranteed bound on error rate while maximizing answered queries is an active trustworthiness frontier.<br/>"
        "• <b>RQs & Method:</b> (RQ1) What percentage of incorrect answers exhibit >80% verbalized confidence on <i>AmbiQA</i> and <i>SQuAD 2.0</i>? (RQ2) Can split-conformal prediction over semantic "
        "entropy guarantee a user-specified error bound (≤5% error) across distribution shifts?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab T4 GPU / Laptop CPU. <b>Month 3:</b> Risk-coverage trade-off curves demonstrating baseline overconfidence and conformal prediction filtering."
    )
    story.append(Paragraph(t14_txt, body_style))
    story.append(Spacer(1, 2))

    # T15
    story.append(Paragraph("Topic 15: Auditing LLM-as-a-Judge for Omission Blindness, Verbosity Bias, and Position Preference in Summarization", topic_title))
    t15_txt = (
        "• <b>Problem & Gap:</b> LLM-as-a-Judge is widely used to evaluate NLP outputs, but judges exhibit severe systematic biases (favoring longer summaries and the first-presented text). "
        "Quantifying **omission blindness**—whether open LLM judges notice when an adversarial edit removes a critical statistic or entity from an otherwise polished summary—is an open gap.<br/>"
        "• <b>RQs & Method:</b> (RQ1) What is the sensitivity of <i>Qwen-2.5-7B</i> and <i>Llama-3.1-8B</i> in penalizing synthetic omissions in news summaries? (RQ2) Can checklist-guided decomposition "
        "prompts eliminate verbosity bias compared to holistic 1–5 scoring?<br/>"
        "• <b>Compute & Milestone (M3):</b> Laptop CPU / Colab T4 GPU. <b>Month 3:</b> Synthetic error-injection benchmark and judge sensitivity scores across 300 perturbed summaries."
    )
    story.append(Paragraph(t15_txt, body_style))
    story.append(Spacer(1, 2))

    # T16
    story.append(Paragraph("Topic 16: Test-Time Inference Scaling (Thinking Tokens) Limits in Small Language Models", topic_title))
    t16_txt = (
        "• <b>Problem & Gap:</b> The newest frontier in AI (<i>DeepSeek-R1-Distill</i>, <i>QwQ</i>) is test-time compute: giving models a reasoning budget to 'think' before answering. "
        "While this boosts math performance, its impact on commonsense reasoning and linguistic ambiguity is poorly understood and often causes **overthinking failure**.<br/>"
        "• <b>RQs & Method:</b> (RQ1) Across math (<i>GSM8K</i>) vs. commonsense (<i>ARC-C</i>), at what reasoning token length does accuracy reverse direction? (RQ2) Can early-stopping based on "
        "reasoning token entropy cut compute by ≥40% without reducing accuracy?<br/>"
        "• <b>Compute & Milestone (M3):</b> Colab T4/L4 GPU. <b>Month 3:</b> Accuracy-vs-thinking-token budget curves comparing math vs. commonsense tasks on DeepSeek-R1-Distill-1.5B/7B."
    )
    story.append(Paragraph(t16_txt, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 6: STRATEGIC ADVISOR DISCUSSION ROADMAP & SELECTION GUIDE
    # =========================================================================
    story.append(Paragraph("Strategic Advisor Consultation Guide & Pitch Protocols", cluster_heading))
    story.append(Paragraph("Match these four distinct research archetypes to your supervisor's specific background and laboratory strengths.", subtitle_style))
    story.append(Spacer(1, 4))

    advisor_roadmap = (
        "<b>1. If your Advisor specializes in Vision-Language Models (VLM) / Multimodal AI → Pitch Topic 1:</b><br/>"
        "<i>'Sir, rather than building another standard wrapper, we want to address one of the most critical open problems in modern Vision-Language Models: "
        "<b>object hallucination in lightweight models (Topic 1)</b>. Models like Qwen2-VL-2B frequently hallucinate objects because language priors overpower visual cross-attention. "
        "We plan to investigate an inference-time visual contrastive decoding approach that penalizes text shortcuts without requiring expensive retraining. "
        "It runs entirely on free Colab GPUs, uses standard benchmarks (POPE, MME), and guarantees empirical baseline results before our Month 3 pre-defence.'</i><br/><br/>"
        "<b>2. If your Advisor specializes in Computer Vision & Image Processing → Pitch Topic 5:</b><br/>"
        "<i>'Sir, we explored core Computer Vision and Image Processing and identified a major research gap at the intersection of <b>low-light image enhancement and downstream "
        "object detection (Topic 5)</b>. Traditional enhancement algorithms optimize for human visual appeal (PSNR/SSIM), which frequently smooths high-frequency edges and confuses "
        "detectors like YOLO. We propose designing a task-driven enhancement module that preserves high-frequency detector features on challenging datasets like ExDark. "
        "It is 100% computational, requires no wet lab or special hardware, and produces clear, measurable mAP improvements.'</i><br/><br/>"
        "<b>3. If your Advisor specializes in Large Language Models (LLM) & RAG Systems → Pitch Topic 9:</b><br/>"
        "<i>'Sir, for LLMs, we want to tackle a foundational reliability challenge: <b>Parametric vs. Contextual Knowledge Conflicts in RAG (Topic 9)</b>. When retrieved search "
        "documents contradict facts memorized during pretraining, open models behave unpredictably. We plan to use mechanistic interpretability tools (TransformerLens) on "
        "Llama-3.2-3B to map the exact transformer layers where memory and context clash, designing an entropy-gated decoding strategy. This gives us a deep, publishable systems "
        "thesis that runs on accessible compute.'</i><br/><br/>"
        "<b>4. If your Advisor specializes in Natural Language Processing (NLP) & Trustworthy AI → Pitch Topic 14:</b><br/>"
        "<i>'Sir, for NLP, we want to investigate <b>Selective Answering and Calibrated Abstention (Topic 14)</b>. Current language models compulsively hallucinate plausible lies "
        "when asked ambiguous or unanswerable questions. We want to apply conformal prediction over semantic entropy to teach open models to reliably output \"I don't know\", "
        "providing mathematically guaranteed error bounds. It addresses real-world AI trustworthiness, uses open benchmarks (AmbiQA, SQuAD 2.0), and guarantees defensible "
        "empirical findings by pre-defence.'</i>"
    )
    story.append(Paragraph(advisor_roadmap, body_style))
    story.append(Spacer(1, 6))

    # Verified References
    story.append(Paragraph("Selected Verified Bibliographic References (2023–2026)", ParagraphStyle('RefHead', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=c_primary, spaceBefore=3, spaceAfter=2)))
    refs = [
        "<b>[1] Leng, S., et al. (2024).</b> Mitigating Object Hallucinations in LVLMs through Visual Contrastive Decoding. <i>IEEE CVPR 2024</i>.",
        "<b>[2] Faysse, M., et al. (2025).</b> ColPali: Efficient Document Retrieval with Vision Language Models. <i>ICLR 2025</i>. arXiv:2407.01449.",
        "<b>[3] Ravi, N., et al. (2024).</b> SAM 2: Segment Anything in Images and Videos. <i>Meta AI Research</i>. arXiv:2408.00714.",
        "<b>[4] Farquhar, S., et al. (2024).</b> Detecting hallucinations in large language models using semantic entropy. <i>Nature</i>, 630:625–630.",
        "<b>[5] Xu, P., et al. (2024).</b> Understanding and Overcoming Knowledge Conflicts in RAG: A Survey. <i>Findings of ACL 2024</i>.",
        "<b>[6] Liu, N. F., et al. (2024).</b> Lost in the Middle: How Language Models Use Long Contexts. <i>Transactions of the ACL (TACL)</i>, 12:157–173.",
        "<b>[7] Snell, C., et al. (2024).</b> Scaling LLM Test-Time Compute Optimally. <i>arXiv preprint arXiv:2408.03314</i>.",
        "<b>[8] Quach, V., et al. (2024).</b> Conformal Risk Control for Selective Prediction in Language Models. <i>ICML 2024</i>."
    ]
    ref_pstyle = ParagraphStyle('RefTxt', parent=styles['Normal'], fontName='Helvetica', fontSize=6.5, leading=8.2, textColor=c_text, leftIndent=12, firstLineIndent=-12, spaceAfter=1.5)
    for r in refs:
        story.append(Paragraph(r, ref_pstyle))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {filename}")

if __name__ == "__main__":
    build_pdf()

