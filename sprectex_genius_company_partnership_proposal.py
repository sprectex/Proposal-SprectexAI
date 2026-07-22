# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, Flowable,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUTPUT = os.path.join(
    _SCRIPT_DIR, "Sprectex_AI_Genius_Company_Strategic_Partnership_Proposal.pdf"
)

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
HEADER_TITLE = "Strategic Partnership Proposal -- Genius Company"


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
    c.line(20 * mm, PAGE_H * 0.40, PAGE_W - 20 * mm, PAGE_H * 0.40)
    c.line(20 * mm, PAGE_H * 0.22, PAGE_W - 20 * mm, PAGE_H * 0.22)
    c.setFillColor(CRIMSON)
    c.rect(18 * mm, PAGE_H * 0.38, 4 * mm, PAGE_H * 0.26, fill=1, stroke=0)
    c.rect(PAGE_W - 22 * mm, PAGE_H * 0.38, 4 * mm, PAGE_H * 0.26, fill=1, stroke=0)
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
    c.setFont("Helvetica", 7)
    c.setFillColor(HexColor("#CCCCCC"))
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 8 * mm, HEADER_TITLE)
    c.setFillColor(CRIMSON)
    c.rect(0, 0, 2.5 * mm, PAGE_H, fill=1, stroke=0)
    c.setFillColor(CHARCOAL)
    c.rect(0, 0, PAGE_W, 12 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, 12 * mm, PAGE_W, 1.5 * mm, fill=1, stroke=0)
    c.setFillColor(HexColor("#BBBBBB"))
    c.setFont("Helvetica", 7)
    c.drawString(18 * mm, 4.5 * mm, "www.sprectexai.com  |  sales@sprectexai.com  |  Confidential")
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
    s = {}
    s["cover_company"] = ParagraphStyle(
        "cover_company", fontName="Helvetica-Bold", fontSize=34, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=6, leading=40,
    )
    s["cover_tagline"] = ParagraphStyle(
        "cover_tagline", fontName="Helvetica", fontSize=11, textColor=HexColor("#CC8888"),
        alignment=TA_CENTER, spaceAfter=12, leading=16,
    )
    s["cover_title"] = ParagraphStyle(
        "cover_title", fontName="Helvetica-Bold", fontSize=15, textColor=WHITE,
        alignment=TA_CENTER, spaceBefore=6, spaceAfter=6, leading=22,
    )
    s["cover_subtitle"] = ParagraphStyle(
        "cover_subtitle", fontName="Helvetica-Bold", fontSize=11, textColor=CRIMSON,
        alignment=TA_CENTER, spaceAfter=6, leading=15,
    )
    s["cover_meta"] = ParagraphStyle(
        "cover_meta", fontName="Helvetica", fontSize=9.5, textColor=HexColor("#DDDDDD"),
        alignment=TA_CENTER, spaceAfter=3, leading=14,
    )
    s["section"] = ParagraphStyle(
        "section", fontName="Helvetica-Bold", fontSize=11, textColor=DARK_RED,
        spaceBefore=10, spaceAfter=4, leading=15,
    )
    s["sub"] = ParagraphStyle(
        "sub", fontName="Helvetica-Bold", fontSize=10, textColor=BLACK,
        spaceBefore=6, spaceAfter=3, leading=13,
    )
    s["body"] = ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_JUSTIFY, leading=14, spaceAfter=4,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        leading=13, spaceAfter=2, leftIndent=12,
    )
    s["highlight"] = ParagraphStyle(
        "highlight", fontName="Helvetica-Bold", fontSize=10, textColor=WHITE,
        alignment=TA_CENTER, leading=14,
    )
    s["highlight_sub"] = ParagraphStyle(
        "highlight_sub", fontName="Helvetica", fontSize=8.5, textColor=HexColor("#F2D6DC"),
        alignment=TA_CENTER, leading=12,
    )
    s["highlight_big"] = ParagraphStyle(
        "highlight_big", fontName="Helvetica-Bold", fontSize=13, textColor=WHITE,
        alignment=TA_CENTER, leading=17,
    )
    s["sig_header"] = ParagraphStyle(
        "sig_header", fontName="Helvetica-Bold", fontSize=9.5, textColor=WHITE,
        alignment=TA_CENTER, leading=12,
    )
    s["sig_line"] = ParagraphStyle(
        "sig_line", fontName="Helvetica", fontSize=9, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=17, spaceAfter=2,
    )
    s["toc_item"] = ParagraphStyle(
        "toc_item", fontName="Helvetica", fontSize=8.5, textColor=CHARCOAL, leading=14, leftIndent=12,
    )
    s["toc_number"] = ParagraphStyle(
        "toc_number", fontName="Helvetica-Bold", fontSize=8.5, textColor=DARK_RED, leading=14,
    )
    s["why_title"] = ParagraphStyle(
        "why_title", fontName="Helvetica-Bold", fontSize=9.5, textColor=WHITE, leading=13,
    )
    return s


def bullets(items, S):
    return [Paragraph("-  %s" % b, S["bullet"]) for b in items]


def section(num, title, parts, S):
    items = [Paragraph("%s.  %s" % (num, title), S["section"])]
    items.append(LineSeparator(thickness=1.0))
    items.append(Spacer(1, 2 * mm))
    items.extend(parts)
    return items


def highlight_box(title, body, S, width, big=False):
    tbl = Table(
        [
            [Paragraph(title, S["highlight_big"] if big else S["highlight"])],
            [Paragraph(body, S["highlight_sub"])],
        ],
        colWidths=[width],
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return tbl


def two_col_list(left_title, left_items, right_title, right_items, S, width):
    left = [Paragraph(left_title, S["why_title"])] + [
        Paragraph("-  %s" % i, ParagraphStyle(
            "lc", fontName="Helvetica", fontSize=8.5, textColor=TEXT_DARK, leading=12, leftIndent=4,
        )) for i in left_items
    ]
    right = [Paragraph(right_title, S["why_title"])] + [
        Paragraph("-  %s" % i, ParagraphStyle(
            "rc", fontName="Helvetica", fontSize=8.5, textColor=TEXT_DARK, leading=12, leftIndent=4,
        )) for i in right_items
    ]
    left_tbl = Table([[x] for x in left], colWidths=[width / 2 - 3 * mm])
    right_tbl = Table([[x] for x in right], colWidths=[width / 2 - 3 * mm])
    left_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GRAY),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    right_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (-1, -1), RED_TINT),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return Table([[left_tbl, right_tbl]], colWidths=[width / 2, width / 2])


def sig_block(header, lines, S, width, bg=DARK_RED):
    cells = [[Paragraph(header, S["sig_header"])]]
    for line in lines:
        cells.append([Paragraph(line, S["sig_line"])])
    tbl = Table(cells, colWidths=[width])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), bg),
        ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GRAY),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 1), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("BOX", (0, 0), (-1, -1), 0.8, HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 2, CRIMSON),
    ]))
    return tbl


def build_pdf(output_path=None):
    if output_path is None:
        output_path = DEFAULT_OUTPUT

    doc = SimpleDocTemplate(
        output_path, pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=22 * mm, bottomMargin=20 * mm,
    )
    S = build_styles()
    story = []
    w = PAGE_W - 36 * mm

    # COVER
    story.append(Spacer(1, 22 * mm))
    story.append(Paragraph("SPRECTEX AI", S["cover_company"]))
    story.append(Paragraph("Pioneer in Artificial Intelligence Solutions", S["cover_tagline"]))
    story.append(HRFlowable(width="75%", thickness=2, color=DARK_RED, spaceAfter=10, hAlign="CENTER"))
    story.append(Paragraph("STRATEGIC COLLABORATION PROPOSAL", S["cover_subtitle"]))
    story.append(Paragraph(
        "Strategic Business Development<br/>&amp; Market Expansion Partnership",
        S["cover_title"],
    ))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Proposed Partnership with <b>Genius Company</b>", S["cover_meta"]))
    story.append(Paragraph("Territory: <b>Federal Republic of Nigeria</b>", S["cover_meta"]))
    story.append(Paragraph("Prepared for: <b>Genius Company</b>  |  Prepared by: <b>Sprectex AI</b>", S["cover_meta"]))
    story.append(Paragraph("Date: <b>July 2026</b>", S["cover_meta"]))
    story.append(Spacer(1, 8 * mm))

    cover_box = Table(
        [
            [Paragraph("COLLABORATION FRAMEWORK", S["cover_subtitle"])],
            [Paragraph("30% One-Time  |  12% SaaS (1 Year)", S["highlight_big"])],
            [Paragraph(
                "90-Day Pilot  |  Nigeria Market Expansion  |  Non-Exclusive",
                S["cover_meta"],
            )],
        ],
        colWidths=[w * 0.88],
        rowHeights=[11 * mm, 15 * mm, 10 * mm],
        hAlign="CENTER",
    )
    cover_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
    ]))
    story.append(cover_box)
    story.append(Spacer(1, 12 * mm))

    contact = Table(
        [[
            Paragraph("www.sprectexai.com", S["cover_meta"]),
            Paragraph("sales@sprectexai.com", S["cover_meta"]),
            Paragraph("Confidential Collaboration Document", S["cover_meta"]),
        ]],
        colWidths=[w / 3] * 3,
    )
    contact.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CHARCOAL),
        ("LINEABOVE", (0, 0), (-1, 0), 2, DARK_RED),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(contact)
    story.append(PageBreak())

    # TOC
    story.append(Paragraph("TABLE OF CONTENTS", S["section"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 3 * mm))
    toc = [
        "Executive Summary", "About Sprectex AI", "Sprectex AI Leadership",
        "Proposed Partnership with Genius Company", "Initial Territory",
        "Role of Genius Company", "Sprectex AI Responsibilities",
        "Product Catalogue and Commercial Information", "Pricing and Commercial Control",
        "Lead Registration and Attribution", "Proposed Commission Structure",
        "Recurring Revenue and Subscription Commission", "Payment Condition",
        "Client Payment Management", "Deployment Timelines",
        "Product Training and Demonstrations", "Marketing and Branding",
        "Intellectual Property Ownership", "Confidentiality", "Exclusivity",
        "Initial Partnership Period", "Performance Review", "Termination",
        "Proposed Next Steps", "Strategic Vision", "Conclusion &amp; Acceptance",
    ]
    toc_rows = [
        [Paragraph("%02d" % (i + 1), S["toc_number"]), Paragraph(t, S["toc_item"])]
        for i, t in enumerate(toc)
    ]
    toc_tbl = Table(toc_rows, colWidths=[14 * mm, w - 14 * mm])
    toc_tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("LINEAFTER", (0, 0), (0, -1), 1.5, DARK_RED),
    ]))
    story.append(toc_tbl)
    story.append(PageBreak())

    # 1 EXECUTIVE SUMMARY
    story.extend(section("1", "EXECUTIVE SUMMARY", [
        SideBarParagraph(
            "Sprectex AI sincerely appreciates the opportunity to engage with <b>Genius Company</b> and the "
            "leadership of its organization following the executive meeting and product presentation.<br/><br/>"
            "We highly value the interest expressed by Genius Company in representing and expanding Sprectex AI's "
            "AI-powered solutions across <b>Nigeria</b> and potentially the wider West African market.<br/><br/>"
            "Based on the discussions held, Sprectex AI recognizes a strong potential for collaboration between "
            "both organizations.",
            S["body"],
        ),
        Spacer(1, 3 * mm),
        Paragraph(
            "Nigeria represents a significant and growing market for Artificial Intelligence adoption across industries including:",
            S["body"],
        ),
    ] + bullets([
        "Banking and Financial Services", "Telecommunications", "Manufacturing", "Healthcare",
        "Logistics", "Warehousing", "Retail", "Recruitment", "Education", "Sports",
        "Government", "Enterprise Automation",
    ], S) + [
        Paragraph(
            "Sprectex AI is open to establishing a structured strategic business development relationship with "
            "Genius Company for market expansion, client development and commercial growth.",
            S["body"],
        ),
        Paragraph(
            "To ensure a sustainable, transparent and mutually beneficial partnership, both parties must clearly define "
            "territory, roles, lead ownership, commission structure, recurring revenue, pricing authority, client "
            "management, technical responsibilities, IP ownership, confidentiality, exclusivity, performance "
            "expectations and termination rights.",
            S["body"],
        ),
        Paragraph(
            "This proposal provides the initial commercial and strategic framework for further discussion and formal agreement.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 2 ABOUT
    story.extend(section("2", "ABOUT SPRECTEX AI", [
        Paragraph(
            "Sprectex AI is an Artificial Intelligence technology company focused on developing and delivering "
            "AI-powered software, automation, Computer Vision and intelligent business solutions.",
            S["body"],
        ),
        Paragraph(
            "Our mission is to help organizations adopt practical and scalable Artificial Intelligence solutions "
            "that improve decision-making, operational efficiency and business performance.",
            S["body"],
        ),
        Paragraph("Our areas of expertise include:", S["body"]),
        Paragraph("Artificial Intelligence", S["sub"]),
    ] + bullets([
        "AI-powered software solutions", "Generative AI solutions", "Agentic AI systems",
        "Intelligent automation", "AI-powered business applications",
    ], S) + [
        Paragraph("Computer Vision", S["sub"]),
    ] + bullets([
        "Video analytics", "Object detection", "Activity recognition",
        "Real-time visual intelligence", "Camera-based AI solutions",
    ], S) + [
        Paragraph("Sports AI", S["sub"]),
    ] + bullets([
        "Cricket video analytics", "Player performance analysis", "Ball and player tracking",
        "Training session analytics", "Match intelligence", "Sports performance insights",
    ], S) + [
        Paragraph("Business AI Solutions", S["sub"]),
    ] + bullets([
        "AI Recruitment Systems", "AI Supply Chain Forecasting", "Inventory Intelligence",
        "Enterprise Automation", "AI Customer Engagement", "AI Business Assistants",
    ], S) + [
        Paragraph(
            "Sprectex AI develops both ready-to-deploy solutions and customized AI systems based on the "
            "specific requirements of enterprise clients.",
            S["body"],
        ),
    ], S))

    # 3 LEADERSHIP
    story.extend(section("3", "SPRECTEX AI LEADERSHIP", [
        Paragraph("Chief Executive Officer -- Syeda Shamaim Fatima", S["sub"]),
        Paragraph(
            "Responsible for the strategic leadership, organizational direction and overall business growth of Sprectex AI.",
            S["body"],
        ),
        Paragraph("Chief Artificial Intelligence Officer -- Muhammad Danish Khan", S["sub"]),
        Paragraph("Responsible for:", S["body"]),
    ] + bullets([
        "Artificial Intelligence strategy", "Technical innovation", "AI product development",
        "Computer Vision solutions", "AI architecture", "Technical demonstrations",
        "Product research and development", "Technical validation", "AI solution deployment strategy",
    ], S) + [
        Paragraph("Strategic Business Development &amp; Commercial Team", S["sub"]),
        Paragraph("Supports:", S["body"]),
    ] + bullets([
        "International market expansion", "Strategic partnerships", "Client acquisition",
        "Enterprise sales", "Product commercialization", "Market development",
    ], S) + [
        Paragraph(
            "All commercial partnerships and strategic relationships remain subject to approval by "
            "authorized representatives of Sprectex AI.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 4 PARTNERSHIP
    story.extend(section("4", "PROPOSED PARTNERSHIP WITH GENIUS COMPANY", [
        Paragraph("Sprectex AI proposes establishing a structured:", S["body"]),
        highlight_box(
            "STRATEGIC BUSINESS DEVELOPMENT &amp; MARKET EXPANSION PARTNERSHIP",
            "With Genius Company for the Nigerian market.",
            S, w, big=True,
        ),
        Spacer(1, 3 * mm),
        Paragraph("The initial purpose of this partnership shall be:", S["body"]),
    ] + bullets([
        "Market entry", "Business development", "Lead generation", "Client introductions",
        "Product promotion", "Enterprise opportunity development", "Strategic market expansion",
    ], S) + [
        Paragraph(
            "Genius Company may act as a local business development and market expansion partner for Sprectex AI.",
            S["body"],
        ),
        Paragraph("This relationship shall <b>not</b> constitute:", S["body"]),
    ] + bullets([
        "Ownership partnership", "Equity partnership", "Shareholding arrangement",
        "Joint ownership of Sprectex AI", "Joint ownership of Sprectex AI products",
        "Transfer of intellectual property", "Transfer of company control",
    ], S) + [
        Paragraph(
            "Sprectex AI shall retain full ownership and control over its business, products, technology, "
            "intellectual property and global operations.",
            S["body"],
        ),
    ], S))

    # 5 TERRITORY
    story.extend(section("5", "INITIAL TERRITORY", [
        Paragraph("The initial territory of the proposed partnership shall be:", S["body"]),
        highlight_box("FEDERAL REPUBLIC OF NIGERIA", "Initial collaboration territory.", S, w, big=True),
        Spacer(1, 3 * mm),
        Paragraph("The partnership may focus on identifying and developing opportunities across:", S["body"]),
    ] + bullets([
        "Lagos", "Abuja", "Port Harcourt", "Kano", "Ibadan",
        "Other major commercial and industrial regions",
    ], S) + [
        Paragraph(
            "Expansion into additional West African countries may be considered in the future based on business "
            "performance, market development, client acquisition, strategic alignment and mutual written agreement.",
            S["body"],
        ),
        Paragraph(
            "No automatic territorial rights shall be created outside Nigeria unless separately agreed in writing.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 6 ROLE OF GENIUS
    story.extend(section("6", "ROLE OF GENIUS COMPANY", [
        Paragraph("Genius Company may support Sprectex AI through:", S["body"]),
        Paragraph("Business Development", S["sub"]),
    ] + bullets([
        "Identifying potential clients", "Generating qualified leads",
        "Introducing Sprectex AI to organizations", "Arranging meetings",
        "Supporting commercial discussions", "Identifying enterprise opportunities",
    ], S) + [
        Paragraph("Market Development", S["sub"]),
    ] + bullets([
        "Understanding local market requirements", "Identifying industry-specific AI opportunities",
        "Supporting market positioning", "Developing local business relationships",
        "Supporting client engagement",
    ], S) + [
        Paragraph("Sales Support", S["sub"]),
    ] + bullets([
        "Presenting approved marketing materials", "Introducing Sprectex AI products",
        "Supporting initial client communication", "Coordinating product demonstrations",
    ], S) + [
        Paragraph("Strategic Expansion -- Genius Company may help explore opportunities in:", S["sub"]),
    ] + bullets([
        "Banking", "Telecommunications", "Manufacturing", "Healthcare", "Logistics",
        "Warehousing", "Retail", "Recruitment", "Education", "Government", "Sports",
        "Enterprise Automation",
    ], S), S))

    # 7 SPRECTEX RESPONSIBILITIES
    story.extend(section("7", "SPRECTEX AI RESPONSIBILITIES", [
        Paragraph("Sprectex AI shall provide appropriate support for approved opportunities, including:", S["body"]),
    ] + bullets([
        "Product information", "Company presentations", "Marketing materials",
        "Product demonstrations", "Technical presentations", "Product documentation",
        "Technical clarification", "Proposal support", "Solution design", "Deployment planning",
    ], S) + [
        Paragraph("Where necessary, Sprectex AI may participate directly in:", S["body"]),
    ] + bullets([
        "Client meetings", "Technical demonstrations", "Solution discussions",
        "Commercial negotiations", "Contract finalization",
    ], S) + [
        Paragraph(
            "Sprectex AI shall retain control over all technical and commercial commitments.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 8 CATALOGUE
    story.extend(section("8", "PRODUCT CATALOGUE AND COMMERCIAL INFORMATION", [
        Paragraph("Sprectex AI may provide Genius Company with approved commercial materials including:", S["body"]),
    ] + bullets([
        "Product catalogue", "Product descriptions", "Product packages", "Licensing models",
        "Pricing guidelines", "Product presentations", "Demonstration videos",
        "Case studies", "Sales materials",
    ], S) + [
        Paragraph(
            "All pricing and commercial information shall be considered confidential. Genius Company shall not "
            "independently alter or publicly publish official pricing without written approval from Sprectex AI.",
            S["body"],
        ),
    ], S))

    # 9 PRICING
    story.extend(section("9", "PRICING AND COMMERCIAL CONTROL", [
        Paragraph("Sprectex AI shall retain final authority over:", S["body"]),
    ] + bullets([
        "Product pricing", "Project pricing", "Discounts", "Licensing", "Subscription pricing",
        "Project scope", "Technical commitments", "Payment terms", "Contract terms",
    ], S) + [
        Paragraph("Genius Company may discuss commercial opportunities but shall not:", S["body"]),
    ] + bullets([
        "Offer unauthorized discounts", "Guarantee pricing", "Modify product scope",
        "Guarantee technical performance", "Sign contracts on behalf of Sprectex AI",
    ], S) + [
        Paragraph("All final commercial agreements shall be approved by Sprectex AI.", S["body"]),
    ], S))

    # 10 LEAD REGISTRATION
    story.extend(section("10", "LEAD REGISTRATION AND ATTRIBUTION", [
        Paragraph(
            "To ensure transparency, Genius Company shall formally submit potential client opportunities to Sprectex AI.",
            S["body"],
        ),
        Paragraph("Each opportunity should include:", S["body"]),
    ] + bullets([
        "Client organization", "Industry", "Contact person", "Position",
        "Contact information", "Proposed solution", "Date of introduction",
    ], S) + [
        Paragraph(
            "Sprectex AI shall review and confirm whether the opportunity qualifies as a partner-introduced opportunity.",
            S["body"],
        ),
        Paragraph("Commission shall only apply to opportunities that are:", S["body"]),
    ] + bullets([
        "Properly introduced",
        "Accepted by Sprectex AI",
        "Materially developed through the partnership",
        "Successfully converted into a paid commercial engagement",
    ], S) + [
        Paragraph(
            "Existing clients, pre-existing leads or opportunities already under discussion with Sprectex AI "
            "shall not automatically qualify for partner commission.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 11 COMMISSION
    story.extend(section("11", "PROPOSED COMMISSION STRUCTURE", [
        Paragraph(
            "Sprectex AI proposes a clear, fixed commission structure for Genius Company on eligible "
            "opportunities that are properly introduced, accepted, materially developed through the "
            "partnership, and successfully converted into paid commercial engagements.",
            S["body"],
        ),
        Spacer(1, 3 * mm),
        highlight_box(
            "ONE-TIME PROJECT SALES -- 30% COMMISSION",
            "On each eligible one-time / project-based sale, Genius Company shall receive "
            "<b>30%</b> of the first successful payment received by Sprectex AI from that client. "
            "Sprectex AI retains the remaining <b>70%</b>. This is a one-time commission only.",
            S, w, big=True,
        ),
        Spacer(1, 3 * mm),
        Paragraph("Key terms for one-time sales:", S["body"]),
    ] + bullets([
        "Commission rate: <b>30%</b> to Genius Company on each eligible paid sale",
        "Applies to one-time project payments and first successful client payment only",
        "Sprectex AI retains <b>70%</b> of the eligible one-time payment",
        "No further one-time commission on the same sale after the initial payment is commissioned",
        "Commission is payable only after Sprectex AI has actually received and cleared the client payment",
    ], S), S))

    # 12 RECURRING
    story.extend(section("12", "RECURRING REVENUE AND SUBSCRIPTION COMMISSION", [
        Paragraph(
            "For eligible monthly SaaS / subscription-based solutions introduced by Genius Company, "
            "Sprectex AI agrees to the following recurring commission structure:",
            S["body"],
        ),
        Spacer(1, 3 * mm),
        highlight_box(
            "MONTHLY SAAS COMMISSION -- 12% FOR ONE YEAR ONLY",
            "Genius Company shall receive <b>12%</b> of each monthly SaaS subscription payment "
            "received and cleared by Sprectex AI from the introduced client, for a maximum period of "
            "<b>twelve (12) months</b> from the start of that client's paid subscription.",
            S, w, big=True,
        ),
        Spacer(1, 3 * mm),
        Paragraph("Key terms for SaaS / monthly subscription commission:", S["body"]),
    ] + bullets([
        "Commission rate: <b>12%</b> of each monthly SaaS payment",
        "Duration: <b>one year (12 months) only</b> from the client's subscription start",
        "After the 12-month period ends, no further SaaS commission shall be payable to Genius Company on that client",
        "Commission applies only to monthly subscription fees actually received and cleared by Sprectex AI",
        "No unlimited or lifetime recurring commission shall apply",
    ], S) + [
        Paragraph(
            "Any commission on renewals after the one-year period, upgrades, additional services, "
            "additional products or new projects shall not automatically apply and shall require "
            "separate written agreement from Sprectex AI.",
            S["body"],
        ),
        highlight_box(
            "SUMMARY",
            "<b>One-time sales:</b> 30% once per eligible sale.<br/>"
            "<b>Monthly SaaS:</b> 12% each month for 12 months only.",
            S, w,
        ),
    ], S))

    # 13 PAYMENT CONDITION
    story.extend(section("13", "PAYMENT CONDITION", [
        Paragraph("All commissions shall become payable only after:", S["body"]),
    ] + bullets([
        "The client has paid Sprectex AI",
        "The payment has been successfully received",
        "The payment has cleared",
        "The transaction is not subject to refund, chargeback or dispute",
    ], S) + [
        Paragraph("No commission shall be payable merely because:", S["body"]),
    ] + bullets([
        "A proposal was submitted", "A contract was signed", "An invoice was issued",
        "A client verbally agreed", "A client promised future payment",
    ], S) + [
        Paragraph(
            "If the client pays in installments, the applicable commission shall be paid proportionally "
            "as payments are received and cleared by Sprectex AI.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 14 CLIENT PAYMENT
    story.extend(section("14", "CLIENT PAYMENT MANAGEMENT", [
        Paragraph("All client payments shall be made directly to:", S["body"]),
    ] + bullets([
        "Sprectex AI; or",
        "An officially authorized payment channel approved by Sprectex AI",
    ], S) + [
        Paragraph(
            "Genius Company shall not independently collect or hold client payments on behalf of Sprectex AI "
            "unless specifically authorized in writing.",
            S["body"],
        ),
    ], S))

    # 15 DEPLOYMENT
    story.extend(section("15", "DEPLOYMENT TIMELINES", [
        Paragraph(
            "Sprectex AI shall provide estimated deployment timelines based on the technical scope of each project.",
            S["body"],
        ),
        Paragraph("Deployment timelines may depend on:", S["body"]),
    ] + bullets([
        "Client requirements", "Data availability", "Hardware infrastructure",
        "Camera infrastructure", "API integrations", "System integrations",
        "Customization requirements", "Client approvals", "Technical environment",
    ], S) + [
        Paragraph(
            "Indicative timelines shall be provided during the proposal stage. All final deployment timelines "
            "shall be agreed based on the approved project scope.",
            S["body"],
        ),
    ], S))

    # 16 TRAINING
    story.extend(section("16", "PRODUCT TRAINING AND DEMONSTRATIONS", [
        Paragraph("Sprectex AI is open to conducting:", S["body"]),
    ] + bullets([
        "Product demonstrations", "Technical training sessions",
        "Sales enablement sessions", "Product update meetings",
    ], S) + [
        Paragraph(
            "These sessions may be arranged weekly, monthly, or as required by active commercial opportunities. "
            "The frequency shall be mutually coordinated based on business requirements.",
            S["body"],
        ),
    ], S))

    # 17 MARKETING
    story.extend(section("17", "MARKETING AND BRANDING", [
        Paragraph(
            "Genius Company may use approved Sprectex AI marketing materials for legitimate business development purposes.",
            S["body"],
        ),
        Paragraph("All use of Sprectex AI logo, company name, product names, marketing materials and product claims "
                  "shall remain subject to Sprectex AI brand guidelines.", S["body"]),
        Paragraph("Genius Company shall not make unauthorized public claims regarding:", S["body"]),
    ] + bullets([
        "Product capabilities", "Pricing", "Client results",
        "Technical performance", "Partnerships", "Exclusivity",
    ], S), S))
    story.append(PageBreak())

    # 18 IP
    story.extend(section("18", "INTELLECTUAL PROPERTY OWNERSHIP", [
        Paragraph(
            "All intellectual property related to Sprectex AI shall remain exclusively owned by Sprectex AI.",
            S["body"],
        ),
        Paragraph("This includes:", S["body"]),
    ] + bullets([
        "Source code", "AI models", "Algorithms", "Software", "Computer Vision systems",
        "Databases", "Product designs", "Technology", "Documentation",
        "Trademarks", "Logos", "Trade secrets", "Business processes",
    ], S) + [
        Paragraph(
            "Nothing in this partnership shall transfer ownership of Sprectex AI's intellectual property to Genius Company.",
            S["body"],
        ),
    ], S))

    # 19 CONFIDENTIALITY
    story.extend(section("19", "CONFIDENTIALITY", [
        Paragraph("Both parties shall protect confidential business and technical information.", S["body"]),
        Paragraph("Confidential information may include:", S["body"]),
    ] + bullets([
        "Product information", "Technical data", "Source code", "Pricing",
        "Client information", "Business strategy", "Financial information",
        "Commercial terms", "Product roadmap",
    ], S) + [
        Paragraph(
            "Confidential information shall not be shared with unauthorized third parties.",
            S["body"],
        ),
    ], S))

    # 20 EXCLUSIVITY
    story.extend(section("20", "EXCLUSIVITY", [
        Paragraph("The initial partnership shall be <b>non-exclusive</b>.", S["body"]),
        Paragraph(
            "Sprectex AI may work with other organizations, representatives or partners in Nigeria unless "
            "specific exclusivity is formally agreed in writing.",
            S["body"],
        ),
        Paragraph(
            "Performance-based exclusivity may be considered in the future based on closed business, "
            "qualified opportunities, market activity, revenue generation and strategic contribution.",
            S["body"],
        ),
        Paragraph("Any exclusivity agreement shall define:", S["body"]),
    ] + bullets([
        "Territory", "Duration", "Performance targets",
        "Minimum activity requirements", "Termination conditions",
    ], S), S))

    # 21 PILOT
    story.extend(section("21", "INITIAL PARTNERSHIP PERIOD", [
        Paragraph("Sprectex AI proposes an initial:", S["body"]),
        highlight_box(
            "90-DAY PILOT PARTNERSHIP PERIOD",
            "Both parties evaluate market opportunities, client introductions, sales activities, "
            "product demand, commercial potential, technical requirements and business performance.",
            S, w, big=True,
        ),
        Spacer(1, 3 * mm),
        Paragraph(
            "Following the pilot period, both parties may mutually agree to enter into a longer-term partnership agreement.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 22 PERFORMANCE
    story.extend(section("22", "PERFORMANCE REVIEW", [
        Paragraph("During the partnership period, both parties may review:", S["body"]),
    ] + bullets([
        "Number of qualified leads", "Number of client meetings", "Number of proposals",
        "Number of demonstrations", "Number of closed projects", "Revenue generated",
        "Market development progress",
    ], S) + [
        Paragraph(
            "This review will help determine the future structure of the partnership.",
            S["body"],
        ),
    ], S))

    # 23 TERMINATION
    story.extend(section("23", "TERMINATION", [
        Paragraph(
            "Either party may terminate the partnership by providing written notice as defined in the final agreement.",
            S["body"],
        ),
        Paragraph("Immediate termination may occur in cases involving:", S["body"]),
    ] + bullets([
        "Fraud", "Misrepresentation", "Unauthorized commitments", "Confidentiality breach",
        "Misuse of intellectual property", "Brand misuse", "Serious misconduct",
    ], S) + [
        Paragraph(
            "Following termination, previously approved and eligible commissions shall be handled according "
            "to the agreed commercial terms. No new commission rights shall automatically arise after termination.",
            S["body"],
        ),
    ], S))

    # 24 NEXT STEPS
    story.extend(section("24", "PROPOSED NEXT STEPS", [
        Paragraph("<b>Step 1:</b> Mutual confirmation of strategic alignment.", S["bullet"]),
        Paragraph("<b>Step 2:</b> Genius Company shares the initial target organizations and industries in Nigeria.", S["bullet"]),
        Paragraph("<b>Step 3:</b> Sprectex AI provides approved product and marketing materials.", S["bullet"]),
        Paragraph(
            "<b>Step 4:</b> Both parties finalize commission structure, recurring revenue model, territory, "
            "lead attribution and performance expectations.",
            S["bullet"],
        ),
        Paragraph("<b>Step 5:</b> Both parties execute a formal partnership agreement.", S["bullet"]),
        Paragraph("<b>Step 6:</b> The 90-day pilot business development phase begins.", S["bullet"]),
        Paragraph("<b>Step 7:</b> A performance review is conducted after the initial period.", S["bullet"]),
    ], S))

    # 25 VISION
    story.extend(section("25", "STRATEGIC VISION", [
        Paragraph(
            "Sprectex AI believes that the Nigerian and wider African markets present significant opportunities "
            "for Artificial Intelligence adoption.",
            S["body"],
        ),
        Paragraph(
            "Through a structured partnership with Genius Company, both organizations may work together to:",
            S["body"],
        ),
    ] + bullets([
        "Introduce advanced AI solutions to Nigerian businesses",
        "Support organizations in their digital transformation",
        "Develop AI adoption opportunities",
        "Build long-term enterprise relationships",
        "Expand the use of Computer Vision and Agentic AI",
        "Create value across multiple industries",
    ], S) + [
        Paragraph(
            "Sprectex AI is committed to exploring this opportunity in a professional, transparent and "
            "mutually beneficial manner.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 26 CONCLUSION
    story.extend(section("26", "CONCLUSION", [
        Paragraph(
            "Sprectex AI appreciates the strategic vision presented by Genius Company and recognizes the "
            "potential for a valuable long-term business relationship.",
            S["body"],
        ),
        Paragraph(
            "We are aligned in principle with the objective of expanding Sprectex AI's presence in Nigeria "
            "and potentially across West Africa.",
            S["body"],
        ),
        Paragraph(
            "However, the long-term success of this partnership will depend on clear commercial structures, "
            "transparent lead attribution, defined responsibilities, sustainable commission arrangements and "
            "mutual protection of both organizations' interests.",
            S["body"],
        ),
        Paragraph(
            "Sprectex AI is open to proceeding with formal partnership discussions and looks forward to "
            "mutually finalizing the commercial and strategic terms.",
            S["body"],
        ),
    ], S))

    story.append(Spacer(1, 6 * mm))
    accept = Table(
        [[Paragraph("ACCEPTANCE", S["highlight"])],
         [Paragraph(
             "By signing below, both parties confirm that they have read, understood and agreed to explore "
             "this Strategic Business Development &amp; Market Expansion Partnership under the framework "
             "outlined in this proposal.",
             S["highlight_sub"],
         )]],
        colWidths=[w],
        rowHeights=[8 * mm, 14 * mm],
    )
    accept.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (-1, 1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.2, CRIMSON),
    ]))
    story.append(accept)
    story.append(Spacer(1, 8 * mm))

    story.append(sig_block("FOR SPRECTEX AI -- CHIEF EXECUTIVE OFFICER", [
        "Name: <b>Syeda Shamaim Fatima</b>",
        "Designation: <b>Chief Executive Officer</b>",
        "Signature: ____________________________________",
        "Date: _________________________________________",
    ], S, w))
    story.append(Spacer(1, 5 * mm))
    story.append(sig_block("FOR SPRECTEX AI -- CHIEF ARTIFICIAL INTELLIGENCE OFFICER", [
        "Name: <b>Muhammad Danish Khan</b>",
        "Designation: <b>Chief Artificial Intelligence Officer</b>",
        "Signature: ____________________________________",
        "Date: _________________________________________",
    ], S, w, bg=BLACK))
    story.append(Spacer(1, 5 * mm))
    story.append(sig_block("FOR GENIUS COMPANY", [
        "Name: <b>Gesus</b>",
        "Designation: <b>Chief Executive Officer</b>",
        "Company: <b>Genius Company</b>",
        "Signature: ____________________________________",
        "Date: _________________________________________",
    ], S, w, bg=CRIMSON))

    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(width="100%", thickness=1, color=DARK_RED, spaceAfter=4))
    story.append(Paragraph(
        "<font color='#888888' size='8'>(c) Sprectex AI  |  All Rights Reserved  |  "
        "Confidential Collaboration Document -- intended for Genius Company and Sprectex AI.</font>",
        ParagraphStyle(
            "fn", fontName="Helvetica", fontSize=8, textColor=HexColor("#888888"),
            alignment=TA_CENTER, leading=11,
        ),
    ))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print("PDF generated: %s" % output_path)


if __name__ == "__main__":
    build_pdf()
