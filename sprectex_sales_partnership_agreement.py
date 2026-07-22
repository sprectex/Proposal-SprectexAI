# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, Flowable,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUTPUT = os.path.join(_SCRIPT_DIR, "Sprectex_AI_Sales_Partnership_Agreement.pdf")

BLACK = HexColor("#0A0A0A")
CHARCOAL = HexColor("#141414")
LIGHT_GRAY = HexColor("#F2F2F2")
RED_TINT = HexColor("#FBEAEE")
DARK_RED = HexColor("#7A0019")
CRIMSON = HexColor("#B8002E")
WHITE = colors.white
TEXT_DARK = HexColor("#1A1A1A")

PAGE_W, PAGE_H = A4


def draw_page(c, doc):
    c.saveState()
    page_num = c.getPageNumber()

    c.setFillColor(BLACK)
    c.rect(0, PAGE_H - 14 * mm, PAGE_W, 14 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, PAGE_H - 16 * mm, PAGE_W, 2 * mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(18 * mm, PAGE_H - 9.5 * mm, "SPRECTEX AI")
    c.setFont("Helvetica", 8)
    c.setFillColor(HexColor("#CCCCCC"))
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 9.5 * mm, "Sales Partnership Agreement")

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


def build_styles():
    s = {}
    s["doc_title"] = ParagraphStyle(
        "doc_title", fontName="Helvetica-Bold", fontSize=22, textColor=DARK_RED,
        alignment=TA_CENTER, spaceAfter=4, leading=28,
    )
    s["doc_subtitle"] = ParagraphStyle(
        "doc_subtitle", fontName="Helvetica", fontSize=9.5, textColor=HexColor("#666666"),
        alignment=TA_CENTER, spaceAfter=10, leading=14,
    )
    s["party_label"] = ParagraphStyle(
        "party_label", fontName="Helvetica-Bold", fontSize=9, textColor=DARK_RED,
        alignment=TA_LEFT, spaceAfter=2, leading=12,
    )
    s["party_body"] = ParagraphStyle(
        "party_body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=14, spaceAfter=2,
    )
    s["section"] = ParagraphStyle(
        "section", fontName="Helvetica-Bold", fontSize=11, textColor=DARK_RED,
        spaceBefore=10, spaceAfter=4, leading=15,
    )
    s["body"] = ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_JUSTIFY, leading=14, spaceAfter=4,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        leading=14, spaceAfter=2, leftIndent=12, bulletIndent=0,
    )
    s["highlight"] = ParagraphStyle(
        "highlight", fontName="Helvetica-Bold", fontSize=10, textColor=WHITE,
        alignment=TA_CENTER, leading=14,
    )
    s["highlight_sub"] = ParagraphStyle(
        "highlight_sub", fontName="Helvetica", fontSize=8.5, textColor=HexColor("#F2D6DC"),
        alignment=TA_CENTER, leading=12,
    )
    s["sig_header"] = ParagraphStyle(
        "sig_header", fontName="Helvetica-Bold", fontSize=10, textColor=WHITE,
        alignment=TA_CENTER, leading=13,
    )
    s["sig_line"] = ParagraphStyle(
        "sig_line", fontName="Helvetica", fontSize=9, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=18, spaceAfter=3,
    )
    s["intro"] = ParagraphStyle(
        "intro", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_JUSTIFY, leading=15, spaceAfter=6,
    )
    return s


def section_block(number, title, body_parts, S):
    items = [Paragraph("%s.  %s" % (number, title), S["section"])]
    items.append(LineSeparator(thickness=1.0))
    items.append(Spacer(1, 2 * mm))
    for part in body_parts:
        items.append(part)
    return KeepTogether(items)


def build_pdf(output_path=None):
    if output_path is None:
        output_path = DEFAULT_OUTPUT

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=22 * mm,
        bottomMargin=20 * mm,
    )

    S = build_styles()
    story = []
    content_w = PAGE_W - 36 * mm

    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("SALES PARTNERSHIP AGREEMENT", S["doc_title"]))
    story.append(Paragraph(
        "Confidential Commercial Document  |  Sprectex AI",
        S["doc_subtitle"],
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=DARK_RED, spaceAfter=8, spaceBefore=2))
    story.append(Spacer(1, 3 * mm))

    story.append(Paragraph(
        'This Sales Partnership Agreement ("Agreement") is entered into between:',
        S["intro"],
    ))
    story.append(Spacer(1, 3 * mm))

    party_tbl = Table(
        [[
            Paragraph("PRODUCT OWNER", S["party_label"]),
            Paragraph("SALES PARTNER", S["party_label"]),
        ], [
            Paragraph(
                "<b>Sprectex AI</b><br/>"
                "Sole owner of all products, software,<br/>"
                "intellectual property, and brand assets.",
                S["party_body"],
            ),
            Paragraph(
                "_________________________________<br/><br/>"
                "Name of Sales Partner / Company",
                S["party_body"],
            ),
        ]],
        colWidths=[content_w / 2 - 2 * mm, content_w / 2 - 2 * mm],
    )
    party_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), BLACK),
        ("BACKGROUND", (1, 0), (1, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (0, 1), LIGHT_GRAY),
        ("BACKGROUND", (1, 1), (1, 1), RED_TINT),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 1), (-1, 1), 10),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOX", (0, 0), (-1, -1), 0.6, HexColor("#CCCCCC")),
        ("LINEAFTER", (0, 0), (0, -1), 0.6, HexColor("#CCCCCC")),
    ]))
    story.append(party_tbl)
    story.append(Spacer(1, 6 * mm))

    commission_box = Table(
        [
            [Paragraph("COMMISSION STRUCTURE", S["highlight"])],
            [Paragraph(
                "Sales Partner receives <b>32%</b> one-time commission on the first successful payment only.  "
                "Sprectex AI retains <b>68%</b>.  No commission beyond the first sale.  "
                "After <b>15 successful sales</b>, commission may increase as per team discussion.",
                S["highlight_sub"],
            )],
        ],
        colWidths=[content_w],
        rowHeights=[9 * mm, 16 * mm],
    )
    commission_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(commission_box)
    story.append(Spacer(1, 5 * mm))

    story.append(section_block("1", "PURPOSE", [
        Paragraph(
            "The purpose of this Agreement is to define the terms under which the Sales Partner will "
            "market and sell products developed and owned by Sprectex AI, including but not limited to "
            "<b>AI Recruiter</b>, <b>AI-powered Supply Chain solutions</b>, and any other current or future "
            "products developed by Sprectex AI.",
            S["body"],
        ),
    ], S))

    story.append(section_block("2", "OWNERSHIP", [
        Paragraph("Sprectex AI shall remain the sole and exclusive owner of:", S["body"]),
        Paragraph("-  All software, products, and services.", S["bullet"]),
        Paragraph("-  Source code and intellectual property.", S["bullet"]),
        Paragraph("-  AI models, algorithms, databases, and technology.", S["bullet"]),
        Paragraph("-  Brand name, trademarks, logos, and marketing assets.", S["bullet"]),
        Paragraph("-  Customer platform and infrastructure.", S["bullet"]),
        Spacer(1, 2 * mm),
        Paragraph(
            "Nothing in this Agreement shall transfer any ownership, equity, or intellectual property "
            "rights to the Sales Partner.",
            S["body"],
        ),
    ], S))

    story.append(section_block("3", "ROLE OF THE SALES PARTNER", [
        Paragraph("The Sales Partner's responsibility is limited to:", S["body"]),
        Paragraph("-  Marketing and promoting the products.", S["bullet"]),
        Paragraph("-  Identifying potential customers.", S["bullet"]),
        Paragraph("-  Assisting in closing sales.", S["bullet"]),
        Paragraph("-  Maintaining professional communication with prospective clients.", S["bullet"]),
        Spacer(1, 2 * mm),
        Paragraph(
            "The Sales Partner is <b>not authorized</b> to modify the product, make technical commitments, "
            "or represent ownership of Sprectex AI.",
            S["body"],
        ),
    ], S))

    story.append(section_block("4", "COMMISSION", [
        Paragraph(
            "The Sales Partner shall receive a <b>32% one-time commission</b> on the first successful "
            "payment received from each customer directly introduced and closed through the Sales Partner.",
            S["body"],
        ),
        Paragraph(
            "Sprectex AI shall retain the remaining <b>68%</b>.",
            S["body"],
        ),
        Paragraph(
            "This commission applies <b>only to the first sale</b> of each customer. The Sales Partner "
            "shall not receive any commission, share, or entitlement beyond that first successful payment "
            "for the same customer.",
            S["body"],
        ),
        Paragraph(
            "After the Sales Partner successfully closes and completes <b>15 paid sales</b>, the commission "
            "rate may be revised and increased as mutually agreed in team discussion and confirmed in writing "
            "by Sprectex AI.",
            S["body"],
        ),
    ], S))

    story.append(section_block("5", "NO RIGHTS ON RECURRING REVENUE", [
        Paragraph(
            "The Sales Partner shall have no right, claim, ownership, or entitlement to:",
            S["body"],
        ),
        Paragraph("-  Monthly subscription payments.", S["bullet"]),
        Paragraph("-  Annual renewals.", S["bullet"]),
        Paragraph("-  Maintenance charges.", S["bullet"]),
        Paragraph("-  Support fees.", S["bullet"]),
        Paragraph("-  Upgrade fees.", S["bullet"]),
        Paragraph("-  Future recurring revenue generated from the customer.", S["bullet"]),
        Paragraph("-  Any second or subsequent payment from the same customer.", S["bullet"]),
        Spacer(1, 2 * mm),
        Paragraph(
            "The agreed commission is payable <b>only once</b> on the initial first sale. "
            "No further commission shall be payable unless separately revised after 15 sales "
            "as per team discussion and written confirmation by Sprectex AI.",
            S["body"],
        ),
    ], S))

    story.append(section_block("6", "CUSTOMER OWNERSHIP", [
        Paragraph(
            "All customers acquired through this Agreement shall remain the exclusive customers of Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "Sprectex AI shall have sole authority over customer onboarding, implementation, billing, "
            "support, renewals, pricing, and future business dealings.",
            S["body"],
        ),
    ], S))

    story.append(section_block("7", "NO EQUITY OR PARTNERSHIP", [
        Paragraph("This Agreement does not create:", S["body"]),
        Paragraph("-  Any ownership interest.", S["bullet"]),
        Paragraph("-  Equity or shares in Sprectex AI.", S["bullet"]),
        Paragraph("-  A joint venture.", S["bullet"]),
        Paragraph("-  A legal partnership.", S["bullet"]),
        Spacer(1, 2 * mm),
        Paragraph(
            "The Sales Partner acts solely as an <b>independent sales representative</b>.",
            S["body"],
        ),
    ], S))

    story.append(section_block("8", "CONFIDENTIALITY", [
        Paragraph(
            "The Sales Partner agrees to keep confidential all business information, pricing, customer "
            "information, product details, software, source code, AI models, documentation, and trade "
            "secrets belonging to Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "Such information shall not be shared, copied, or used for any purpose other than fulfilling "
            "this Agreement.",
            S["body"],
        ),
    ], S))

    story.append(section_block("9", "NON-CIRCUMVENTION", [
        Paragraph(
            "The Sales Partner shall not attempt to bypass Sprectex AI by dealing directly with customers "
            "for the purpose of offering similar products or services without the written consent of "
            "Sprectex AI.",
            S["body"],
        ),
    ], S))

    story.append(section_block("10", "TERMINATION", [
        Paragraph(
            "Either party may terminate this Agreement by giving written notice.",
            S["body"],
        ),
        Paragraph(
            "Termination shall not affect commissions already earned on completed and fully paid initial "
            "sales made before the termination date.",
            S["body"],
        ),
    ], S))

    story.append(section_block("11", "GOVERNING LAW", [
        Paragraph(
            "This Agreement shall be governed by the laws mutually agreed upon by both parties.",
            S["body"],
        ),
    ], S))

    story.append(Spacer(1, 6 * mm))

    accept_banner = Table(
        [[Paragraph("ACCEPTANCE", S["highlight"])],
         [Paragraph(
             "By signing below, both parties acknowledge that they have read, understood, "
             "and agreed to all terms and conditions of this Agreement.",
             S["highlight_sub"],
         )]],
        colWidths=[content_w],
        rowHeights=[8 * mm, 12 * mm],
    )
    accept_banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLACK),
        ("BACKGROUND", (0, 0), (-1, 0), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.2, CRIMSON),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(accept_banner)
    story.append(Spacer(1, 8 * mm))

    def sig_block(header, lines):
        cells = [[Paragraph(header, S["sig_header"])]]
        for line in lines:
            cells.append([Paragraph(line, S["sig_line"])])
        tbl = Table(cells, colWidths=[content_w / 2 - 4 * mm])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), DARK_RED),
            ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GRAY),
            ("ALIGN", (0, 0), (-1, 0), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, 0), 8),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
            ("TOPPADDING", (0, 1), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("BOX", (0, 0), (-1, -1), 0.8, HexColor("#CCCCCC")),
            ("LINEBELOW", (0, 0), (-1, 0), 2, CRIMSON),
        ]))
        return tbl

    owner_sig = sig_block("PRODUCT OWNER -- SPRECTEX AI", [
        "Company: <b>Sprectex AI</b>",
        "Authorized Representative: ________________________",
        "Designation: ____________________________________",
        "Signature: ______________________________________",
        "Date: ___________________________________________",
    ])

    partner_sig = sig_block("SALES PARTNER", [
        "Company: ________________________________________",
        "Authorized Representative: ________________________",
        "Designation: ____________________________________",
        "Signature: ______________________________________",
        "Date: ___________________________________________",
    ])

    sig_row = Table(
        [[owner_sig, partner_sig]],
        colWidths=[content_w / 2, content_w / 2],
    )
    sig_row.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 3),
        ("LEFTPADDING", (1, 0), (1, 0), 3),
        ("RIGHTPADDING", (1, 0), (1, 0), 0),
    ]))
    story.append(sig_row)

    story.append(Spacer(1, 10 * mm))
    story.append(HRFlowable(width="100%", thickness=1, color=DARK_RED, spaceAfter=4))
    story.append(Paragraph(
        "<font color='#888888' size='8'>(c) Sprectex AI  |  All Rights Reserved  |  "
        "This document is confidential and intended solely for the parties named herein.</font>",
        ParagraphStyle(
            "footer_note", fontName="Helvetica", fontSize=8, textColor=HexColor("#888888"),
            alignment=TA_CENTER, leading=11,
        ),
    ))

    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    print("PDF generated: %s" % output_path)


if __name__ == "__main__":
    build_pdf()
