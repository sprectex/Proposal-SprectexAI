from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                  TableStyle, HRFlowable, PageBreak, Image)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import Flowable
from reportlab.lib.colors import HexColor
from PIL import Image as PILImage
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUTPUT = os.path.join(_SCRIPT_DIR, "Sprectex_AI_Chicken_Farm_Video_Analytics_Proposal.pdf")

# ── Brand Colors (red & black) ─────────────────────────────────────────────────
BLACK       = HexColor('#0A0A0A')
CHARCOAL    = HexColor('#141414')
DARK_GRAY   = HexColor('#1E1E1E')
MID_GRAY    = HexColor('#555555')
LIGHT_GRAY  = HexColor('#F2F2F2')
RED_TINT    = HexColor('#FBEAEE')
DARK_RED    = HexColor('#7A0019')
CRIMSON     = HexColor('#B8002E')
BRIGHT_RED  = HexColor('#D4003A')
WHITE       = colors.white
TEXT_DARK   = HexColor('#1A1A1A')

PAGE_W, PAGE_H = A4

# ── Page backgrounds (drawn before content) ───────────────────────────────────
def draw_cover_background(c, doc):
    c.saveState()
    c.setFillColor(BLACK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    c.setFillColor(DARK_RED)
    c.rect(0, PAGE_H - 14 * mm, PAGE_W, 14 * mm, fill=1, stroke=0)
    c.setFillColor(BLACK)
    c.rect(0, PAGE_H - 16 * mm, PAGE_W, 2 * mm, fill=1, stroke=0)

    c.setFillColor(DARK_RED)
    c.rect(0, 0, PAGE_W, 5 * mm, fill=1, stroke=0)

    c.setStrokeColor(CRIMSON)
    c.setLineWidth(1.2)
    c.line(20 * mm, PAGE_H * 0.38, PAGE_W - 20 * mm, PAGE_H * 0.38)
    c.line(20 * mm, PAGE_H * 0.22, PAGE_W - 20 * mm, PAGE_H * 0.22)

    c.setFillColor(CRIMSON)
    c.rect(18 * mm, PAGE_H * 0.36, 4 * mm, PAGE_H * 0.26, fill=1, stroke=0)
    c.rect(PAGE_W - 22 * mm, PAGE_H * 0.36, 4 * mm, PAGE_H * 0.26, fill=1, stroke=0)

    c.setFillColor(DARK_RED)
    p = c.beginPath()
    p.moveTo(PAGE_W - 120, PAGE_H)
    p.lineTo(PAGE_W, PAGE_H)
    p.lineTo(PAGE_W, PAGE_H - 120)
    p.close()
    c.drawPath(p, fill=1, stroke=0)

    c.restoreState()


def draw_content_page(c, doc):
    c.saveState()
    page_num = c.getPageNumber()

    c.setFillColor(BLACK)
    c.rect(0, PAGE_H - 11 * mm, PAGE_W, 11 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, PAGE_H - 13 * mm, PAGE_W, 2 * mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(18 * mm, PAGE_H - 8 * mm, "SPRECTEX AI")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(HexColor("#CCCCCC"))
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 8 * mm, "Chicken Farm Video Analytics Proposal")

    c.setFillColor(CHARCOAL)
    c.rect(0, 0, PAGE_W, 12 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, 12 * mm, PAGE_W, 1.5 * mm, fill=1, stroke=0)

    c.setFillColor(HexColor("#BBBBBB"))
    c.setFont("Helvetica", 7)
    c.drawString(18 * mm, 4 * mm, "www.sprectexai.com  |  sales@sprectexai.com")
    c.drawRightString(PAGE_W - 18 * mm, 4 * mm, f"Page {page_num}")

    c.restoreState()


def on_page(c, doc):
    if c.getPageNumber() == 1:
        draw_cover_background(c, doc)
    else:
        draw_content_page(c, doc)

class LineSeparator(Flowable):
    def __init__(self, color=DARK_RED, thickness=1.5, width_pct=1.0):
        Flowable.__init__(self)
        self.color = color
        self.thickness = thickness
        self.width_pct = width_pct
        self.height = thickness + 2

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        w = self.width_pct * 160*mm
        self.canv.line(0, 0, w, 0)

class SideBarParagraph(Flowable):
    """Paragraph with left colored sidebar."""
    def __init__(self, text, style, bar_color=DARK_RED, bar_width=4):
        Flowable.__init__(self)
        self.para = Paragraph(text, style)
        self.bar_color = bar_color
        self.bar_width = bar_width

    def wrap(self, available_width, available_height):
        self.w, self.h = self.para.wrap(available_width - self.bar_width - 6, available_height)
        return available_width, self.h

    def draw(self):
        self.canv.setFillColor(self.bar_color)
        self.canv.rect(0, 0, self.bar_width, self.h, fill=1, stroke=0)
        self.canv.translate(self.bar_width + 6, 0)
        self.para.drawOn(self.canv, 0, 0)

# ── Styles ─────────────────────────────────────────────────────────────────────
def build_styles():
    base = getSampleStyleSheet()
    s = {}

    s['cover_company'] = ParagraphStyle('cover_company',
        fontName='Helvetica-Bold', fontSize=36, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=6, leading=42)

    s['cover_tagline'] = ParagraphStyle('cover_tagline',
        fontName='Helvetica', fontSize=11, textColor=HexColor('#CC8888'),
        alignment=TA_CENTER, spaceAfter=16, leading=16)

    s['cover_title'] = ParagraphStyle('cover_title',
        fontName='Helvetica-Bold', fontSize=20, textColor=WHITE,
        alignment=TA_CENTER, spaceBefore=10, spaceAfter=8, leading=28)

    s['cover_subtitle'] = ParagraphStyle('cover_subtitle',
        fontName='Helvetica-Bold', fontSize=12, textColor=CRIMSON,
        alignment=TA_CENTER, spaceAfter=6, leading=16)

    s['cover_meta'] = ParagraphStyle('cover_meta',
        fontName='Helvetica', fontSize=9.5, textColor=HexColor('#DDDDDD'),
        alignment=TA_CENTER, spaceAfter=3, leading=14)

    s['cover_price'] = ParagraphStyle('cover_price',
        fontName='Helvetica-Bold', fontSize=26, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=4, leading=32)

    s['section_heading'] = ParagraphStyle('section_heading',
        fontName='Helvetica-Bold', fontSize=15, textColor=DARK_RED,
        spaceBefore=14, spaceAfter=8, leading=20)

    s['sub_heading'] = ParagraphStyle('sub_heading',
        fontName='Helvetica-Bold', fontSize=11, textColor=BLACK,
        spaceBefore=10, spaceAfter=4)

    s['body'] = ParagraphStyle('body',
        fontName='Helvetica', fontSize=9.5, textColor=TEXT_DARK,
        leading=15, spaceAfter=6, alignment=TA_JUSTIFY)

    s['body_white'] = ParagraphStyle('body_white',
        fontName='Helvetica', fontSize=9.5, textColor=WHITE,
        leading=15, spaceAfter=6)

    s['bullet'] = ParagraphStyle('bullet',
        fontName='Helvetica', fontSize=9.5, textColor=TEXT_DARK,
        leading=15, spaceAfter=4, leftIndent=14,
        bulletIndent=4, bulletText='•')

    s['bullet_bold'] = ParagraphStyle('bullet_bold',
        fontName='Helvetica-Bold', fontSize=9.5, textColor=BLACK,
        leading=15, spaceAfter=4, leftIndent=14,
        bulletIndent=4, bulletText='▸')

    s['table_header'] = ParagraphStyle('table_header',
        fontName='Helvetica-Bold', fontSize=8.5, textColor=WHITE,
        alignment=TA_CENTER, leading=12)

    s['table_cell'] = ParagraphStyle('table_cell',
        fontName='Helvetica', fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=12, wordWrap='CJK')

    s['table_cell_center'] = ParagraphStyle('table_cell_center',
        fontName='Helvetica', fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_CENTER, leading=12, wordWrap='CJK')

    s['table_cell_bold'] = ParagraphStyle('table_cell_bold',
        fontName='Helvetica-Bold', fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=12, wordWrap='CJK')

    s['total_row'] = ParagraphStyle('total_row',
        fontName='Helvetica-Bold', fontSize=10, textColor=WHITE,
        alignment=TA_LEFT)

    s['highlight_box_title'] = ParagraphStyle('highlight_box_title',
        fontName='Helvetica-Bold', fontSize=11, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=4)

    s['highlight_box_body'] = ParagraphStyle('highlight_box_body',
        fontName='Helvetica', fontSize=9, textColor=HexColor('#E8C0C8'),
        alignment=TA_CENTER, leading=14)

    s['small_label'] = ParagraphStyle('small_label',
        fontName='Helvetica-Bold', fontSize=8, textColor=DARK_RED,
        spaceAfter=2, spaceBefore=6)

    s['footer_contact'] = ParagraphStyle('footer_contact',
        fontName='Helvetica', fontSize=9, textColor=CHARCOAL,
        alignment=TA_CENTER, leading=14)

    s['why_title'] = ParagraphStyle('why_title',
        fontName='Helvetica-Bold', fontSize=10, textColor=WHITE,
        leading=14, alignment=TA_LEFT)

    s['toc_item'] = ParagraphStyle('toc_item',
        fontName='Helvetica', fontSize=10, textColor=CHARCOAL,
        leading=18, leftIndent=20)

    s['toc_number'] = ParagraphStyle('toc_number',
        fontName='Helvetica-Bold', fontSize=10, textColor=DARK_RED,
        leading=18)

    s['team_name'] = ParagraphStyle('team_name',
        fontName='Helvetica-Bold', fontSize=12, textColor=BLACK,
        alignment=TA_CENTER, spaceBefore=6, spaceAfter=2, leading=15)

    s['team_role'] = ParagraphStyle('team_role',
        fontName='Helvetica-Bold', fontSize=9, textColor=DARK_RED,
        alignment=TA_CENTER, spaceAfter=2, leading=12)

    s['team_intro'] = ParagraphStyle('team_intro',
        fontName='Helvetica', fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_CENTER, leading=15, spaceAfter=6)

    return s


def square_photo(path, side_mm):
    """Center-crop an image to a square and return a uniform reportlab Image."""
    img = PILImage.open(path).convert("RGB")
    w, h = img.size
    s = min(w, h)
    left = (w - s) // 2
    top = (h - s) // 2
    img = img.crop((left, top, left + s, top + s))
    out = os.path.splitext(path)[0] + "_sq.jpg"
    img.save(out, quality=90)
    photo = Image(out, width=side_mm * mm, height=side_mm * mm)
    photo.hAlign = 'CENTER'
    return photo


# ── Table helpers (Paragraph cells = proper text wrapping) ─────────────────────
def cell(text, style, bold_first_col=False):
    """Wrap any table cell text in a Paragraph so it wraps instead of clipping."""
    if isinstance(text, Paragraph):
        return text
    s = str(text).replace('\n', '<br/>')
    return Paragraph(s, style)


def row_cells(values, styles, header=False):
    """Build one table row with Paragraph-wrapped cells."""
    out = []
    for i, val in enumerate(values):
        st = styles[i] if i < len(styles) else styles[-1]
        out.append(cell(val, st))
    return out


def make_table(data_rows, col_widths, header_cols=None, extra_style=None):
    """Create a table with wrapped cells and professional red/black styling."""
    if header_cols is None:
        header_cols = len(data_rows[0])
    tbl = Table(data_rows, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), BLACK),
        ('TEXTCOLOR', (0, 0), (-1, 0), WHITE),
        ('BACKGROUND', (0, 1), (-1, -1), WHITE),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#CCCCCC')),
        ('LINEBELOW', (0, 0), (-1, 0), 2, DARK_RED),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]
    if extra_style:
        style_cmds.extend(extra_style)
    tbl.setStyle(TableStyle(style_cmds))
    return tbl


def dark_table_style(col_count, header_rows=1):
    cmds = [
        ('BACKGROUND', (0, 0), (-1, header_rows - 1), BLACK),
        ('TEXTCOLOR', (0, 0), (-1, header_rows - 1), WHITE),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, header_rows), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, header_rows), (-1, -1), [WHITE, LIGHT_GRAY]),
        ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#CCCCCC')),
        ('LINEBELOW', (0, header_rows - 1), (-1, header_rows - 1), 2, DARK_RED),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]
    return TableStyle(cmds)

# ── Build PDF ──────────────────────────────────────────────────────────────────
def build_pdf(output_path=None):
    if output_path is None:
        output_path = DEFAULT_OUTPUT
    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18*mm, rightMargin=18*mm,
        topMargin=22*mm, bottomMargin=22*mm,
    )

    S = build_styles()
    story = []
    content_w = PAGE_W - 36*mm

    # ══════════════════════════════════════════════════════════════════════════
    # COVER PAGE
    # ══════════════════════════════════════════════════════════════════════════
    TH = S['table_header']
    TC = S['table_cell']
    TCB = S['table_cell_bold']
    TCC = S['table_cell_center']

    cover_inner = [
        Spacer(1, 30 * mm),
        Paragraph("SPRECTEX AI", S['cover_company']),
        Paragraph("Pioneer in Artificial Intelligence Solutions", S['cover_tagline']),
        HRFlowable(width='75%', thickness=2, color=DARK_RED, spaceAfter=12, spaceBefore=4, hAlign='CENTER'),
        Paragraph("PROJECT PROPOSAL", S['cover_subtitle']),
        Paragraph("Chicken Farm AI Video Analytics<br/>&amp; Counting Intelligence Platform", S['cover_title']),
        HRFlowable(width='55%', thickness=1, color=CRIMSON, spaceAfter=14, spaceBefore=10, hAlign='CENTER'),
        Spacer(1, 4 * mm),
        Paragraph("Prepared For: <b>Valued Business Client</b>", S['cover_meta']),
        Paragraph("Prepared By: <b>Sprectex AI — Global AI Solutions Division</b>", S['cover_meta']),
        Spacer(1, 6 * mm),
        Paragraph("June 2026  ·  6 Weeks Delivery  ·  Ready-to-Go Poultry Farm AI Product", S['cover_meta']),
        Spacer(1, 12 * mm),
    ]
    for item in cover_inner:
        story.append(item)

    value_box = Table(
        [
            [Paragraph('<font color="white">TURN EVERY FARM CAMERA INTO POULTRY INTELLIGENCE</font>', S['cover_subtitle'])],
            [Paragraph("Chicken Counting & Farm Monitoring", S['cover_price'])],
            [Paragraph('<font color="#F2D6DC">Broilers · Layers · Breeders · Hatcheries · Poultry Houses · Global Farm Deployment</font>', S['cover_meta'])],
        ],
        colWidths=[content_w * 0.78],
        rowHeights=[12 * mm, 18 * mm, 10 * mm],
        hAlign='CENTER',
    )
    value_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), DARK_RED),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('BOX', (0, 0), (-1, -1), 1.5, CRIMSON),
    ]))
    story.append(value_box)
    story.append(Spacer(1, 14 * mm))

    contact_tbl = Table(
        [[
            Paragraph("www.sprectexai.com", S['cover_meta']),
            Paragraph("sales@sprectexai.com", S['cover_meta']),
            Paragraph("+92 312 1135508  |  +92 320 2710923", S['cover_meta']),
        ]],
        colWidths=[content_w / 3] * 3,
    )
    contact_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CHARCOAL),
        ('LINEABOVE', (0, 0), (-1, 0), 2, DARK_RED),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(contact_tbl)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # TABLE OF CONTENTS
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("TABLE OF CONTENTS", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 8*mm))

    toc_items = [
        ("01", "Executive Summary"),
        ("02", "About Sprectex AI"),
        ("03", "Our Leadership Team"),
        ("04", "Project Overview & Scope"),
        ("05", "Solution Architecture & Methodology"),
        ("06", "AI Chicken Counting Engine"),
        ("07", "Poultry Farm Analytics Modules"),
        ("08", "Farm Security, Health & Reporting"),
        ("09", "Project Timeline — 6-Week Delivery Plan"),
        ("10", "Deliverables & Acceptance Criteria"),
        ("11", "Why Sprectex AI — Our Differentiators"),
        ("12", "Terms, Conditions & Next Steps"),
    ]

    toc_rows = []
    for num, title in toc_items:
        toc_rows.append([
            Paragraph(num, S['toc_number']),
            Paragraph(title, S['toc_item']),
        ])

    toc_tbl = Table(toc_rows, colWidths=[18*mm, content_w - 18*mm])
    toc_tbl.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [WHITE, LIGHT_GRAY]),
        ('ALIGN',   (0,0), (0,-1), 'CENTER'),
        ('VALIGN',  (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING',   (0,0), (-1,-1), 8),
        ('LINEAFTER', (0,0), (0,-1), 1.5, DARK_RED),
    ]))
    story.append(toc_tbl)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 01 — EXECUTIVE SUMMARY
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("01  |  EXECUTIVE SUMMARY", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    exec_summary = """
    Sprectex AI is pleased to present this proposal for a 
    <b>Ready-to-Go Chicken Farm AI Video Analytics &amp; Counting Intelligence Platform</b> — a complete 
    poultry-focused solution that transforms farm cameras, poultry house footage, hatchery video, mobile 
    video, and existing CCTV into structured flock intelligence.
    <br/><br/>
    The platform is built for poultry farms across the world — broiler farms, layer farms, breeder farms, 
    hatcheries, poultry houses, sheds, barns, farms with multiple houses, and large commercial operations. 
    It detects and counts chickens, monitors flock density, tracks movement, identifies abnormal behavior, 
    supports mortality and missing-bird checks, monitors feed and water zone activity, and provides farm-level 
    alerts through one professional dashboard.
    <br/><br/>
    Built for global poultry businesses that need reliable counting and secure farm monitoring, the system 
    is delivered as a ready-to-go product within <b>six weeks</b>. It can be deployed on farm premises or 
    private cloud, ensuring farm video data remains protected, access-controlled, and not leaked outside 
    the authorized environment.
    """
    story.append(SideBarParagraph(exec_summary, S['body']))
    story.append(Spacer(1, 4*mm))

    # KPI summary boxes
    kpi_data = [
        [Paragraph("Chicken Counting", S['highlight_box_title']),
         Paragraph("6 Weeks", S['highlight_box_title']),
         Paragraph("AI-Powered", S['highlight_box_title']),
         Paragraph("No Leakage", S['highlight_box_title'])],
        [Paragraph("Farm-Level Accuracy", S['highlight_box_body']),
         Paragraph("Ready-to-Go Delivery", S['highlight_box_body']),
         Paragraph("Flock Intelligence", S['highlight_box_body']),
         Paragraph("Secure Farm Deployment", S['highlight_box_body'])],
    ]
    kpi_tbl = Table(kpi_data, colWidths=[content_w/4]*4, rowHeights=[14*mm, 10*mm])
    kpi_tbl.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), BLACK),
        ('ROWBACKGROUNDS',(0,0), (-1,0),  [DARK_RED]),
        ('ROWBACKGROUNDS',(0,1), (-1,1),  [DARK_GRAY]),
        ('ALIGN',         (0,0), (-1,-1), 'CENTER'),
        ('VALIGN',        (0,0), (-1,-1), 'MIDDLE'),
        ('GRID',          (0,0), (-1,-1), 0.5, HexColor('#3A0010')),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(kpi_tbl)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 02 — ABOUT SPRECTEX AI
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("02  |  ABOUT SPRECTEX AI", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    about_text = """
    <b>Sprectex AI</b> is a globally operating Artificial Intelligence solutions firm, recognized as a pioneer 
    in delivering enterprise-grade AI products across video analytics, agriculture intelligence, livestock 
    monitoring, farm automation, safety systems, and data-driven decision platforms.
    <br/><br/>
    Our team combines deep research with practical delivery to build systems that are reliable, scalable, 
    and easy for your people to use. Organizations across multiple continents trust us for AI video analytics, 
    poultry intelligence, farm monitoring, and operational dashboards — from small farms to large commercial 
    poultry enterprises.
    """
    story.append(Paragraph(about_text, S['body']))
    story.append(Spacer(1, 3*mm))

    about_cols = [
        [
            Paragraph("OUR MISSION", S['small_label']),
            Paragraph("To democratize artificial intelligence by delivering powerful, accessible, and ethical AI solutions that transform industries and empower organizations globally.", S['body']),
        ],
        [
            Paragraph("OUR VISION", S['small_label']),
            Paragraph("To be the world's most trusted AI solutions partner — building tomorrow's intelligence infrastructure through relentless innovation and client-centric delivery.", S['body']),
        ],
    ]
    col_tbl = Table([[about_cols[0][0], about_cols[1][0]],
                     [about_cols[0][1], about_cols[1][1]]],
                    colWidths=[content_w/2 - 3*mm, content_w/2 - 3*mm],
                    spaceBefore=4)
    col_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), LIGHT_GRAY),
        ('BACKGROUND', (1,0), (1,-1), RED_TINT),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 8),
        ('RIGHTPADDING',  (0,0), (-1,-1), 8),
        ('LINEABOVE', (0,0), (0,0), 2, BLACK),
        ('LINEABOVE', (1,0), (1,0), 2, DARK_RED),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(col_tbl)
    story.append(Spacer(1, 5*mm))

    story.append(Paragraph("CORE COMPETENCIES", S['sub_heading']))
    comp_data = [
        row_cells(["Competency Area", "Our Approach", "Application"], [TH, TH, TH]),
        row_cells(["Chicken Counting", "Automated chicken, flock & density counting", "Broiler, layer, breeder farms"], [TCB, TC, TC]),
        row_cells(["Flock Activity Analytics", "Movement, crowding & behavior monitoring", "Poultry houses and sheds"], [TCB, TC, TC]),
        row_cells(["Farm Health Signals", "Mortality, inactivity & abnormal behavior alerts", "Farm managers and veterinarians"], [TCB, TC, TC]),
        row_cells(["Farm Security Intelligence", "Intrusion, access and perimeter monitoring", "Farmhouses and poultry sites"], [TCB, TC, TC]),
        row_cells(["Secure Deployment", "On-premises or private-cloud, access-controlled", "No leakage, global farm availability"], [TCB, TC, TC]),
    ]
    story.append(make_table(comp_data, [content_w * 0.28, content_w * 0.38, content_w * 0.34]))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 03 — OUR LEADERSHIP TEAM
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("03  |  OUR LEADERSHIP TEAM", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    story.append(Paragraph(
        "Sprectex AI is led by a team that blends artificial-intelligence expertise, "
        "business leadership, and strategic governance — committed to delivering "
        "intelligent solutions that create real, measurable value for our clients.",
        S['team_intro']))
    story.append(Spacer(1, 6*mm))

    PHOTO_DANISH = os.path.join(_SCRIPT_DIR, "team_danish.png")
    PHOTO_SHAMAIM = os.path.join(_SCRIPT_DIR, "team_shamaim.png")
    PHOTO_OSAMA = os.path.join(_SCRIPT_DIR, "team_osama.png")

    team_members = [
        (PHOTO_SHAMAIM, "Syeda Shamaim Fatima", "Chief Executive Officer"),
        (PHOTO_DANISH, "Muhammad Danish Khan", "Chief Artificial Intelligence Officer"),
        (PHOTO_OSAMA, "Muhammad Osama", "Board Member &amp; Director"),
    ]

    PHOTO_SIDE = 45  # mm, uniform square photos

    def team_card(photo_path, name, role):
        if os.path.exists(photo_path):
            photo = square_photo(photo_path, PHOTO_SIDE)
        else:
            photo = Spacer(1, PHOTO_SIDE * mm)
        inner = Table(
            [[photo],
             [Paragraph(name, S['team_name'])],
             [Paragraph(role, S['team_role'])]],
            colWidths=[content_w / 3 - 6*mm],
        )
        inner.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), WHITE),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, 0), 10),
            ('TOPPADDING', (0, 1), (-1, -1), 2),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, -1), (-1, -1), 12),
            ('LEFTPADDING', (0, 0), (-1, -1), 6),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6),
            ('BOX', (0, 0), (-1, -1), 0.8, HexColor('#DDDDDD')),
            ('LINEABOVE', (0, 0), (-1, 0), 3, DARK_RED),
        ]))
        return inner

    cards = [team_card(p, n, r) for p, n, r in team_members]
    team_tbl = Table([cards], colWidths=[content_w / 3] * 3)
    team_tbl.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(team_tbl)
    story.append(Spacer(1, 10*mm))

    story.append(Paragraph("LEADERSHIP &amp; GOVERNANCE", S['sub_heading']))
    gov_data = [
        row_cells(["Leader", "Role", "Area of Responsibility"], [TH, TH, TH]),
        row_cells(["Syeda Shamaim Fatima", "Chief Executive Officer",
                   "Overall vision, client partnerships, and company strategy"], [TCB, TC, TC]),
        row_cells(["Muhammad Danish Khan", "Chief Artificial Intelligence Officer",
                   "AI research, poultry video analytics engines, and secure technical delivery"], [TCB, TC, TC]),
        row_cells(["Muhammad Osama", "Board Member & Director",
                   "Corporate governance, oversight, and strategic direction"], [TCB, TC, TC]),
    ]
    story.append(make_table(gov_data, [content_w * 0.30, content_w * 0.32, content_w * 0.38]))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 04 — PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("04  |  PROJECT OVERVIEW &amp; SCOPE", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    overview_text = """
    Poultry farms manage thousands to millions of birds across houses, sheds, pens, cages, and batches. 
    Manual chicken counting and visual flock inspection are slow, inconsistent, labor-intensive, and 
    difficult to scale across multiple farms and countries.
    <br/><br/>
    Sprectex AI delivers a ready-to-go Chicken Farm AI Video Analytics platform that connects with existing 
    cameras or uploaded farm footage, detects chickens, estimates flock count, monitors density and movement, 
    supports mortality and missing-bird checks, tracks feeding/water activity, generates farm alerts, and 
    protects farm video data without leakage outside the approved environment.
    <br/><br/>
    <b>This solution directly addresses three core challenges:</b>
    """
    story.append(Paragraph(overview_text, S['body']))

    challenges = [
        ("<b>Manual Chicken Counting Bottleneck:</b>", "Counting chickens manually is slow and unreliable — AI estimates flock count from video and tracks changes over time."),
        ("<b>Flock Health & Activity Blind Spots:</b>", "Farm teams need visibility into inactivity, crowding, abnormal movement, dead-bird signals, and feed/water zone activity."),
        ("<b>Farm Data Privacy Risk:</b>", "Farm footage and production data are sensitive — the system supports on-premises/private deployment, role-based access, and controlled storage so nothing leaks outside your farm environment."),
    ]
    for title, desc in challenges:
        story.append(Paragraph(f"{title} {desc}", S['bullet']))

    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("PROJECT SCOPE BOUNDARIES", S['sub_heading']))

    scope_rows = [
        [cell("IN SCOPE", TH), cell("OUT OF SCOPE", TH)],
    ]
    scope_pairs = [
        ("AI video analytics pipeline for poultry farm cameras and uploaded footage", "Camera hardware procurement unless separately agreed"),
        ("Chicken detection, flock counting and density estimation", "Veterinary diagnosis or medical treatment services"),
        ("Bird movement, inactivity, crowding and abnormal behavior alerts", "Physical farm labor or manual catching services"),
        ("Mortality/missing-bird support and feed/water zone activity monitoring", "Government regulatory certification or legal advisory"),
        ("Poultry dashboards for houses, sheds, pens, cages, batches and farms", "Manual annotation of large historic archives beyond agreed scope"),
        ("On-premises/private cloud option with access control", "—"),
        ("Automated alerts, reports, audit trails and role management", "—"),
        ("Ready-to-go deployment and handover for global farm operations", "—"),
    ]
    for left, right in scope_pairs:
        scope_rows.append([cell(left, TC), cell(right, TC)])

    scope_tbl = Table(scope_rows, colWidths=[content_w / 2, content_w / 2], repeatRows=1)
    scope_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, 0), BLACK),
        ('BACKGROUND', (1, 0), (1, 0), DARK_RED),
        ('TEXTCOLOR', (0, 0), (-1, 0), WHITE),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (0, -1), [WHITE, LIGHT_GRAY]),
        ('ROWBACKGROUNDS', (1, 1), (1, -1), [WHITE, RED_TINT]),
        ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#CCCCCC')),
        ('LINEBELOW', (0, 0), (-1, 0), 2, DARK_RED),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(scope_tbl)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 04 — TECHNICAL ARCHITECTURE
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("05  |  SOLUTION ARCHITECTURE &amp; METHODOLOGY", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    arch_text = """
    The solution is built as a modular, scalable poultry intelligence platform. Each layer works independently 
    yet connects seamlessly. The design follows three clear stages: <b>Farm Video Ingestion</b>, 
    <b>AI Chicken Counting Engine</b>, and <b>Secure Farm Dashboard &amp; Reporting</b>.
    """
    story.append(Paragraph(arch_text, S['body']))
    story.append(Spacer(1, 3*mm))

    arch_layers = [
        row_cells(["LAYER", "COMPONENT", "METHOD", "FUNCTION"], [TH, TH, TH, TH]),
        row_cells(["Farm Video Ingestion", "Camera & Video Intake", "Automated validation",
                   "Accepts poultry house cameras, CCTV/IP feeds, uploaded videos, mobile footage, and farm walkthrough footage"], [TCB, TC, TC, TC]),
        row_cells(["Farm Video Ingestion", "Secure Farm Video Store", "Controlled storage",
                   "Maintains farm video metadata, house/pen tags, alerts, clips, and analytics in client-controlled storage"], [TCB, TC, TC, TC]),
        row_cells(["AI Chicken Engine", "Chicken Detection", "AI visual recognition",
                   "Detects birds in poultry houses, cages, pens, feeders, drinker zones, and open farm areas"], [TCB, TC, TC, TC]),
        row_cells(["AI Chicken Engine", "Counting Engine", "Automated flock counting",
                   "Estimates chicken count by house, batch, pen, cage, camera zone, and selected time period"], [TCB, TC, TC, TC]),
        row_cells(["AI Chicken Engine", "Flock Activity Engine", "Behavior and movement analytics",
                   "Tracks movement, inactivity, crowding, clustering, feed/water zone activity, and abnormal behavior"], [TCB, TC, TC, TC]),
        row_cells(["AI Chicken Engine", "Farm Health Signals", "Alert recognition",
                   "Supports mortality/missing-bird checks, low movement alerts, density risks, and unusual pattern detection"], [TCB, TC, TC, TC]),
        row_cells(["AI Chicken Engine", "Farm Security & Access", "Configurable rules",
                   "Monitors house entry, perimeter activity, unauthorized access, doors, farm gates, and after-hours activity"], [TCB, TC, TC, TC]),
        row_cells(["Dashboard & Reporting", "Secure Access Layer", "Role-based delivery",
                   "Delivers analytics only to authorized owners, farm managers, supervisors, and veterinary/operations teams"], [TCB, TC, TC, TC]),
        row_cells(["Dashboard & Reporting", "Poultry Farm Dashboard", "Visual analytics",
                   "Counting, density, flock activity, mortality support, farm security, and batch views"], [TCB, TC, TC, TC]),
        row_cells(["Dashboard & Reporting", "Report & Alert Engine", "Automated output",
                   "Produces count reports, alerts, evidence clips, batch summaries, audit trails, and operational reports"], [TCB, TC, TC, TC]),
    ]
    story.append(make_table(arch_layers, [content_w * 0.16, content_w * 0.20, content_w * 0.18, content_w * 0.46]))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 05 — AI FEATURES: BALL & PLAYER DETECTION
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("06  |  AI CHICKEN COUNTING ENGINE", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    story.append(Paragraph("POULTRY VIDEO INTELLIGENCE", S['sub_heading']))
    ball_text = """
    The AI Chicken Counting Engine processes live or recorded poultry farm footage to detect chickens, estimate 
    flock count, monitor density, track activity, identify abnormal patterns, and support mortality/missing-bird 
    checks. It is designed for broiler farms, layer farms, breeder farms, hatcheries, poultry houses, cages, pens, 
    sheds, barns, and commercial operations anywhere in the world.
    """
    story.append(Paragraph(ball_text, S['body']))

    ball_features = [
        ("Chicken Detection:", "Detects birds across poultry houses, cages, pens, feeders, drinker lines, and open farm zones"),
        ("Chicken Counting:", "Estimates bird count by camera, zone, house, pen, cage, batch, or selected time period"),
        ("Flock Density Analytics:", "Monitors crowding, clustering, uneven distribution, and density changes"),
        ("Activity Monitoring:", "Tracks movement levels, inactivity, feed/water zone behavior, and unusual flock patterns"),
        ("Mortality & Missing-Bird Support:", "Flags low-movement areas, possible dead birds, and count differences for farm review"),
        ("Global Farm Adaptability:", "Configurable templates for broilers, layers, breeders, hatcheries, indoor houses, free-range zones, and large-scale farms"),
    ]
    for label, detail in ball_features:
        story.append(Paragraph(f"<b>{label}</b> {detail}", S['bullet']))

    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("POULTRY FARM COVERAGE &amp; ANALYTICS OUTPUT", S['sub_heading']))
    player_text = """
    The platform is designed for poultry owners, integrators, farm managers, supervisors, veterinarians, operations 
    teams, and global poultry enterprises. Each farm receives relevant count estimates, flock activity signals, 
    evidence clips, alerts, dashboards, and operational reports.
    """
    story.append(Paragraph(player_text, S['body']))

    player_data = [
        row_cells(["Capability", "Methodology", "Output"], [TH, TH, TH]),
        row_cells(["Broiler Farms", "Flock count and density estimation", "House-level count, growth-cycle tracking, crowding alerts"], [TCB, TC, TC]),
        row_cells(["Layer Farms", "Cage/pen and house activity monitoring", "Bird count support, activity, feed/water area visibility"], [TCB, TC, TC]),
        row_cells(["Breeder Farms", "Movement and distribution tracking", "Flock uniformity signals and house activity summary"], [TCB, TC, TC]),
        row_cells(["Hatcheries", "Chick movement and batch visibility", "Batch counting support and chick-flow monitoring"], [TCB, TC, TC]),
        row_cells(["Free-Range / Open Areas", "Outdoor bird detection and zone monitoring", "Area occupancy, movement, perimeter alerts"], [TCB, TC, TC]),
        row_cells(["Multi-Farm Enterprises", "Centralized farm dashboard", "Cross-farm counts, alerts, reporting, and global visibility"], [TCB, TC, TC]),
    ]
    story.append(make_table(player_data, [content_w * 0.30, content_w * 0.40, content_w * 0.30]))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 06 — DASHBOARD & VIDEO ANALYTICS MODULES
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("07  |  POULTRY FARM ANALYTICS MODULES", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    dash_text = """
    The Poultry Farm Intelligence Dashboard is the single control center for chicken counting, flock activity, 
    density monitoring, farm security, mortality support, evidence clips, and reporting. It gives farm owners, 
    managers, supervisors, veterinarians, and operations teams a polished workspace for turning farm video into decisions.
    """
    story.append(Paragraph(dash_text, S['body']))
    story.append(Spacer(1, 4*mm))

    modules = [
        ("Chicken Counting Module",
         ["Automated chicken detection from camera/video footage",
          "Flock count estimation by house, pen, cage, zone, and batch",
          "Before/after count comparison across time periods",
          "Count confidence indicator for farm review",
          "Role-based farm counting dashboard"]),
        ("Flock Density & Distribution Module",
         ["Crowding and clustering detection",
          "Uneven distribution across sheds, pens, cages, and feeding areas",
          "Density risk indicators",
          "Heatmap-style zone summaries",
          "House-level and farm-level density trends"]),
        ("Feed, Water & Activity Monitoring",
         ["Feed and drinker zone activity monitoring",
          "Movement level and inactivity tracking",
          "Low-activity and abnormal-behavior alerts",
          "Daily flock activity timeline",
          "Batch and growth-cycle activity comparison"]),
        ("Mortality, Missing-Bird & Health Signals",
         ["Possible dead-bird and low-movement area flags",
          "Missing-bird or count difference support",
          "Abnormal crowding and isolation alerts",
          "Evidence clips for supervisor/veterinary review",
          "Daily health-signal summaries"]),
        ("Farm Security & Reporting",
         ["Farmhouse, poultry house, gate and perimeter intrusion alerts",
          "After-hours movement and unauthorized access detection",
          "Downloadable evidence clips and reports",
          "Owner, admin, manager, veterinarian and supervisor views",
          "Farm-level analytics with no data leakage"]),
    ]

    for mod_name, mod_features in modules:
        story.append(Paragraph(mod_name, S['sub_heading']))
        for feat in mod_features:
            story.append(Paragraph(feat, S['bullet']))
        story.append(Spacer(1, 2*mm))

    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 07 — DEMOGRAPHIC ANALYTICS
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("08  |  FARM SECURITY, HEALTH &amp; REPORTING", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    # Two headline benefit blocks
    benefit_cards = [[
        Paragraph(
            "<font color='white'><b>Global Poultry Farms Covered</b></font><br/><br/>"
            "<font color='#F2D6DC'>Broiler, layer, breeder, hatchery, indoor house, cage, pen, shed, barn, "
            "free-range and multi-site commercial poultry operations — all supported through configurable "
            "farm analytics templates.</font>",
            S['highlight_box_body']),
        Paragraph(
            "<font color='white'><b>Farm Footage Stays Protected</b></font><br/><br/>"
            "<font color='#F2D6DC'>The system supports farm-premises or private-cloud deployment, role-based "
            "access, secure storage, audit trails, and restricted data flow so farm footage remains protected "
            "and does not leak outside authorized access.</font>",
            S['highlight_box_body']),
    ]]
    benefit_tbl = Table(benefit_cards, colWidths=[content_w/2 - 2*mm, content_w/2 - 2*mm])
    benefit_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), DARK_RED),
        ('BACKGROUND', (1,0), (1,0), BLACK),
        ('BOX', (0,0), (0,0), 1, CRIMSON),
        ('BOX', (1,0), (1,0), 1, DARK_RED),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(benefit_tbl)
    story.append(Spacer(1, 6*mm))

    demo_text = """
    Beyond counting, the system turns poultry footage into actionable farm intelligence — helping owners, 
    managers, supervisors, and veterinarians understand flock condition, activity, count changes, and risks.
    """
    story.append(Paragraph(demo_text, S['body']))

    demo_data = [
        row_cells(["Dimension", "Data Source", "Output", "Business Value"], [TH, TH, TH, TH]),
        row_cells(["Chicken Count", "House/cage/pen cameras", "Estimated birds by zone, house, batch and time",
                   "Better flock inventory visibility"], [TCB, TC, TC, TC]),
        row_cells(["Density", "Poultry house footage", "Crowding, clustering and uneven distribution",
                   "Lower crowding and stress risk"], [TCB, TC, TC, TC]),
        row_cells(["Activity", "Live or recorded video", "Movement, inactivity, feed/water zone activity",
                   "Early abnormal behavior visibility"], [TCB, TC, TC, TC]),
        row_cells(["Health Signals", "Farm video evidence", "Possible dead-bird, missing-bird and low-movement flags",
                   "Faster farm review and response"], [TCB, TC, TC, TC]),
        row_cells(["Security", "Farmhouse, gates and poultry house cameras", "Intrusion, after-hours movement, unauthorized access",
                   "Protected farm operations"], [TCB, TC, TC, TC]),
        row_cells(["Reporting", "Tagged clips and alerts", "Daily counts, batch summaries, evidence clips",
                   "Clear farm communication"], [TCB, TC, TC, TC]),
    ]
    story.append(make_table(demo_data, [content_w * 0.20, content_w * 0.22, content_w * 0.30, content_w * 0.28]))
    story.append(Spacer(1, 5*mm))

    story.append(Paragraph("REPORTING &amp; EXPORT CAPABILITIES", S['sub_heading']))
    report_features = [
        "Auto-generated chicken count, density, activity and farm security reports",
        "Automated evidence clips for mortality support, low activity and intrusion alerts",
        "Export of count estimates, flock activity, alerts and batch analytics",
        "Role-based farm dashboard access with audit trails",
        "Scheduled summaries for owners, farm managers, supervisors and veterinary teams",
    ]
    for feat in report_features:
        story.append(Paragraph(feat, S['bullet']))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 08 — PROJECT TIMELINE
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("09  |  PROJECT TIMELINE — 6-WEEK DELIVERY PLAN", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    timeline_text = """
    As a ready-to-go poultry farm video analytics product, the system is configured, customized, and deployed for your 
    farm operation across <b>six focused delivery sprints</b>, each lasting one week. This agile approach 
    ensures continuous progress visibility, with a working prototype ready at the end of Week 3.
    """
    story.append(Paragraph(timeline_text, S['body']))
    story.append(Spacer(1, 3*mm))

    timeline_data = [
        row_cells(["Sprint", "Week", "Focus Area", "Deliverables", "Milestone"], [TH, TH, TH, TH, TH]),
        row_cells(["Sprint 1", "Week 1", "Farm Discovery & Configuration",
                   "Farm layout, houses, cages/pens, camera workflow, roles, privacy rules and environment setup",
                   "Kick-off Complete"], [TCC, TCC, TC, TC, TCC]),
        row_cells(["Sprint 2", "Week 2", "Video Pipeline & Chicken Detection",
                   "Farm camera/video intake, processing queue, chicken detection and zone mapping",
                   "AI Engine Live"], [TCC, TCC, TC, TC, TCC]),
        row_cells(["Sprint 3", "Week 3", "Counting, Density & Alerts",
                   "Chicken counting, density analytics, inactivity, feed/water and mortality-support alerts",
                   "Working Prototype"], [TCC, TCC, TC, TC, TCC]),
        row_cells(["Sprint 4", "Week 4", "Dashboard Development",
                   "Farm dashboard, house views, count charts, flock activity and farm security alerts",
                   "Dashboard Live"], [TCC, TCC, TC, TC, TCC]),
        row_cells(["Sprint 5", "Week 5", "Reports, Privacy & Access Control",
                   "Batch summaries, evidence clips, count reports, audit trails, no-leakage controls",
                   "Full Feature Set"], [TCC, TCC, TC, TC, TCC]),
        row_cells(["Sprint 6", "Week 6", "Testing, Launch & Handover",
                   "End-to-end QA, performance validation, deployment, documentation, training",
                   "Final Delivery"], [TCC, TCC, TC, TC, TCC]),
    ]
    timeline_tbl = make_table(
        timeline_data,
        [content_w * 0.10, content_w * 0.08, content_w * 0.20, content_w * 0.46, content_w * 0.16],
        extra_style=[
            ('BACKGROUND', (4, 1), (4, -1), DARK_RED),
            ('TEXTCOLOR', (4, 1), (4, -1), WHITE),
            ('ALIGN', (0, 1), (1, -1), 'CENTER'),
            ('ALIGN', (4, 1), (4, -1), 'CENTER'),
        ],
    )
    story.append(timeline_tbl)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 10 — DELIVERABLES
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("10  |  DELIVERABLES &amp; ACCEPTANCE CRITERIA", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    deliverables_data = [
        row_cells(["Deliverable", "Format", "Acceptance Criteria"], [TH, TH, TH]),
        row_cells(["Chicken Farm AI Video Analytics Platform", "Web Application",
                   "Poultry farm analytics modules functional and responsive across devices"], [TCB, TC, TC]),
        row_cells(["Farm Camera & Video Processing Pipeline", "Platform Module",
                   "Live farm camera feeds and uploaded poultry videos processed securely"], [TCB, TC, TC]),
        row_cells(["Chicken Detection Engine", "Integrated AI Service",
                   "Birds detected across houses, cages, pens, feeders, drinker zones and open farm areas"], [TCB, TC, TC]),
        row_cells(["Chicken Counting Engine", "Integrated AI Service",
                   "Flock count estimated by house, pen, cage, camera zone, batch and time period"], [TCB, TC, TC]),
        row_cells(["Flock Density & Activity Analytics", "Platform Module",
                   "Crowding, clustering, movement, inactivity and feed/water activity tracked"], [TCB, TC, TC]),
        row_cells(["Mortality & Health Signal Support", "Platform Module",
                   "Possible dead-bird, missing-bird and abnormal behavior alerts generated for review"], [TCB, TC, TC]),
        row_cells(["Poultry Farm Intelligence Dashboard", "Dashboard Module",
                   "Farm, house, batch, count, density, activity and security dashboards rendered"], [TCB, TC, TC]),
        row_cells(["Reports, Alerts & Evidence Clips", "Reports + Exports",
                   "Count reports, batch summaries, health-signal clips and farm alerts generated"], [TCB, TC, TC]),
        row_cells(["Admin & Role Management", "Web Interface",
                   "Configurable farms, houses, cameras, batches, roles, permissions and users"], [TCB, TC, TC]),
        row_cells(["Solution Documentation", "Document Package",
                   "System overview, deployment guide, and end-user manual"], [TCB, TC, TC]),
        row_cells(["Deployment & Hosting Setup", "Live Environment",
                   "Secure, accessible URL with monitoring and handover completed"], [TCB, TC, TC]),
    ]
    story.append(make_table(deliverables_data, [content_w * 0.28, content_w * 0.20, content_w * 0.52]))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 11 — WHY SPRECTEX AI
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("11  |  WHY SPRECTEX AI — OUR DIFFERENTIATORS", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    why_points = [
        ("End-to-End Poultry Video Analytics",
         "We cover the entire poultry video analytics workflow — farm camera intake, chicken detection, counting, density, activity, alerts, dashboards, evidence clips, reports and secure deployment."),
        ("Ready-to-Go in 6 Weeks",
         "Our product is ready to deploy. We configure, customize, and launch it for your organization in just six weeks, with a working prototype by Week 3."),
        ("Built for Global Poultry Farms",
         "The platform is configurable for broiler farms, layer farms, breeder farms, hatcheries, poultry houses, cages, pens, sheds, barns, free-range zones and multi-site operations worldwide."),
        ("Farm-Safe Deployment",
         "We support farm-premises or private-cloud deployment so poultry camera feeds and farm footage stay within the client-approved environment with no leakage."),
        ("Enterprise Security & Governance",
         "All farm video, flock, batch and operational data is handled under strict confidentiality, encrypted storage, role-based access, and audit trails. NDAs are signed as standard practice."),
        ("Counting & Alerts by Default",
         "Automated count reports, flock activity alerts, mortality-support clips, security notifications and dashboards reduce monitoring time and support faster farm decisions."),
        ("Post-Delivery Support",
         "Every engagement includes 30 days of complimentary post-launch support for fixes, refinements, and technical guidance."),
    ]

    for icon_title, description in why_points:
        row_data = [[Paragraph(icon_title, S['why_title']),
                     Paragraph(description, S['body'])]]
        row_tbl = Table(row_data, colWidths=[content_w * 0.30, content_w * 0.70])
        row_tbl.setStyle(TableStyle([
            ('BACKGROUND',    (0,0), (0,0), DARK_RED),
            ('BACKGROUND',    (1,0), (1,0), LIGHT_GRAY),
            ('TEXTCOLOR',     (0,0), (0,0), WHITE),
            ('VALIGN',        (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING',    (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING',   (0,0), (-1,-1), 10),
            ('LINEBELOW',     (0,0), (-1,0), 0.5, HexColor('#CCCCCC')),
        ]))
        story.append(row_tbl)

    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # 12 — TERMS & NEXT STEPS
    # ══════════════════════════════════════════════════════════════════════════
    story.append(Paragraph("12  |  TERMS, CONDITIONS &amp; NEXT STEPS", S['section_heading']))
    story.append(LineSeparator())
    story.append(Spacer(1, 4*mm))

    terms_sections = [
        ("Licensing & Ownership",
         "Upon project completion and handover, the client receives full rights to use the deployed "
         "Chicken Farm Video Analytics System and all configuration specific to this engagement. "
         "Sprectex AI retains rights to its core proprietary frameworks and pre-trained base models."),
        ("Confidentiality & Data Protection",
         "Sprectex AI treats all farm video, camera, flock, batch, production and organizational data with strict "
         "confidentiality. An NDA is signed prior to commencement. All team members are bound "
         "by confidentiality agreements. No client data is shared, sold, or used for purposes "
         "outside this engagement, in line with applicable data-protection regulations."),
        ("Change Management",
         "Any changes to scope after Sprint 2 are subject to a formal change request process. "
         "Minor changes (under 4 hours effort) are accommodated within the agreed scope. Larger "
         "scope additions are agreed separately and require mutual written agreement."),
        ("Warranty & Bug Fixing",
         "All delivered features are covered by a 30-day warranty period post-launch. Critical bugs "
         "are resolved within 48 hours. Non-critical issues are addressed within 5 business days "
         "at no additional charge."),
        ("Force Majeure",
         "Neither party shall be liable for delays caused by events beyond reasonable control, "
         "including natural disasters, network outages, or government-mandated restrictions. "
         "Project timelines will be adjusted mutually in such events."),
        ("Governing Terms",
         "This proposal constitutes a commercial offer. A formal contract/Statement of Work will "
         "be issued upon acceptance. Disputes are subject to good-faith mediation before any "
         "formal legal proceedings."),
    ]

    for term_title, term_body in terms_sections:
        story.append(Paragraph(term_title, S['sub_heading']))
        story.append(Paragraph(term_body, S['body']))

    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("NEXT STEPS TO PROCEED", S['sub_heading']))

    steps = [
        "Review this proposal and confirm agreement on scope",
        "Sign the Statement of Work (SOW) and Non-Disclosure Agreement (NDA)",
        "Share sample poultry footage, farm layout, camera locations, houses/batches and dashboard requirements for configuration",
        "Project kick-off meeting scheduled within 48 hours of confirmation",
        "Weekly check-in meetings throughout the 6-week delivery",
        "Go live with your ready-to-go Chicken Farm Video Analytics Platform",
    ]
    for i, step in enumerate(steps, 1):
        story.append(Paragraph(f"<b>Step {i}:</b> {step}", S['bullet']))

    story.append(Spacer(1, 8*mm))

    # CTA Box
    cta_data = [[
        Paragraph("READY TO BEGIN?", S['highlight_box_title']),
    ], [
        Paragraph(
            "Contact us today to confirm your acceptance and launch your Chicken Farm Video Analytics Platform.<br/>"
            "<b>sales@sprectexai.com</b>  |  <b>+92 312 1135508</b>  |  <b>+92 320 2710923</b>  |  <b>www.sprectexai.com</b>",
            S['highlight_box_body']),
    ]]
    cta_tbl = Table(cta_data, colWidths=[content_w], rowHeights=[16*mm, 18*mm])
    cta_tbl.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), BLACK),
        ('BACKGROUND',    (0,0), (-1,0),  DARK_RED),
        ('ALIGN',         (0,0), (-1,-1), 'CENTER'),
        ('VALIGN',        (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('ROUNDEDCORNERS', [4,4,4,4]),
    ]))
    story.append(cta_tbl)

    story.append(Spacer(1, 8*mm))

    # Signature block
    sig_data = [[
        Paragraph("____________________________\n<b>Authorized Representative</b>\nSprectex AI", S['body']),
        Paragraph("____________________________\nClient Representative\nName: _________________\nTitle: ________________\nDate: _________________", S['body']),
    ]]
    sig_tbl = Table(sig_data, colWidths=[content_w/2]*2)
    sig_tbl.setStyle(TableStyle([
        ('ALIGN',  (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(sig_tbl)

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"PDF generated: {output_path}")

if __name__ == "__main__":
    build_pdf()