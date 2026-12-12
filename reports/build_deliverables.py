"""Build the requested PDF and XLSX deliverables from repository source files.

Run from repository root: python reports/build_deliverables.py
"""
from pathlib import Path
import csv, textwrap
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table as ExcelTable, TableStyleInfo

ROOT=Path(__file__).resolve().parents[1]
REPORTS=ROOT/"reports"
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="SmallBody",parent=styles["BodyText"],fontSize=9,leading=12,spaceAfter=5))

# Executive summary PDF (1–2 pages)
story=[]
story += [Paragraph("Executive Summary — PesaPap Growth Analytics",styles["Title"]),
          Paragraph("Track A | Nicole Muthee | Synthetic educational dataset",styles["Italic"]),
          Spacer(1,6)]
sections=[
("Big Idea","A hypothetical digital-financial-services growth team needs to understand activation, transaction behaviour and onboarding conversion before deciding where to invest in customer growth. This project demonstrates a reproducible analytics workflow using generated data only."),
("Key findings","The generator creates 3,000 users and 12,000 transactions. A chronology audit flags 3,737 pre-signup transactions. After excluding these from chronology-sensitive analysis, 8,263 transactions total KES 10,956,778 and 2,716 users are activated (90.53%). Simulated onboarding conversion is 10.46% in Group A and 13.81% in Group B."),
("Recommendations","Validate transaction chronology in operational pipelines. If real data, consent and governance permit, run a properly randomised and pre-registered onboarding experiment. Monitor activation, retention, complaints and operating cost alongside conversion. Review acquisition channels using downstream value and acquisition cost, not registrations alone."),
("Business impact","With real governed data, this workflow can help separate acquisition volume from activation, identify transaction-value patterns and inform controlled product experiments. No real-world uplift or monetary benefit is claimed."),
("Limitations","All data and outcomes are synthetic and do not represent PesaPap or actual Kenyan customers. The experiment is illustrative, not a field trial. No acquisition costs, profit, customer consent, complaints or service-quality measures are included.")
]
for title,body in sections:
    story.append(Paragraph(title,styles["Heading2"]))
    story.append(Paragraph(body,styles["SmallBody"]))
story.append(Spacer(1,8))
story.append(Paragraph("Privacy: no real customer data or direct identifiers are used. Outputs are aggregate. See data/README.md for the full ethics statement.",styles["SmallBody"]))
SimpleDocTemplate(str(REPORTS/"executive_summary.pdf"),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=15*mm,bottomMargin=15*mm).build(story)

# One-page visual report PDF
visual_story = [
    Paragraph("PesaPap Growth Analytics — Visual Report", styles["Title"]),
    Paragraph("Track A | Synthetic teaching data | Seed 77", styles["Italic"]),
    Spacer(1, 12),
    Paragraph("Headline scorecard", styles["Heading2"]),
]
visual_data = [
    ["Metric", "Value", "Definition"],
    ["Registered users", "3,000", "Distinct generated user IDs"],
    ["Valid transactions", "8,263", "Transactions on/after signup date"],
    ["Transaction value", "KES 10,956,778", "Sum of valid simulated transaction amounts"],
    ["Activated users", "2,716", "Users with at least one valid transaction"],
    ["Activation rate", "90.53%", "Activated / registered users"],
    ["Pre-signup transactions", "3,737 (31.14%)", "Flagged and excluded from chronology-sensitive analysis"],
    ["Group A / B conversion", "10.46% / 13.81%", "Simulated onboarding experiment"],
]
visual_table = Table(visual_data, colWidths=[42*mm, 38*mm, 92*mm], repeatRows=1)
visual_table.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1F4E78")),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
    ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#C8D2E0")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F1F5F9")]),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("FONTSIZE",(0,0),(-1,-1),8),
    ("TOPPADDING",(0,0),(-1,-1),8),
    ("BOTTOMPADDING",(0,0),(-1,-1),8),
]))
visual_story += [visual_table, Spacer(1, 12),
    Paragraph("Business interpretation", styles["Heading2"]),
    Paragraph("The data-quality result is a key finding: nearly one-third of generated transactions pre-date the associated signup date. A robust analytics process must flag and investigate this chronology issue before interpreting activation or customer value.", styles["SmallBody"]),
    Paragraph("The simulated onboarding variant has a higher conversion rate than control in this generated sample. This is a hypothesis for a properly governed real-world test, not proof of a real product effect.", styles["SmallBody"]),
    Paragraph("Limitations: all data is synthetic; amounts are not actual revenue or profit; no real customer identities are present. See data/README.md and reports/executive_summary.md.", styles["SmallBody"])
]
SimpleDocTemplate(str(REPORTS/"visual_report.pdf"),pagesize=A4,rightMargin=15*mm,leftMargin=15*mm,topMargin=14*mm,bottomMargin=14*mm).build(visual_story)

# 8-slide PDF, comfortably within the 10-slide maximum
slides=[
("The decision","Can we improve digital-finance growth by measuring activation and testing onboarding? Stakeholder: hypothetical growth lead. Decision: whether to validate a simplified journey."),
("Data and scope","3,000 generated users, 12,000 generated transactions and 3,000 experiment assignments. NumPy seed 77. No real customer records."),
("Trust the data first","Six dimensions reviewed: completeness, uniqueness, validity, consistency, plausibility and timeliness. 3,737 transactions pre-date signup and are flagged."),
("Growth scorecard","Show registered users, activated users, activation rate, valid transactions, transaction value and average transaction value. State every denominator."),
("What varies?","Compare product and county transaction value, plus acquisition registrations and activation. Generated mixes are not representative of Kenya."),
("Onboarding experiment","Group B conversion 13.81% vs Group A 10.46%. Present absolute difference, relative lift, confidence interval and chi-square p-value from notebook output."),
("Recommendation and limitations","Run a properly powered real-world test only after governance review. Monitor guardrails. Synthetic results do not justify production rollout."),
("Live code walkthrough","3 minutes: run generator; show six-dimension audit, cleaning log and SQLite; show EDA chart; show SQL results, KPI definitions and statistical test.")
]
pdf=canvas.Canvas(str(REPORTS/"slides.pdf"),pagesize=landscape(A4))
W,H=landscape(A4)
for i,(title,body) in enumerate(slides,1):
    pdf.setFillColor(colors.HexColor("#14213d")); pdf.rect(0,H-42*mm,W,42*mm,fill=1,stroke=0)
    pdf.setFillColor(colors.white); pdf.setFont("Helvetica-Bold",23); pdf.drawString(22*mm,H-27*mm,title)
    pdf.setFillColor(colors.HexColor("#26354d")); pdf.setFont("Helvetica",14)
    y=H-75*mm
    for line in textwrap.wrap(body,width=82):
        pdf.drawString(24*mm,y,line); y-=10*mm
    pdf.setFillColor(colors.HexColor("#68758a")); pdf.setFont("Helvetica",9)
    pdf.drawString(22*mm,12*mm,f"PesaPap Growth Analytics • Track A • {i} / {len(slides)}")
    pdf.showPage()
pdf.save()

# Excel stakeholder summary
source=REPORTS/"stakeholder_summary.csv"
with source.open(newline="",encoding="utf-8") as f:
    rows=list(csv.reader(f))
wb=Workbook(); ws=wb.active; ws.title="Stakeholder KPIs"
for row in rows: ws.append(row)
ws.freeze_panes="A2"; ws.auto_filter.ref=ws.dimensions
for cell in ws[1]:
    cell.font=Font(bold=True,color="FFFFFF")
    cell.fill=PatternFill("solid",fgColor="1F4E78")
    cell.alignment=Alignment(wrap_text=True,vertical="center")
for col,width in {"A":30,"B":18,"C":65,"D":20,"E":48}.items(): ws.column_dimensions[col].width=width
for row in ws.iter_rows(min_row=2):
    for cell in row: cell.alignment=Alignment(wrap_text=True,vertical="top")
table=ExcelTable(displayName="StakeholderKPIs",ref=ws.dimensions)
table.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False)
ws.add_table(table)
wb.save(REPORTS/"stakeholder_summary.xlsx")
print("Created reports/executive_summary.pdf, reports/slides.pdf and reports/stakeholder_summary.xlsx")
