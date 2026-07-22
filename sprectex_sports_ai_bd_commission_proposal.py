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
    _SCRIPT_DIR, "Sprectex_AI_Sports_AI_Business_Development_Commission_Proposal.pdf"
)

REPRESENTATIVE_NAME = "Samreen Shamim"
REPRESENTATIVE_ROLE = "Business Development Manager -- Sports AI"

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
HEADER_TITLE = "Sports AI BD & Commission Proposal"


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
    c.line(20 * mm, PAGE_H * 0.24, PAGE_W - 20 * mm, PAGE_H * 0.24)
    c.setFillColor(CRIMSON)
    c.rect(18 * mm, PAGE_H * 0.38, 4 * mm, PAGE_H * 0.24, fill=1, stroke=0)
    c.rect(PAGE_W - 22 * mm, PAGE_H * 0.38, 4 * mm, PAGE_H * 0.24, fill=1, stroke=0)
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


def build_styles():
    s = {}
    s["cover_company"] = ParagraphStyle(
        "cover_company", fontName="Helvetica-Bold", fontSize=34, textColor=WHITE,
        alignment=TA_CENTER, spaceAfter=6, leading=40,
    )
    s["cover_tagline"] = ParagraphStyle(
        "cover_tagline", fontName="Helvetica", fontSize=11, textColor=HexColor("#CC8888"),
        alignment=TA_CENTER, spaceAfter=14, leading=16,
    )
    s["cover_title"] = ParagraphStyle(
        "cover_title", fontName="Helvetica-Bold", fontSize=16, textColor=WHITE,
        alignment=TA_CENTER, spaceBefore=8, spaceAfter=8, leading=22,
    )
    s["cover_subtitle"] = ParagraphStyle(
        "cover_subtitle", fontName="Helvetica-Bold", fontSize=12, textColor=CRIMSON,
        alignment=TA_CENTER, spaceAfter=6, leading=16,
    )
    s["cover_meta"] = ParagraphStyle(
        "cover_meta", fontName="Helvetica", fontSize=9.5, textColor=HexColor("#DDDDDD"),
        alignment=TA_CENTER, spaceAfter=3, leading=14,
    )
    s["section"] = ParagraphStyle(
        "section", fontName="Helvetica-Bold", fontSize=11, textColor=DARK_RED,
        spaceBefore=10, spaceAfter=4, leading=15,
    )
    s["sub_section"] = ParagraphStyle(
        "sub_section", fontName="Helvetica-Bold", fontSize=10, textColor=BLACK,
        spaceBefore=6, spaceAfter=3, leading=13,
    )
    s["body"] = ParagraphStyle(
        "body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        alignment=TA_JUSTIFY, leading=14, spaceAfter=4,
    )
    s["bullet"] = ParagraphStyle(
        "bullet", fontName="Helvetica", fontSize=9.5, textColor=TEXT_DARK,
        leading=14, spaceAfter=2, leftIndent=12,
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
        "highlight_big", fontName="Helvetica-Bold", fontSize=14, textColor=WHITE,
        alignment=TA_CENTER, leading=18,
    )
    s["sig_header"] = ParagraphStyle(
        "sig_header", fontName="Helvetica-Bold", fontSize=9.5, textColor=WHITE,
        alignment=TA_CENTER, leading=12,
    )
    s["sig_line"] = ParagraphStyle(
        "sig_line", fontName="Helvetica", fontSize=9, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=18, spaceAfter=3,
    )
    s["toc_item"] = ParagraphStyle(
        "toc_item", fontName="Helvetica", fontSize=9, textColor=CHARCOAL, leading=16, leftIndent=16,
    )
    s["toc_number"] = ParagraphStyle(
        "toc_number", fontName="Helvetica-Bold", fontSize=9, textColor=DARK_RED, leading=16,
    )
    return s


def section(num, title, parts, S):
    items = [Paragraph("%s.  %s" % (num, title), S["section"])]
    items.append(LineSeparator(thickness=1.0))
    items.append(Spacer(1, 2 * mm))
    items.extend(parts)
    return items


def bullets(items, S):
    return [Paragraph("-  %s" % b, S["bullet"]) for b in items]


def highlight_box(title, body, S, width, big_title=False):
    title_style = S["highlight_big"] if big_title else S["highlight"]
    tbl = Table(
        [[Paragraph(title, title_style)], [Paragraph(body, S["highlight_sub"])]],
        colWidths=[width],
        rowHeights=[10 * mm, None],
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
    w = PAGE_W - 36 * mm

    # COVER
    story.append(Spacer(1, 26 * mm))
    story.append(Paragraph("SPRECTEX AI", S["cover_company"]))
    story.append(Paragraph("Pioneer in Artificial Intelligence Solutions", S["cover_tagline"]))
    story.append(HRFlowable(width="75%", thickness=2, color=DARK_RED, spaceAfter=10, hAlign="CENTER"))
    story.append(Paragraph(
        "SPORTS AI BUSINESS DEVELOPMENT<br/>&amp; PROJECT COMMISSION PROPOSAL",
        S["cover_title"],
    ))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Presented By: <b>Sprectex AI</b>", S["cover_meta"]))
    story.append(Paragraph("Proposed Position: <b>%s</b>" % REPRESENTATIVE_ROLE, S["cover_meta"]))
    story.append(Paragraph("Proposed Representative: <b>%s</b>" % REPRESENTATIVE_NAME, S["cover_meta"]))
    story.append(Spacer(1, 10 * mm))

    cover_box = Table(
        [
            [Paragraph("PROJECT-BASED COMMISSION ARRANGEMENT", S["cover_subtitle"])],
            [Paragraph("50% ONE-TIME COMMISSION", S["highlight_big"])],
            [Paragraph(
                "On approved, closed &amp; paid Sports AI projects  |  No salary  |  No equity",
                S["cover_meta"],
            )],
        ],
        colWidths=[w * 0.85],
        rowHeights=[12 * mm, 16 * mm, 10 * mm],
        hAlign="CENTER",
    )
    cover_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.5, CRIMSON),
    ]))
    story.append(cover_box)
    story.append(Spacer(1, 14 * mm))

    contact = Table(
        [[
            Paragraph("www.sprectexai.com", S["cover_meta"]),
            Paragraph("sales@sprectexai.com", S["cover_meta"]),
            Paragraph("Confidential Document", S["cover_meta"]),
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
    story.append(Spacer(1, 4 * mm))
    toc = [
        "Introduction", "Proposed Designation", "Role and Responsibilities",
        "Nature of the Collaboration", "No Monthly Salary or Fixed Payment",
        "Commission Structure", "Client Payment Condition", "Installment-Based Payments",
        "Commission Payment Timeline", "No Automatic Right to SaaS or Recurring Revenue",
        "Project-Based Commission Only", "Company Ownership", "Client and Business Ownership",
        "Company Control Over Commercial Terms", "Use of Company Designation",
        "Confidentiality", "No Authority to Bind Sprectex AI",
        "Termination", "Commission After Termination", "Acknowledgement", "Acceptance",
    ]
    toc_rows = [[Paragraph("%02d" % (i + 1), S["toc_number"]), Paragraph(t, S["toc_item"])] for i, t in enumerate(toc)]
    toc_tbl = Table(toc_rows, colWidths=[14 * mm, w - 14 * mm])
    toc_tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("LINEAFTER", (0, 0), (0, -1), 1.5, DARK_RED),
    ]))
    story.append(toc_tbl)
    story.append(PageBreak())

    # 1 INTRODUCTION
    story.extend(section("1", "INTRODUCTION", [
        Paragraph(
            "Sprectex AI is an Artificial Intelligence and technology company focused on developing and "
            "delivering innovative AI-powered solutions for businesses, enterprises, sports organizations "
            "and other industries.",
            S["body"],
        ),
        Paragraph(
            "As part of our expansion in the global Sports AI industry, Sprectex AI is proposing a "
            "project-based business development collaboration with <b>%s</b> for the promotion, business "
            "development and sales of Sprectex AI's Sports AI solutions." % REPRESENTATIVE_NAME,
            S["body"],
        ),
        Paragraph(
            "The purpose of this proposal is to define the role, responsibilities, commission structure, "
            "payment terms, ownership rights and commercial relationship between Sprectex AI and "
            "<b>%s</b>." % REPRESENTATIVE_NAME,
            S["body"],
        ),
    ], S))
    story.append(Spacer(1, 4 * mm))

    # 2 DESIGNATION
    story.extend(section("2", "PROPOSED DESIGNATION", [
        Paragraph("<b>%s</b>" % REPRESENTATIVE_ROLE, S["sub_section"]),
        Paragraph(
            "%s will be associated with Sprectex AI under the designation "
            "<b>%s</b>." % (REPRESENTATIVE_NAME, REPRESENTATIVE_ROLE),
            S["body"],
        ),
        Paragraph(
            "This role will focus on the development of business opportunities within the sports and "
            "sports technology ecosystem.",
            S["body"],
        ),
        Paragraph(
            "The role will be project-based and performance-based, with compensation linked to "
            "successfully completed and paid projects.",
            S["body"],
        ),
    ], S))

    # 3 ROLE
    story.extend(section("3", "ROLE AND RESPONSIBILITIES", [
        Paragraph(
            "As %s, %s may assist Sprectex AI with:" % (REPRESENTATIVE_ROLE, REPRESENTATIVE_NAME),
            S["body"],
        ),
        Paragraph("Business Development", S["sub_section"]),
    ] + bullets([
        "Identifying potential clients within the global sports industry.",
        "Connecting with cricket boards, sports organizations, clubs and academies.",
        "Identifying potential clients for Sprectex AI's Sports AI solutions.",
        "Creating and developing business relationships.",
        "Generating qualified leads.",
        "Introducing Sprectex AI's solutions to potential clients.",
        "Supporting client communication and business discussions.",
        "Assisting in arranging meetings and demonstrations.",
        "Supporting the sales and business development process.",
        "Helping develop commercial opportunities in the sports industry.",
    ], S) + [
        Paragraph("Target Market", S["sub_section"]),
        Paragraph("The business development activities may focus on:", S["body"]),
    ] + bullets([
        "Cricket Boards", "Cricket Associations", "Cricket Teams", "Cricket Franchises",
        "Sports Clubs", "Cricket Academies", "Sports Performance Organizations",
        "Sports Science Departments", "Sports Physiotherapy Organizations",
        "Coaches and Analysts", "Sports Technology Companies",
        "Universities and Research Institutions", "Government Sports Organizations",
        "Private Sports Organizations", "International Sports Organizations",
    ], S) + [
        Paragraph(
            "The primary focus will be on business opportunities related to Sprectex AI's Sports AI "
            "and Cricket Video Analytics solutions.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 4 NATURE
    story.extend(section("4", "NATURE OF THE COLLABORATION", [
        highlight_box(
            "PROJECT-BASED BUSINESS DEVELOPMENT AND COMMISSION ARRANGEMENT",
            "Not an equity partnership, ownership partnership or joint venture.",
            S, w, big_title=True,
        ),
        Spacer(1, 4 * mm),
        Paragraph(
            "The relationship between Sprectex AI and %s shall not be considered an equity partnership, "
            "ownership partnership or joint venture." % REPRESENTATIVE_NAME,
            S["body"],
        ),
        Paragraph("This arrangement does not provide %s with:" % REPRESENTATIVE_NAME, S["body"]),
    ] + bullets([
        "Ownership in Sprectex AI",
        "Shares or equity",
        "Partnership rights",
        "Ownership in any Sprectex AI product",
        "Ownership in the Company's software",
        "Ownership in the Company's intellectual property",
        "Ownership in the Company's clients",
        "Ownership in the Company's revenue",
        "Permanent rights to Company profits",
        "Any right to control the Company's business",
    ], S) + [
        Paragraph(
            "The association is strictly based on business development activities and approved "
            "project-based commissions.",
            S["body"],
        ),
    ], S))

    # 5 NO SALARY
    story.extend(section("5", "NO MONTHLY SALARY OR FIXED PAYMENT", [
        Paragraph(
            "This is not a monthly salary-based employment arrangement.",
            S["body"],
        ),
        Paragraph("%s shall not be entitled to:" % REPRESENTATIVE_NAME, S["body"]),
    ] + bullets([
        "Monthly salary", "Fixed monthly payment", "Monthly retainer",
        "Guaranteed compensation", "Fixed allowance", "Any guaranteed payment",
    ], S) + [
        Paragraph(
            "Compensation will only be generated through successfully completed and approved projects "
            "according to the commission structure defined in this proposal.",
            S["body"],
        ),
    ], S))

    # 6 COMMISSION
    story.extend(section("6", "COMMISSION STRUCTURE", [
        Paragraph("For a project that is:", S["body"]),
    ] + bullets([
        "Directly introduced by %s" % REPRESENTATIVE_NAME,
        "Actively developed by %s" % REPRESENTATIVE_NAME,
        "Materially facilitated by %s" % REPRESENTATIVE_NAME,
        "Approved by Sprectex AI",
        "Successfully closed and paid by the client",
    ], S) + [
        Spacer(1, 3 * mm),
        highlight_box(
            "50% ONE-TIME COMMISSION",
            "Of the agreed eligible project payment received by Sprectex AI.<br/>"
            "The remaining 50% shall belong to Sprectex AI.",
            S, w, big_title=True,
        ),
    ], S))

    # 7 CLIENT PAYMENT
    story.extend(section("7", "CLIENT PAYMENT CONDITION", [
        Paragraph(
            "Commission shall only become payable after the client has actually paid Sprectex AI.",
            S["body"],
        ),
        Paragraph("No commission shall be payable merely because:", S["body"]),
    ] + bullets([
        "A client has shown interest",
        "A proposal has been sent",
        "A meeting has taken place",
        "A contract has been signed",
        "An invoice has been issued",
        "A client has promised to make payment",
        "A verbal agreement has been made",
    ], S) + [
        Spacer(1, 3 * mm),
        highlight_box(
            "ACTUALLY RECEIVED AND CLEARED BY SPRECTEX AI",
            "The commission shall become payable only when the client's payment has been "
            "actually received and cleared by Sprectex AI.",
            S, w,
        ),
    ], S))

    # 8 INSTALLMENTS
    story.extend(section("8", "INSTALLMENT-BASED PAYMENTS", [
        Paragraph(
            "If a client pays the project amount in installments, the commission shall be paid "
            "proportionally based on the actual payment received by Sprectex AI.",
            S["body"],
        ),
        Paragraph("Example:", S["sub_section"]),
        Paragraph("Total Project Value: <b>USD 10,000</b>", S["body"]),
        Paragraph("Client Payment Structure:", S["body"]),
    ] + bullets([
        "First Payment: USD 5,000",
        "Second Payment: USD 5,000",
    ], S) + [
        Paragraph(
            "The applicable commission shall be calculated and paid based on the payment actually "
            "received and cleared by Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "The commission related to the second installment shall only become payable after the "
            "second installment has been successfully received by Sprectex AI.",
            S["body"],
        ),
    ], S))

    # 9 TIMELINE
    story.extend(section("9", "COMMISSION PAYMENT TIMELINE", [
        Paragraph(
            "Once the relevant client payment has been successfully received and cleared by Sprectex AI, "
            "the applicable commission shall be processed within:",
            S["body"],
        ),
        highlight_box("7-15 BUSINESS DAYS", "", S, w, big_title=True),
        Spacer(1, 3 * mm),
        Paragraph("subject to:", S["body"]),
    ] + bullets([
        "Payment clearance", "Bank processing", "Payment gateway processing",
        "Refunds", "Chargebacks", "Applicable taxes", "Any other applicable deductions",
    ], S), S))
    story.append(PageBreak())

    # 10 NO SAAS
    story.extend(section("10", "NO AUTOMATIC RIGHT TO SAAS OR RECURRING REVENUE", [
        Paragraph(
            "The Business Development Manager shall not have any automatic right to recurring or future "
            "revenue generated by Sprectex AI.",
            S["body"],
        ),
        Paragraph("The commission arrangement shall not automatically apply to:", S["body"]),
    ] + bullets([
        "Monthly SaaS subscriptions", "Annual SaaS subscriptions", "Monthly recurring payments",
        "Subscription renewals", "Contract renewals", "Maintenance fees", "Support fees",
        "Hosting fees", "Product upgrades", "Additional features", "Additional modules",
        "Future projects", "Future contracts", "Future sales", "Licensing revenue",
        "Any other future revenue",
    ], S) + [
        Paragraph(
            "Any future commercial arrangement shall be treated as a separate opportunity and shall "
            "require separate written approval from Sprectex AI.",
            S["body"],
        ),
    ], S))

    # 11 PROJECT ONLY
    story.extend(section("11", "PROJECT-BASED COMMISSION ONLY", [
        Paragraph(
            "The commission arrangement shall apply only to the specific project that has been "
            "identified, developed, approved, closed and paid by the client.",
            S["body"],
        ),
        Paragraph(
            "The Business Development Manager shall not automatically receive any commission from "
            "future business generated by the same client.",
            S["body"],
        ),
        Paragraph(
            "For example, if %s helps Sprectex AI close a one-time Cricket Video Analytics project, "
            "the commission applies to that approved project only." % REPRESENTATIVE_NAME,
            S["body"],
        ),
        Paragraph("Any future engagement shall not automatically generate commission unless separately approved:", S["body"]),
    ] + bullets([
        "SaaS subscription", "Renewal", "Upgrade", "Additional project", "Additional module",
        "Support agreement", "Other commercial engagement",
    ], S), S))

    # 12 COMPANY OWNERSHIP
    story.extend(section("12", "COMPANY OWNERSHIP", [
        Paragraph(
            "All products, software, technology, systems and intellectual property developed, owned or "
            "commercialized by Sprectex AI shall remain the exclusive property of Sprectex AI.",
            S["body"],
        ),
        Paragraph("This includes:", S["body"]),
    ] + bullets([
        "AI software", "Computer Vision systems", "Cricket Video Analytics solutions",
        "Source code", "AI models", "Algorithms", "Product designs", "Technical systems",
        "Databases", "Product documentation", "Business processes", "Product names",
        "Trademarks", "Logos", "Technology", "Company materials", "Future products",
    ], S) + [
        Paragraph(
            "%s shall not obtain any ownership or intellectual property rights in any Sprectex AI "
            "product or technology through this collaboration." % REPRESENTATIVE_NAME,
            S["body"],
        ),
    ], S))

    # 13 CLIENT OWNERSHIP
    story.extend(section("13", "CLIENT AND BUSINESS OWNERSHIP", [
        Paragraph(
            "All clients, leads, prospects, business relationships and commercial opportunities "
            "developed in connection with Sprectex AI shall be considered business opportunities of Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "The introduction or development of a client shall not create personal ownership rights over that client.",
            S["body"],
        ),
        Paragraph(
            "All client contracts and commercial agreements shall be managed and finalized by Sprectex AI "
            "or an authorized representative of the Company.",
            S["body"],
        ),
    ], S))

    # 14 COMMERCIAL CONTROL
    story.extend(section("14", "COMPANY CONTROL OVER COMMERCIAL TERMS", [
        Paragraph("Sprectex AI shall retain full authority over:", S["body"]),
    ] + bullets([
        "Product pricing", "Project pricing", "Discounts", "Contract terms", "Payment terms",
        "Project scope", "Delivery timelines", "Technical commitments", "Client contracts",
        "Product roadmap", "Final business decisions",
    ], S) + [
        Paragraph("The Business Development Manager shall not independently:", S["body"]),
    ] + bullets([
        "Offer unauthorized discounts", "Change pricing", "Sign contracts",
        "Guarantee technical results", "Make financial commitments", "Modify project scope",
        "Create legal obligations for Sprectex AI",
    ], S) + [
        Paragraph(
            "Any such commitment must receive prior approval from an authorized representative of Sprectex AI.",
            S["body"],
        ),
    ], S))
    story.append(PageBreak())

    # 15 DESIGNATION USE
    story.extend(section("15", "USE OF COMPANY DESIGNATION", [
        Paragraph(
            "%s may represent herself as:" % REPRESENTATIVE_NAME,
            S["body"],
        ),
        highlight_box(REPRESENTATIVE_ROLE, "At Sprectex AI for legitimate Sports AI business development.", S, w),
        Spacer(1, 3 * mm),
        Paragraph(
            "However, this designation does not provide ownership, partnership, shareholder or management "
            "rights in Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "The designation is provided for professional business development and market representation purposes.",
            S["body"],
        ),
    ], S))

    # 16 CONFIDENTIALITY
    story.extend(section("16", "CONFIDENTIALITY", [
        Paragraph(
            "%s shall maintain strict confidentiality regarding all confidential information of Sprectex AI." % REPRESENTATIVE_NAME,
            S["body"],
        ),
        Paragraph("Confidential information may include:", S["body"]),
    ] + bullets([
        "Product information", "Software", "AI models", "Source code", "Pricing",
        "Client information", "Business strategy", "Sales information", "Proposals",
        "Contracts", "Technical information", "Product roadmaps", "Financial information",
        "Other non-public information",
    ], S) + [
        Paragraph("Confidential information shall not be:", S["body"]),
    ] + bullets([
        "Shared with unauthorized individuals", "Copied", "Sold", "Distributed",
        "Used for personal benefit", "Used for the benefit of a competing company",
    ], S) + [
        Paragraph(
            "This confidentiality obligation shall continue after the end of the collaboration.",
            S["body"],
        ),
    ], S))

    # 17 NO BINDING
    story.extend(section("17", "NO AUTHORITY TO BIND SPRECTEX AI", [
        Paragraph(
            "The Business Development Manager shall not have the authority to legally or financially bind Sprectex AI.",
            S["body"],
        ),
        Paragraph(
            "No agreement, quotation, discount, promise or commitment shall be considered final unless "
            "approved by an authorized representative of Sprectex AI.",
            S["body"],
        ),
    ], S))

    # 18 TERMINATION
    story.extend(section("18", "TERMINATION", [
        Paragraph(
            "Either party may terminate this arrangement by providing written notice of:",
            S["body"],
        ),
        highlight_box("15-30 DAYS", "Written notice to the other party.", S, w, big_title=True),
        Spacer(1, 3 * mm),
        Paragraph("Sprectex AI may terminate the arrangement immediately in the event of:", S["body"]),
    ] + bullets([
        "Fraud", "Misrepresentation", "Misuse of Company information", "Breach of confidentiality",
        "Unauthorized commitments", "Misuse of Company brand", "Conflict of interest",
        "Serious misconduct", "Material breach of this arrangement",
    ], S), S))

    # 19 COMMISSION AFTER TERMINATION
    story.extend(section("19", "COMMISSION AFTER TERMINATION", [
        Paragraph(
            "Following termination, the Business Development Manager shall only be eligible for commission on an opportunity that:",
            S["body"],
        ),
    ] + bullets([
        "Was formally introduced before termination",
        "Was properly documented",
        "Was approved by Sprectex AI",
        "Was materially developed by the Business Development Manager",
        "Was successfully closed and paid by the client within the agreed post-termination period",
    ], S) + [
        Paragraph("No commission shall be payable for:", S["body"]),
    ] + bullets([
        "Unapproved leads", "Unqualified prospects", "Future projects",
        "Subscription renewals", "Upgrades", "New contracts", "Other future revenue",
    ], S), S))
    story.append(PageBreak())

    # 20 ACKNOWLEDGEMENT
    story.extend(section("20", "ACKNOWLEDGEMENT", [
        Paragraph(
            "By accepting this proposal, %s acknowledges and agrees that:" % REPRESENTATIVE_NAME,
            S["body"],
        ),
    ] + bullets([
        "She will be associated with Sprectex AI as %s" % REPRESENTATIVE_ROLE,
        "The arrangement is project-based",
        "There is no monthly salary or guaranteed payment",
        "She has no ownership in Sprectex AI",
        "She has no shares or equity",
        "She is not a partner or co-owner",
        "Sprectex AI retains full ownership of all products and technology",
        "She will receive commission only on approved eligible projects",
        "Commission will only become payable after client payment is actually received and cleared by Sprectex AI",
        "The commission applies only to the specific approved project",
        "She has no automatic right to monthly SaaS revenue",
        "She has no automatic right to subscription renewals",
        "She has no automatic right to future projects",
        "She has no ownership over Sprectex AI clients",
        "She cannot independently bind Sprectex AI to any commercial commitment",
        "All other rights remain with Sprectex AI unless specifically agreed in writing",
    ], S), S))

    # 21 ACCEPTANCE
    story.append(Spacer(1, 6 * mm))
    accept = Table(
        [[Paragraph("21.  ACCEPTANCE", S["highlight"])],
         [Paragraph(
             "By signing below, both parties confirm that they have read, understood and agreed to "
             "the terms of this proposal.",
             S["highlight_sub"],
         )]],
        colWidths=[w],
        rowHeights=[8 * mm, 12 * mm],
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

    def sig_block(header, lines, bg=DARK_RED):
        cells = [[Paragraph(header, S["sig_header"])]]
        for line in lines:
            cells.append([Paragraph(line, S["sig_line"])])
        tbl = Table(cells, colWidths=[w])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), bg),
            ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GRAY),
            ("ALIGN", (0, 0), (-1, 0), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, 0), 8),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
            ("TOPPADDING", (0, 1), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("BOX", (0, 0), (-1, -1), 0.8, HexColor("#CCCCCC")),
            ("LINEBELOW", (0, 0), (-1, 0), 2, CRIMSON),
        ]))
        return tbl

    bdm_sig = sig_block(
        "BUSINESS DEVELOPMENT MANAGER -- SPORTS AI",
        [
            "Name: <b>%s</b>" % REPRESENTATIVE_NAME,
            "CNIC: _________________________________________",
            "Designation: <b>%s</b>" % REPRESENTATIVE_ROLE,
            "Signature: ____________________________________",
            "Date: _________________________________________",
        ],
        bg=BLACK,
    )

    witness_sig = sig_block("WITNESS", [
        "Name: ________________________________________",
        "CNIC: _________________________________________",
        "Signature: ____________________________________",
        "Date: _________________________________________",
    ], bg=CRIMSON)

    story.append(sig_block("FOR SPRECTEX AI", [
        "Company: <b>Sprectex AI</b>",
        "Name: ________________________________________",
        "Designation: __________________________________",
        "Signature: ____________________________________",
        "Date: _________________________________________",
    ]))
    story.append(Spacer(1, 6 * mm))
    story.append(bdm_sig)
    story.append(Spacer(1, 6 * mm))
    story.append(witness_sig)

    story.append(Spacer(1, 10 * mm))
    story.append(HRFlowable(width="100%", thickness=1, color=DARK_RED, spaceAfter=4))
    story.append(Paragraph(
        "<font color='#888888' size='8'>(c) Sprectex AI  |  All Rights Reserved  |  "
        "Confidential -- intended solely for the parties named herein.</font>",
        ParagraphStyle("fn", fontName="Helvetica", fontSize=8, textColor=HexColor("#888888"),
                       alignment=TA_CENTER, leading=11),
    ))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print("PDF generated: %s" % output_path)


if __name__ == "__main__":
    build_pdf()
