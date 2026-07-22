# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, Flowable,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUTPUT = os.path.join(_SCRIPT_DIR, "Sprectex_AI_Email_Outreach_Proposal.pdf")
DEFAULT_OUTPUT_USD = os.path.join(_SCRIPT_DIR, "Sprectex_AI_Email_Outreach_Proposal_USD.pdf")

CURRENCIES = {
    "pkr": {
        "symbol": "PKR",
        "setup": "250,000",
        "monthly": "75,000",
        "first_month": "325,000",
        "monthly_label": "PKR 75,000 / Month",
        "cover_first": "PKR 325,000 First Month",
        "cover_sub": "Setup + Subscription  |  PKR 75,000 / Month thereafter",
        "setup_price": "PKR 250,000",
        "monthly_price": "PKR 75,000 / Month",
        "first_month_price": "PKR 325,000",
        "first_month_breakdown": (
            "PKR 250,000 -- One-time setup and implementation<br/>"
            "PKR 75,000 -- First month platform subscription<br/><br/>"
            "<b>After the first month: PKR 75,000 / Month</b>"
        ),
        "payment_terms": (
            "The one-time setup fee of PKR 250,000 is due before implementation begins. The monthly subscription "
            "of PKR 75,000 is payable in advance each month from the date the platform is deployed and accessible to the client."
        ),
    },
    "usd": {
        "symbol": "USD",
        "setup": "1,000",
        "monthly": "300",
        "first_month": "1,300",
        "monthly_label": "$300 / Month",
        "cover_first": "$1,300 First Month",
        "cover_sub": "Setup + Subscription  |  $300 / Month thereafter",
        "setup_price": "$1,000",
        "monthly_price": "$300 / Month",
        "first_month_price": "$1,300",
        "first_month_breakdown": (
            "$1,000 -- One-time setup and implementation<br/>"
            "$300 -- First month platform subscription<br/><br/>"
            "<b>After the first month: $300 / Month</b>"
        ),
        "payment_terms": (
            "The one-time setup fee of $1,000 is due before implementation begins. The monthly subscription "
            "of $300 is payable in advance each month from the date the platform is deployed and accessible to the client."
        ),
    },
}

BLACK = HexColor("#0A0A0A")
CHARCOAL = HexColor("#141414")
DARK_GRAY = HexColor("#1E1E1E")
LIGHT_GRAY = HexColor("#F2F2F2")
RED_TINT = HexColor("#FBEAEE")
DARK_RED = HexColor("#7A0019")
CRIMSON = HexColor("#B8002E")
WHITE = colors.white
TEXT_DARK = HexColor("#1A1A1A")

PAGE_W, PAGE_H = A4
HEADER_TITLE = "Email Outreach & Sales Automation Proposal"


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
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 8 * mm, HEADER_TITLE)
    c.setFillColor(CHARCOAL)
    c.rect(0, 0, PAGE_W, 12 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, 12 * mm, PAGE_W, 1.5 * mm, fill=1, stroke=0)
    c.setFillColor(HexColor("#BBBBBB"))
    c.setFont("Helvetica", 7)
    c.drawString(18 * mm, 4.5 * mm, "www.sprectexai.com  |  sales@sprectexai.com")
    c.drawRightString(PAGE_W - 18 * mm, 4.5 * mm, "Page %d" % page_num)
    c.restoreState()


def on_page(c, doc):
    if c.getPageNumber() == 1:
        draw_cover_background(c, doc)
    else:
        draw_content_page(c, doc)


class LineSeparator(Flowable):
    def __init__(self, color=DARK_RED, thickness=1.5):
        Flowable.__init__(self)
        self.color = color
        self.thickness = thickness
        self.height = thickness + 2

    def wrap(self, availWidth, availHeight):
        self.width = availWidth
        return availWidth, self.height

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, 0, self.width, 0)


class SideBarParagraph(Flowable):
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


def build_styles():
    base = getSampleStyleSheet()
    s = {}
    s["cover_company"] = ParagraphStyle(
        "cover_company", fontName="Helvetica-Bold", fontSize=36, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=6, leading=42,
    )
    s["cover_tagline"] = ParagraphStyle(
        "cover_tagline", fontName="Helvetica", fontSize=11, textColor=HexColor("#CC8888"),
        alignment=TA_CENTER, spaceAfter=16, leading=16,
    )
    s["cover_title"] = ParagraphStyle(
        "cover_title", fontName="Helvetica-Bold", fontSize=18, textColor=WHITE,
        alignment=TA_CENTER, spaceBefore=10, spaceAfter=8, leading=26,
    )
    s["cover_subtitle"] = ParagraphStyle(
        "cover_subtitle", fontName="Helvetica-Bold", fontSize=12, textColor=CRIMSON,
        alignment=TA_CENTER, spaceAfter=6, leading=16,
    )
    s["cover_meta"] = ParagraphStyle(
        "cover_meta", fontName="Helvetica", fontSize=9.5, textColor=HexColor("#DDDDDD"),
        alignment=TA_CENTER, spaceAfter=3, leading=14,
    )
    s["cover_price"] = ParagraphStyle(
        "cover_price", fontName="Helvetica-Bold", fontSize=24, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=4, leading=30,
    )
    s["section_heading"] = ParagraphStyle(
        "section_heading", fontName="Helvetica-Bold", fontSize=15, textColor=DARK_RED,
        spaceBefore=14, spaceAfter=8, leading=20,
    )
    s["sub_heading"] = ParagraphStyle(
        "sub_heading", fontName="Helvetica-Bold", fontSize=11, textColor=BLACK,
        spaceBefore=10, spaceAfter=4,
    )
    s["body"] = ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        leading=15, spaceAfter=6, alignment=TA_JUSTIFY,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        leading=15, spaceAfter=4, leftIndent=14, bulletIndent=4, bulletText="-",
    )
    s["table_header"] = ParagraphStyle(
        "table_header", fontName="Helvetica-Bold", fontSize=8.5, textColor=WHITE,
        alignment=TA_CENTER, leading=12,
    )
    s["table_cell"] = ParagraphStyle(
        "table_cell", fontName="Helvetica", fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=12, wordWrap="CJK",
    )
    s["table_cell_bold"] = ParagraphStyle(
        "table_cell_bold", fontName="Helvetica-Bold", fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=12, wordWrap="CJK",
    )
    s["table_cell_center"] = ParagraphStyle(
        "table_cell_center", fontName="Helvetica", fontSize=8.5, textColor=TEXT_DARK,
        alignment=TA_CENTER, leading=12, wordWrap="CJK",
    )
    s["highlight_box_title"] = ParagraphStyle(
        "highlight_box_title", fontName="Helvetica-Bold", fontSize=11, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=4,
    )
    s["highlight_box_body"] = ParagraphStyle(
        "highlight_box_body", fontName="Helvetica", fontSize=9, textColor=HexColor("#E8C0C8"),
        alignment=TA_CENTER, leading=14,
    )
    s["why_title"] = ParagraphStyle(
        "why_title", fontName="Helvetica-Bold", fontSize=10, textColor=WHITE,
        leading=14, alignment=TA_LEFT,
    )
    s["toc_item"] = ParagraphStyle(
        "toc_item", fontName="Helvetica", fontSize=10, textColor=CHARCOAL, leading=18, leftIndent=20,
    )
    s["toc_number"] = ParagraphStyle(
        "toc_number", fontName="Helvetica-Bold", fontSize=10, textColor=DARK_RED, leading=18,
    )
    s["price_big"] = ParagraphStyle(
        "price_big", fontName="Helvetica-Bold", fontSize=20, textColor=WHITE,
        alignment=TA_CENTER, leading=24,
    )
    return s


def cell(text, style):
    if isinstance(text, Paragraph):
        return text
    return Paragraph(str(text).replace("\n", "<br/>"), style)


def row_cells(values, styles):
    return [cell(v, styles[i] if i < len(styles) else styles[-1]) for i, v in enumerate(values)]


def make_table(data_rows, col_widths, extra_style=None):
    tbl = Table(data_rows, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("BACKGROUND", (0, 1), (-1, -1), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("ALIGN", (0, 1), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 2, DARK_RED),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]
    if extra_style:
        style_cmds.extend(extra_style)
    tbl.setStyle(TableStyle(style_cmds))
    return tbl


def feature_block(title, bullets, S, width):
    rows = []
    for i, b in enumerate(bullets):
        rows.append([Paragraph(b, S["table_cell"])])
    inner = Table(rows, colWidths=[width - 2])
    inner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), WHITE),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [LIGHT_GRAY, WHITE]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    outer = Table([
        [Paragraph(title, S["why_title"])],
        [inner],
    ], colWidths=[width])
    outer.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (0, 1), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (0, 0), 8),
        ("BOTTOMPADDING", (0, 0), (0, 0), 8),
        ("LEFTPADDING", (0, 0), (0, 0), 10),
        ("BOX", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 2, CRIMSON),
    ]))
    return outer


def build_pdf(output_path=None, currency="pkr"):
    if output_path is None:
        output_path = DEFAULT_OUTPUT_USD if currency == "usd" else DEFAULT_OUTPUT
    cur = CURRENCIES[currency]

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=22 * mm,
        bottomMargin=22 * mm,
    )

    S = build_styles()
    story = []
    content_w = PAGE_W - 36 * mm
    TH, TC, TCB, TCC = S["table_header"], S["table_cell"], S["table_cell_bold"], S["table_cell_center"]

    # COVER
    story.append(Spacer(1, 28 * mm))
    story.append(Paragraph("SPRECTEX AI", S["cover_company"]))
    story.append(Paragraph("Pioneer in Artificial Intelligence Solutions", S["cover_tagline"]))
    story.append(HRFlowable(width="75%", thickness=2, color=DARK_RED, spaceAfter=12, spaceBefore=4, hAlign="CENTER"))
    story.append(Paragraph("PROPOSAL &amp; PRICING", S["cover_subtitle"]))
    story.append(Paragraph(
        "AI-Powered Email Outreach<br/>&amp; Sales Automation Platform",
        S["cover_title"],
    ))
    story.append(HRFlowable(width="55%", thickness=1, color=CRIMSON, spaceAfter=14, spaceBefore=10, hAlign="CENTER"))
    story.append(Paragraph("Prepared by: <b>Sprectex AI</b>", S["cover_meta"]))
    story.append(Paragraph("Date: <b>[Date]</b>", S["cover_meta"]))
    story.append(Spacer(1, 10 * mm))

    value_box = Table(
        [
            [Paragraph('<font color="white">SCALE OUTREACH WITH AI AUTOMATION</font>', S["cover_subtitle"])],
            [Paragraph(cur["cover_first"], S["cover_price"])],
            [Paragraph(
                '<font color="#F2D6DC">%s</font>' % cur["cover_sub"],
                S["cover_meta"],
            )],
        ],
        colWidths=[content_w * 0.82],
        rowHeights=[12 * mm, 18 * mm, 10 * mm],
        hAlign="CENTER",
    )
    value_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
    ]))
    story.append(value_box)
    story.append(Spacer(1, 14 * mm))

    contact_tbl = Table(
        [[
            Paragraph("www.sprectexai.com", S["cover_meta"]),
            Paragraph("sales@sprectexai.com", S["cover_meta"]),
            Paragraph("+92 312 1135508  |  +92 320 2710923", S["cover_meta"]),
        ]],
        colWidths=[content_w / 3] * 3,
    )
    contact_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CHARCOAL),
        ("LINEABOVE", (0, 0), (-1, 0), 2, DARK_RED),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(contact_tbl)
    story.append(PageBreak())

    # TOC
    story.append(Paragraph("TABLE OF CONTENTS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 8 * mm))
    toc_items = [
        ("01", "Executive Summary"),
        ("02", "Key Business Benefits"),
        ("03", "Core Platform Features"),
        ("04", "Implementation & Onboarding"),
        ("05", "Proposed Commercial Offer"),
        ("06", "Optional Future Add-Ons"),
        ("07", "Commercial Terms"),
        ("08", "Why Sprectex AI"),
        ("09", "Terms & Conditions"),
        ("10", "Next Steps"),
    ]
    toc_rows = [[Paragraph(n, S["toc_number"]), Paragraph(t, S["toc_item"])] for n, t in toc_items]
    toc_tbl = Table(toc_rows, colWidths=[18 * mm, content_w - 18 * mm])
    toc_tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("LINEAFTER", (0, 0), (0, -1), 1.5, DARK_RED),
    ]))
    story.append(toc_tbl)
    story.append(PageBreak())

    # 01 EXECUTIVE SUMMARY
    story.append(Paragraph("01  |  EXECUTIVE SUMMARY", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    story.append(SideBarParagraph(
        "Sprectex AI is pleased to present its <b>AI-Powered Email Outreach &amp; Sales Automation Platform</b>, "
        "designed to help organizations automate their email marketing, sales outreach, lead engagement, "
        "and follow-up processes.<br/><br/>"
        "The platform enables businesses to manage personalized email campaigns, bulk outreach, "
        "industry-specific targeting, cold and warm email campaigns, automated follow-ups, and campaign "
        "analytics from one centralized system.<br/><br/>"
        "Instead of teams spending hours manually writing, sending, and following up with prospects, "
        "the platform uses AI and automation to help organizations scale their outreach operations more efficiently.",
        S["body"],
    ))
    story.append(Spacer(1, 4 * mm))

    kpi_tbl = Table(
        [
            [Paragraph("AI Email", S["highlight_box_title"]),
             Paragraph("Bulk Outreach", S["highlight_box_title"]),
             Paragraph("Auto Follow-Up", S["highlight_box_title"]),
             Paragraph("Analytics", S["highlight_box_title"])],
            [Paragraph("Personalized at Scale", S["highlight_box_body"]),
             Paragraph("Cold &amp; Warm Campaigns", S["highlight_box_body"]),
             Paragraph("Smart Sequences", S["highlight_box_body"]),
             Paragraph("Campaign Insights", S["highlight_box_body"])],
        ],
        colWidths=[content_w / 4] * 4,
        rowHeights=[14 * mm, 10 * mm],
    )
    kpi_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLACK),
        ("ROWBACKGROUNDS", (0, 0), (-1, 0), [DARK_RED]),
        ("ROWBACKGROUNDS", (0, 1), (-1, 1), [DARK_GRAY]),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#3A0010")),
    ]))
    story.append(kpi_tbl)
    story.append(PageBreak())

    # 02 BENEFITS
    story.append(Paragraph("02  |  KEY BUSINESS BENEFITS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("The platform helps organizations:", S["body"]))
    benefits = [
        "Save time spent on repetitive email communication",
        "Automate cold and warm email outreach",
        "Send personalized emails at scale",
        "Target specific industries and customer segments",
        "Automate follow-up sequences",
        "Improve sales and marketing team productivity",
        "Manage multiple campaigns from one centralized platform",
        "Track campaign performance and engagement",
        "Reduce repetitive manual work",
        "Scale outreach operations with AI-powered automation",
    ]
    for b in benefits:
        story.append(Paragraph(b, S["bullet"]))
    story.append(PageBreak())

    # 03 FEATURES
    story.append(Paragraph("03  |  CORE PLATFORM FEATURES", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))

    features = [
        ("AI-POWERED EMAIL GENERATION", [
            "Generate personalized email content based on industry, target audience, job role, company profile, campaign objective, and prospect information.",
            "The AI helps create more relevant and personalized outreach messages.",
        ]),
        ("BULK EMAIL CAMPAIGNS", [
            "Create and manage large-scale email campaigns from one centralized platform.",
            "Organize and manage outreach campaigns efficiently across teams.",
        ]),
        ("INDIVIDUAL PERSONALIZED EMAILS", [
            "Send individual emails with AI assistance for specific prospects.",
            "Reduce manual writing while keeping messages personalized.",
        ]),
        ("COLD EMAIL CAMPAIGNS", [
            "Outbound campaigns for new prospects, potential customers, target companies, industry-specific leads, and business development opportunities.",
        ]),
        ("WARM EMAIL CAMPAIGNS", [
            "Manage communication with existing leads, previous contacts, interested prospects, existing customers, and previously engaged audiences.",
        ]),
        ("AUTOMATED FOLLOW-UPS", [
            "Create automated follow-up sequences after the first email.",
            "Example: Day 1 initial email, Day 3 first follow-up, Day 7 second follow-up, Day 14 final follow-up.",
            "Helps ensure potential leads are not forgotten.",
        ]),
        ("INDUSTRY-SPECIFIC TARGETING", [
            "Create campaigns based on industry, country, city, job title, company size, business type, and target market.",
        ]),
        ("EMAIL TEMPLATES", [
            "Create, save, and reuse templates for sales, marketing, business development, recruitment, partnerships, and customer outreach.",
        ]),
        ("CAMPAIGN ANALYTICS", [
            "Monitor emails sent, delivery status, open rates, clicks, replies, engagement, and overall campaign performance.",
        ]),
        ("TEAM & USER MANAGEMENT", [
            "Multiple users and teams with individual accounts, admin access, role-based access, campaign ownership, and centralized management.",
        ]),
        ("CENTRALIZED DASHBOARD", [
            "Management can monitor active campaigns, team activity, follow-up sequences, campaign performance, and overall outreach activity.",
        ]),
        ("EMAIL ACCOUNT INTEGRATION", [
            "Configured with the client's business email accounts and approved email infrastructure.",
        ]),
        ("AI CONTENT OPTIMIZATION", [
            "AI assists with subject lines, email body content, personalization, follow-up messages, campaign messaging, and outreach optimization.",
        ]),
    ]

    for title, bullets in features:
        story.append(feature_block(title, bullets, S, content_w))
        story.append(Spacer(1, 3 * mm))
    story.append(PageBreak())

    # 04 IMPLEMENTATION
    story.append(Paragraph("04  |  IMPLEMENTATION &amp; ONBOARDING", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Sprectex AI will assist with:", S["body"]))
    onboarding = [
        "Platform configuration",
        "User and team setup",
        "Email account configuration",
        "Campaign workflow setup",
        "Email template setup",
        "AI personalization configuration",
        "Initial system deployment",
        "User onboarding",
        "Training session",
        "Technical assistance during implementation",
    ]
    for item in onboarding:
        story.append(Paragraph(item, S["bullet"]))
    story.append(PageBreak())

    # 05 PRICING
    story.append(Paragraph("05  |  PROPOSED COMMERCIAL OFFER", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(
        "<b>AI-Powered Email Outreach &amp; Sales Automation Platform</b>",
        S["sub_heading"],
    ))

    pricing_cards = Table(
        [
            [Paragraph("ONE-TIME SETUP &amp; IMPLEMENTATION", S["highlight_box_title"]),
             Paragraph("MONTHLY PLATFORM SUBSCRIPTION", S["highlight_box_title"])],
            [Paragraph(cur["setup_price"], S["price_big"]),
             Paragraph(cur["monthly_price"], S["price_big"])],
            [Paragraph(
                "Initial platform setup, email infrastructure configuration, campaign setup, "
                "email templates, AI configuration, onboarding, training and deployment.",
                S["highlight_box_body"],
            ),
             Paragraph(
                "Platform access, AI email generation, bulk and personalized emails, cold and warm campaigns, "
                "automated follow-ups, templates, analytics, user management, and technical support.",
                S["highlight_box_body"],
            )],
        ],
        colWidths=[content_w / 2 - 2 * mm, content_w / 2 - 2 * mm],
        rowHeights=[10 * mm, 14 * mm, 22 * mm],
    )
    pricing_cards.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (0, 1), DARK_RED),
        ("BACKGROUND", (1, 1), (1, 1), CRIMSON),
        ("BACKGROUND", (0, 2), (-1, 2), DARK_GRAY),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1, CRIMSON),
        ("LINEAFTER", (0, 0), (0, -1), 1, CRIMSON),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(pricing_cards)
    story.append(Spacer(1, 6 * mm))

    first_month = Table(
        [
            [Paragraph("FIRST-MONTH INVESTMENT", S["highlight_box_title"])],
            [Paragraph(cur["first_month_price"], S["price_big"])],
            [Paragraph(cur["first_month_breakdown"], S["highlight_box_body"])],
        ],
        colWidths=[content_w],
        rowHeights=[10 * mm, 14 * mm, 18 * mm],
    )
    first_month.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (-1, 1), DARK_RED),
        ("BACKGROUND", (0, 2), (-1, 2), CHARCOAL),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
    ]))
    story.append(first_month)
    story.append(PageBreak())

    # 06 ADD-ONS
    story.append(Paragraph("06  |  OPTIONAL FUTURE ADD-ONS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    addons = [
        "CRM integrations",
        "API integrations",
        "Advanced analytics dashboards",
        "Additional users",
        "Higher sending capacity",
        "Custom AI workflows",
        "Custom automation",
        "Custom branding",
        "White-label solutions",
        "Dedicated enterprise support",
    ]
    for a in addons:
        story.append(Paragraph(a, S["bullet"]))
    story.append(Spacer(1, 4 * mm))

    # 07 COMMERCIAL TERMS
    story.append(Paragraph("07  |  COMMERCIAL TERMS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    commercial = [
        "The one-time implementation fee is payable before the start of the implementation process.",
        "The monthly subscription begins once the platform is deployed and made available to the client.",
        "Email sending volume and deliverability depend on the configured email infrastructure, email providers, domain reputation, and responsible sending practices.",
        "Any third-party services, email infrastructure, APIs, or external tools required outside the agreed scope may be billed separately with mutual approval.",
        "Custom development outside the features mentioned in this proposal will be quoted separately.",
        "Pricing may be revised if the number of users, infrastructure requirements, sending volume, or project scope increases significantly.",
    ]
    for c in commercial:
        story.append(Paragraph(c, S["bullet"]))
    story.append(PageBreak())

    # 08 WHY SPRECTEX
    story.append(Paragraph("08  |  WHY SPRECTEX AI", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(
        "Sprectex AI is an AI solutions company focused on delivering practical, business-ready artificial "
        "intelligence and automation solutions for organizations at national and international levels.",
        S["body"],
    ))
    story.append(Paragraph("Our solutions combine:", S["body"]))
    for item in ["Artificial Intelligence", "Automation", "Software Engineering", "Business Workflows", "Data Intelligence"]:
        story.append(Paragraph(item, S["bullet"]))
    story.append(Paragraph(
        "Our goal is to help organizations reduce manual work, improve productivity, automate operations, "
        "and scale their businesses through intelligent technology.",
        S["body"],
    ))
    story.append(PageBreak())

    # 09 TERMS & CONDITIONS
    story.append(Paragraph("09  |  TERMS &amp; CONDITIONS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))

    client_infra_box = Table(
        [[Paragraph("CLIENT-PROVIDED INFRASTRUCTURE", S["highlight_box_title"])],
         [Paragraph(
             "<b>Hosting, domain registration, SSL certificates, email servers, SMTP services, "
             "third-party APIs, and all external service subscriptions are the responsibility of the client "
             "unless explicitly included in a signed Statement of Work.</b><br/><br/>"
             "Sprectex AI will configure and integrate the platform with client-approved infrastructure. "
             "All recurring costs for hosting, domains, email delivery services, and external APIs "
             "shall be borne by the client.",
             S["highlight_box_body"],
         )]],
        colWidths=[content_w],
        rowHeights=[10 * mm, 28 * mm],
    )
    client_infra_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (-1, 1), BLACK),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(client_infra_box)
    story.append(Spacer(1, 6 * mm))

    terms_sections = [
        ("Scope of Services",
         "Sprectex AI will deliver the AI-Powered Email Outreach & Sales Automation Platform as described "
         "in this proposal, including setup, configuration, onboarding, and the monthly subscription features listed."),
        ("Payment Terms", cur["payment_terms"]),
        ("Hosting & Domain",
         "The client is responsible for procuring and maintaining all hosting environments, cloud servers, "
         "domain names, DNS configuration, SSL certificates, and related infrastructure required to run the platform."),
        ("Email Infrastructure",
         "Business email accounts, SMTP relays, email service providers, domain authentication (SPF, DKIM, DMARC), "
         "and deliverability management are provided and maintained by the client unless otherwise agreed in writing."),
        ("External APIs & Third-Party Services",
         "Any external APIs, AI model APIs, CRM connectors, payment gateways, analytics tools, or third-party "
         "subscriptions required for the solution shall be procured, licensed, and paid for by the client. "
         "Sprectex AI will integrate approved services at the client's request."),
        ("Intellectual Property",
         "Upon full payment, the client receives rights to use the deployed platform and client-specific configuration. "
         "Sprectex AI retains ownership of its proprietary frameworks, core platform components, and reusable AI tooling."),
        ("Confidentiality",
         "Both parties agree to treat business information, customer data, campaign data, pricing, and technical "
         "documentation as confidential. An NDA may be executed prior to project commencement."),
        ("Data Protection",
         "The client is responsible for ensuring lawful use of contact data, consent for outreach, and compliance "
         "with applicable email marketing and data protection regulations in their operating regions."),
        ("Support & Maintenance",
         "Technical support is included in the monthly subscription for platform-related issues within the agreed scope. "
         "Infrastructure outages, email provider issues, or third-party API failures outside Sprectex AI's control "
         "are addressed with reasonable assistance but remain the client's operational responsibility."),
        ("Change Requests",
         "Features or scope changes beyond this proposal require a written change request and may be quoted separately."),
        ("Termination",
         "Either party may terminate the monthly subscription with written notice as defined in the formal agreement. "
         "Setup fees are non-refundable once implementation work has commenced."),
        ("Limitation of Liability",
         "Sprectex AI is not liable for email deliverability outcomes, third-party service downtime, domain reputation "
         "issues, or campaign results dependent on client-provided infrastructure and outreach practices."),
        ("Governing Agreement",
         "This proposal is a commercial offer. A formal contract or Statement of Work will be issued upon acceptance."),
    ]

    for title, body in terms_sections:
        story.append(Paragraph(title, S["sub_heading"]))
        story.append(Paragraph(body, S["body"]))

    story.append(PageBreak())

    # 10 NEXT STEPS
    story.append(Paragraph("10  |  NEXT STEPS", S["section_heading"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 4 * mm))
    steps = [
        "Confirm the proposal and scope of work.",
        "Finalize the required user and system requirements.",
        "Confirm email infrastructure requirements.",
        "Confirm hosting, domain, and external API arrangements (client-provided).",
        "Begin platform configuration.",
        "Complete onboarding and training.",
        "Launch the initial campaigns.",
        "Monitor performance and optimize campaigns.",
    ]
    for i, step in enumerate(steps, 1):
        story.append(Paragraph("<b>Step %d:</b> %s" % (i, step), S["bullet"]))

    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "We look forward to helping your organization scale its outreach and sales operations "
        "through AI-powered automation.",
        S["body"],
    ))
    story.append(Spacer(1, 8 * mm))

    cta_tbl = Table(
        [
            [Paragraph("READY TO GET STARTED?", S["highlight_box_title"])],
            [Paragraph(
                "<b>sales@sprectexai.com</b>  |  <b>www.sprectexai.com</b>  |  "
                "<b>+92 312 1135508</b>  |  <b>+92 320 2710923</b>",
                S["highlight_box_body"],
            )],
        ],
        colWidths=[content_w],
        rowHeights=[14 * mm, 16 * mm],
    )
    cta_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (-1, 1), BLACK),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.2, CRIMSON),
    ]))
    story.append(cta_tbl)
    story.append(Spacer(1, 10 * mm))

    story.append(Paragraph("Sincerely,", S["body"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("<b>Syeda Shamaim Shah</b>", S["sub_heading"]))
    story.append(Paragraph("Chief Executive Officer (CEO)<br/>Sprectex AI", S["body"]))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("sales@sprectexai.com  |  www.sprectexai.com", S["body"]))

    story.append(Spacer(1, 10 * mm))
    sig_tbl = Table(
        [[
            Paragraph("____________________________<br/><b>Authorized Representative</b><br/>Sprectex AI", S["body"]),
            Paragraph(
                "____________________________<br/><b>Client Representative</b><br/>"
                "Name: _________________<br/>Title: ________________<br/>Date: _________________",
                S["body"],
            ),
        ]],
        colWidths=[content_w / 2] * 2,
    )
    sig_tbl.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(sig_tbl)

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print("PDF generated: %s" % output_path)


if __name__ == "__main__":
    build_pdf(currency="pkr")
    build_pdf(currency="usd")
