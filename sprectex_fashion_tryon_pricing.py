# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, Flowable,
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUTPUT = os.path.join(
    _SCRIPT_DIR, "Sprectex_AI_Fashion_TryOn_Pricing.pdf"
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


def draw_page(c, doc):
    c.saveState()

    c.setFillColor(BLACK)
    c.rect(0, PAGE_H - 14 * mm, PAGE_W, 14 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, PAGE_H - 16 * mm, PAGE_W, 2 * mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(14 * mm, PAGE_H - 9.5 * mm, "SPRECTEX AI")
    c.setFont("Helvetica", 8)
    c.setFillColor(HexColor("#CCCCCC"))
    c.drawRightString(PAGE_W - 14 * mm, PAGE_H - 9.5 * mm, "AI Fashion Try-On Pricing")

    c.setFillColor(CRIMSON)
    c.rect(0, 0, 2.5 * mm, PAGE_H, fill=1, stroke=0)

    c.setFillColor(CHARCOAL)
    c.rect(0, 0, PAGE_W, 11 * mm, fill=1, stroke=0)
    c.setFillColor(DARK_RED)
    c.rect(0, 11 * mm, PAGE_W, 1.5 * mm, fill=1, stroke=0)

    c.setFillColor(HexColor("#BBBBBB"))
    c.setFont("Helvetica", 7)
    c.drawString(14 * mm, 4 * mm, "www.sprectexai.com  |  sales@sprectexai.com  |  Confidential")
    c.drawRightString(PAGE_W - 14 * mm, 4 * mm, "One-Page Pricing Sheet")

    c.restoreState()


class LineSeparator(Flowable):
    def __init__(self, color=DARK_RED, thickness=1.2):
        Flowable.__init__(self)
        self.color = color
        self.thickness = thickness
        self.height = thickness + 1

    def wrap(self, availWidth, availHeight):
        self.width = availWidth
        return availWidth, self.height

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, 0, self.width, 0)


def build_styles():
    s = {}
    s["title"] = ParagraphStyle(
        "title", fontName="Helvetica-Bold", fontSize=17, textColor=DARK_RED,
        alignment=TA_CENTER, spaceAfter=2, leading=21,
    )
    s["subtitle"] = ParagraphStyle(
        "subtitle", fontName="Helvetica", fontSize=8.5, textColor=HexColor("#666666"),
        alignment=TA_CENTER, spaceAfter=6, leading=11,
    )
    s["section"] = ParagraphStyle(
        "section", fontName="Helvetica-Bold", fontSize=10, textColor=DARK_RED,
        spaceBefore=4, spaceAfter=3, leading=13,
    )
    s["th"] = ParagraphStyle(
        "th", fontName="Helvetica-Bold", fontSize=8, textColor=WHITE,
        alignment=TA_CENTER, leading=11,
    )
    s["td"] = ParagraphStyle(
        "td", fontName="Helvetica", fontSize=8, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=11,
    )
    s["td_bold"] = ParagraphStyle(
        "td_bold", fontName="Helvetica-Bold", fontSize=8, textColor=TEXT_DARK,
        alignment=TA_LEFT, leading=11,
    )
    s["td_center"] = ParagraphStyle(
        "td_center", fontName="Helvetica", fontSize=8, textColor=TEXT_DARK,
        alignment=TA_CENTER, leading=11,
    )
    s["price"] = ParagraphStyle(
        "price", fontName="Helvetica-Bold", fontSize=16, textColor=WHITE,
        alignment=TA_CENTER, leading=19,
    )
    s["price_sub"] = ParagraphStyle(
        "price_sub", fontName="Helvetica", fontSize=8, textColor=HexColor("#F2D6DC"),
        alignment=TA_CENTER, leading=11,
    )
    s["label"] = ParagraphStyle(
        "label", fontName="Helvetica-Bold", fontSize=8.5, textColor=WHITE,
        alignment=TA_CENTER, leading=11,
    )
    s["note"] = ParagraphStyle(
        "note", fontName="Helvetica", fontSize=7.5, textColor=HexColor("#666666"),
        alignment=TA_JUSTIFY, leading=10,
    )
    return s


def build_pdf(output_path=None):
    if output_path is None:
        output_path = DEFAULT_OUTPUT

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=20 * mm,
        bottomMargin=16 * mm,
    )

    S = build_styles()
    story = []
    w = PAGE_W - 24 * mm

    story.append(Paragraph("AI FASHION TRY-ON SYSTEM", S["title"]))
    story.append(Paragraph(
        "AI Virtual Mirror  |  Virtual Shopping Experience for Fashion Retail &amp; E-Commerce  |  Sprectex AI",
        S["subtitle"],
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=DARK_RED, spaceAfter=6, spaceBefore=2))

    price_row = Table(
        [[
            Paragraph("ONE-TIME IMPLEMENTATION", S["label"]),
            Paragraph("MONTHLY SaaS SUBSCRIPTION", S["label"]),
        ], [
            Paragraph("USD 10,000", S["price"]),
            Paragraph("USD 1,500 / Month", S["price"]),
        ], [
            Paragraph("Negotiable  |  Setup + Brand Customization + Go-Live", S["price_sub"]),
            Paragraph("Cloud + Support + AI Improvements", S["price_sub"]),
        ]],
        colWidths=[w / 2 - 2 * mm, w / 2 - 2 * mm],
        rowHeights=[8 * mm, 12 * mm, 8 * mm],
    )
    price_row.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), BLACK),
        ("BACKGROUND", (1, 0), (1, 0), DARK_RED),
        ("BACKGROUND", (0, 1), (0, 1), DARK_RED),
        ("BACKGROUND", (1, 1), (1, 1), CRIMSON),
        ("BACKGROUND", (0, 2), (-1, 2), DARK_GRAY),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1.2, CRIMSON),
        ("LINEAFTER", (0, 0), (0, -1), 1, CRIMSON),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(price_row)
    story.append(Spacer(1, 4 * mm))

    first = Table(
        [[Paragraph(
            "<b>FIRST MONTH INVESTMENT:</b>  USD 10,000 + USD 1,500  =  <b>USD 11,500</b>"
            "  &nbsp;&nbsp;|&nbsp;&nbsp;  After Month 1:  <b>USD 1,500 / Month</b>",
            S["price_sub"],
        )]],
        colWidths=[w],
        rowHeights=[9 * mm],
    )
    first.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLACK),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1, CRIMSON),
    ]))
    story.append(first)
    story.append(Spacer(1, 4 * mm))

    story.append(Paragraph("PRICING PLAN DETAILS", S["section"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 2 * mm))

    rows = [
        [Paragraph("Pricing Component", S["th"]), Paragraph("Details", S["th"])],
        [Paragraph("Product", S["td_bold"]),
         Paragraph("AI Fashion Try-On System / AI Virtual Mirror", S["td"])],
        [Paragraph("Solution Type", S["td_bold"]),
         Paragraph("AI-Powered Virtual Shopping &amp; Customer Experience Platform", S["td"])],
        [Paragraph("One-Time Implementation Fee", S["td_bold"]),
         Paragraph("<b>USD 10,000</b> (Negotiable)", S["td"])],
        [Paragraph("Monthly SaaS Subscription", S["td_bold"]),
         Paragraph("<b>USD 1,500 / Month</b>", S["td"])],
        [Paragraph("Target Customers", S["td_bold"]),
         Paragraph(
             "Fashion Brands, Retail Stores, Shopping Malls, E-Commerce Platforms, Apparel Companies",
             S["td"],
         )],
        [Paragraph("Implementation Includes", S["td_bold"]),
         Paragraph(
             "AI Try-On System Setup, Brand Customization, Platform Configuration, "
             "Product Catalog Integration, Initial Deployment, User Training",
             S["td"],
         )],
        [Paragraph("Core Features Included", S["td_bold"]),
         Paragraph(
             "Virtual Clothing Try-On, AI Body Detection, Digital Mirror Experience, "
             "Product Visualization, Customer Engagement Features, Retail Analytics Dashboard",
             S["td"],
         )],
        [Paragraph("Monthly Subscription Includes", S["td_bold"]),
         Paragraph(
             "Cloud Infrastructure, System Maintenance, AI Improvements, Software Updates, "
             "Technical Support, Data Management, Performance Optimization",
             S["td"],
         )],
        [Paragraph("Integration Options", S["td_bold"]),
         Paragraph(
             "Website, Mobile Application, Retail Display Screens, E-Commerce Platforms",
             S["td"],
         )],
        [Paragraph("Deployment Options", S["td_bold"]),
         Paragraph("Cloud-Based, On-Premise, or Hybrid Deployment", S["td"])],
        [Paragraph("Customization", S["td_bold"]),
         Paragraph("Available according to brand requirements", S["td"])],
        [Paragraph("Support", S["td_bold"]),
         Paragraph("Dedicated technical support and continuous improvements", S["td"])],
        [Paragraph("Commercial Model", S["td_bold"]),
         Paragraph("One-Time Implementation Fee + Monthly SaaS Subscription", S["td"])],
    ]

    details = Table(rows, colWidths=[w * 0.32, w * 0.68])
    details.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (-1, -1), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 2, DARK_RED),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("BACKGROUND", (0, 3), (0, 4), RED_TINT),
    ]))
    story.append(details)
    story.append(Spacer(1, 3.5 * mm))

    story.append(Paragraph("PRICING SUMMARY", S["section"]))
    story.append(LineSeparator())
    story.append(Spacer(1, 2 * mm))

    summary = Table(
        [
            [Paragraph("Service", S["th"]), Paragraph("Price (USD)", S["th"])],
            [Paragraph("AI Fashion Try-On System Implementation", S["td_bold"]),
             Paragraph("<b>$10,000</b> (Negotiable)", S["td_center"])],
            [Paragraph("Monthly SaaS Subscription", S["td_bold"]),
             Paragraph("<b>$1,500 / Month</b>", S["td_center"])],
            [
                Paragraph("<font color='white'><b>First Month Total</b></font>", S["td_bold"]),
                Paragraph("<font color='white'><b>$11,500</b></font>", S["td_center"]),
            ],
        ],
        colWidths=[w * 0.62, w * 0.38],
    )
    summary.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK),
        ("BACKGROUND", (0, 1), (-1, 2), WHITE),
        ("BACKGROUND", (0, 3), (-1, 3), DARK_RED),
        ("ROWBACKGROUNDS", (0, 1), (-1, 2), [WHITE, LIGHT_GRAY]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 2, DARK_RED),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(summary)
    story.append(Spacer(1, 3 * mm))

    story.append(Paragraph(
        "<b>Note:</b> Final pricing may vary depending on catalog size, brand customization, "
        "number of store locations or channels, integrations, deployment architecture, "
        "and additional enterprise features. Fashion retailers, malls, and brands can generate "
        "direct revenue from this solution.",
        S["note"],
    ))
    story.append(Spacer(1, 3 * mm))

    contact = Table(
        [[Paragraph(
            "<b>Ready to launch virtual try-on?</b>  &nbsp; sales@sprectexai.com  |  www.sprectexai.com  |  "
            "+92 312 1135508  |  +92 320 2710923",
            S["price_sub"],
        )]],
        colWidths=[w],
        rowHeights=[9 * mm],
    )
    contact.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_RED),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 1, CRIMSON),
    ]))
    story.append(contact)

    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    print("PDF generated: %s" % output_path)


if __name__ == "__main__":
    build_pdf()
