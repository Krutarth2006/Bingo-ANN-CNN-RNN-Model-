import io
import json
import base64
from datetime import datetime
from PIL import Image as PILImage

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

def generate_visualpulse_pdf_report(analysis_data, target_image_b64=None):
    """
    Generates a professional PDF report containing ALL multimodal pipeline analysis data.
    Returns bytes of the generated PDF file.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    story = []
    styles = getSampleStyleSheet()

    # Color Palette
    BG_DARK = colors.HexColor("#0d1117")
    TEXT_MAIN = colors.HexColor("#f8fafc")
    TEXT_MUTED = colors.HexColor("#94a3b8")
    CYAN_ACCENT = colors.HexColor("#00f2fe")
    PURPLE_ACCENT = colors.HexColor("#a78bfa")
    GREEN_ACCENT = colors.HexColor("#10b981")
    AMBER_ACCENT = colors.HexColor("#f59e0b")
    CARD_BG = colors.HexColor("#161b22")
    BORDER_COLOR = colors.HexColor("#1e293b")

    # Custom Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        textColor=CYAN_ACCENT,
        leading=24
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        textColor=TEXT_MUTED,
        leading=12
    )

    meta_style = ParagraphStyle(
        'MetaText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        textColor=TEXT_MUTED,
        alignment=TA_RIGHT,
        leading=11
    )

    section_hdr_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        textColor=CYAN_ACCENT,
        leading=14,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        textColor=TEXT_MAIN,
        leading=13
    )

    bold_body_style = ParagraphStyle(
        'BoldBodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        textColor=TEXT_MAIN,
        leading=13
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7,
        textColor=CYAN_ACCENT,
        leading=9
    )

    # 1. Header Banner
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_id = "VP-" + datetime.now().strftime("%Y%m%d%H%M%S")

    header_left = Paragraph("VisualPulse <b>AI</b> Diagnostic Report<br/><font color='#94a3b8' size=8>Multimodal Deep Learning & Visual Intelligence Analysis</font>", title_style)
    header_right = Paragraph(f"Report ID: <b>{report_id}</b><br/>Generated: <b>{date_str}</b><br/><font color='#10b981'><b>Status: Complete</b></font>", meta_style)

    header_table = Table([[header_left, header_right]], colWidths=[360, 180])
    header_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
    ]))

    story.append(header_table)
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1.5, color=CYAN_ACCENT, spaceAfter=12))

    cnn = analysis_data.get('cnn_stage', {})
    rnn = analysis_data.get('rnn_stage', {})
    ann = analysis_data.get('ann_stage', {})
    timing = analysis_data.get('pipeline_timing', {})

    # 2. STAGE 1: CNN Visual Object Classification & Detection
    story.append(Paragraph("STAGE 1: CNN Visual Object Classification & Feature Extraction", section_hdr_style))

    cat_name = cnn.get('detected_category', 'Unknown')
    conf_score = cnn.get('confidence_score', 0.0)
    embedding_dim = cnn.get('embedding_dim', 128)
    top_candidates = cnn.get('top_candidates', [])
    multi_objects = cnn.get('multi_objects', [])
    vector_sample = cnn.get('visual_embedding_sample', [])

    candidates_str = ", ".join([f"<b>{c.get('category', c.get('name'))}</b> ({round(c.get('confidence',0)*100, 1)}%)" for c in top_candidates]) or "None"
    multi_obj_str = ", ".join([f"<b>{o.get('category')}</b> ({o.get('confidence')}%)" for o in multi_objects]) or "Single object detected"
    vector_sample_str = ", ".join([str(v) for v in vector_sample[:8]])

    cnn_info_text = f"""
    Primary Detected Category: <font color='#00f2fe'><b>{cat_name}</b></font><br/>
    CNN Confidence Score: <font color='#10b981'><b>{conf_score}%</b></font> | Backbone: MobileNetV2 ({embedding_dim}D Visual Vector)<br/>
    Top Candidate Predictions: {candidates_str}<br/>
    Multi-Object Region Proposals: {multi_obj_str}<br/>
    128D Embedding Sample: <font color='#94a3b8'>[{vector_sample_str}]</font>
    """
    
    # Check if target image / heatmap image can be embedded
    img_flowable = None
    if cnn.get('gradcam_heatmap'):
        try:
            heatmap_b64 = cnn['gradcam_heatmap'].split(',')[-1]
            img_data = base64.b64decode(heatmap_b64)
            img_io = io.BytesIO(img_data)
            img_flowable = Image(img_io, width=150, height=100)
        except Exception:
            img_flowable = None

    cnn_table_data = [[Paragraph(cnn_info_text, body_style), img_flowable if img_flowable else Paragraph("Grad-CAM Heatmap Active", subtitle_style)]]
    cnn_table = Table(cnn_table_data, colWidths=[380, 160])
    cnn_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(cnn_table)
    story.append(Spacer(1, 12))

    # 3. STAGE 2: RNN Sequential Narrative & Context
    story.append(Paragraph("STAGE 2: RNN Sequential Storyteller & Context Synthesis", section_hdr_style))
    summary_text = rnn.get('summary', 'Summary unavailable.')
    full_desc = rnn.get('full_description', '')
    tags_list = rnn.get('tags', [])
    tags_str = " | ".join(tags_list)
    rnn_notes = rnn.get('notes', '')

    rnn_content = f"""
    <b>{summary_text}</b><br/><br/>
    {full_desc}<br/><br/>
    <font color='#a78bfa'><b>Extracted Tags:</b> {tags_str}</font>
    {f"<br/><font color='#94a3b8'><i>Synthesis Note: {rnn_notes}</i></font>" if rnn_notes else ""}
    """
    rnn_table = Table([[Paragraph(rnn_content, body_style)]], colWidths=[540])
    rnn_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CARD_BG),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(rnn_table)
    story.append(Spacer(1, 12))

    # 4. STAGE 3: ANN Product Recommendations & Multi-Store Pricing
    story.append(Paragraph("STAGE 3: Smart Product Similarity & Store Recommender", section_hdr_style))

    direct_matches = ann.get('direct_matches', ann.get('products', []))
    accessories = ann.get('related_accessories', [])

    prod_table_data = [[
        Paragraph("<b>Product Title & Store Comparison</b>", bold_body_style),
        Paragraph("<b>Platform</b>", bold_body_style),
        Paragraph("<b>Match Score</b>", bold_body_style),
        Paragraph("<b>Price</b>", bold_body_style)
    ]]

    all_prods = [(p, False) for p in direct_matches] + [(a, True) for a in accessories]
    for p, is_acc in all_prods[:8]: # Top items
        title = p.get('title', 'Unknown Product')
        acc_label = " <font color='#a78bfa' size=7>(Accessory)</font>" if is_acc else ""
        platform = p.get('platform', 'E-Commerce')
        match_sc = p.get('match_score', 90)
        style_sc = p.get('style_match_score', 88)
        price = p.get('price', '$0.00')

        stores = p.get('stores', [{'name': 'Amazon', 'price': price}, {'name': 'Official Store', 'price': price}])
        store_deals = " | ".join([f"{s['name']}: {s['price']}" for s in stores])

        title_p = Paragraph(f"<b>{title}</b>{acc_label}<br/><font color='#94a3b8' size=7.5>Deals: {store_deals}</font>", body_style)
        platform_p = Paragraph(f"<font color='#38bdf8'>{platform}</font>", body_style)
        match_p = Paragraph(f"<font color='#10b981'><b>{match_sc}%</b></font><br/><font color='#94a3b8' size=7>{style_sc}% Style</font>", body_style)
        price_p = Paragraph(f"<b>{price}</b>", body_style)

        prod_table_data.append([title_p, platform_p, match_p, price_p])

    prod_table = Table(prod_table_data, colWidths=[270, 90, 90, 90])
    prod_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1e293b")),
        ('TEXTCOLOR', (0,0), (-1,0), CYAN_ACCENT),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#334155")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(prod_table)
    story.append(Spacer(1, 12))

    # 5. TECHNICAL APPENDIX: Complete Multimodal Pipeline Structured JSON Response
    story.append(Paragraph("TECHNICAL APPENDIX: Complete Multimodal Pipeline Structured JSON Response", section_hdr_style))
    
    json_lines = json.dumps(analysis_data, indent=2).split('\n')
    # Limit max lines if necessary to prevent oversized PDFs
    if len(json_lines) > 120:
        json_lines = json_lines[:120] + ["  ... [Truncated for PDF display]"]

    json_flowables = []
    for line in json_lines:
        line_escaped = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace(' ', '&nbsp;')
        json_flowables.append(Paragraph(line_escaped, code_style))

    # Wrap in a clean boxed container using KeepTogether on small blocks if needed or flowables list
    story.extend(json_flowables)
    story.append(Spacer(1, 12))

    # 6. Benchmark Footer
    footer_text = f"Neural Pipeline Execution Benchmark: CNN {timing.get('cnn_ms',0)}ms | RNN {timing.get('rnn_ms',0)}ms | ANN {timing.get('ann_ms',0)}ms | Total: <b>{timing.get('total_ms',0)}ms</b> | VisualPulse AI &copy; 2026"
    story.append(Paragraph(footer_text, subtitle_style))

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes

