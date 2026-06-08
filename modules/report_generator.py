from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os


def generate_report(df, validation, eda, insights, report_folder):

    report_path = os.path.join(report_folder, "analysis_report.pdf")

    doc = SimpleDocTemplate(report_path)
    elements = []
    styles = getSampleStyleSheet()

    # Title
    elements.append(Paragraph("Data Analysis Report", styles["Heading1"]))
    elements.append(Spacer(1, 0.5 * inch))

    # Dataset Overview
    elements.append(Paragraph(f"Dataset Rows: {df.shape[0]}", styles["Normal"]))
    elements.append(Paragraph(f"Dataset Columns: {df.shape[1]}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    # Validation Section
    elements.append(Paragraph("Validation Summary:", styles["Heading2"]))
    elements.append(Paragraph(f"Duplicate Rows: {validation['duplicate_rows']}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    # Insights Section
    elements.append(Paragraph("Key Insights:", styles["Heading2"]))
    elements.append(Spacer(1, 0.2 * inch))

    for insight in insights:
        elements.append(Paragraph(insight, styles["Normal"]))
        elements.append(Spacer(1, 0.2 * inch))

    doc.build(elements)

    return "reports/analysis_report.pdf"
