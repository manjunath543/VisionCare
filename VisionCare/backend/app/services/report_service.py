from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BACKEND_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = BACKEND_ROOT / "uploads" / "reports"

DISCLAIMER = (
    "This AI-based result is intended for research, educational and decision-support "
    "purposes. It is not a substitute for examination or diagnosis by a qualified "
    "eye-care professional."
)

RECOMMENDATIONS = {
    "Normal": (
        "No high-probability disease signal was detected. Continue routine eye care "
        "and follow-up as advised by a clinician."
    ),
    "Diabetic Retinopathy": (
        "Findings are consistent with diabetic retinopathy screening risk. Prompt "
        "review by an ophthalmologist is recommended, especially if the patient has diabetes."
    ),
    "Glaucoma": (
        "Findings suggest possible glaucomatous risk. Refer for comprehensive glaucoma "
        "assessment including intraocular pressure and optic nerve evaluation."
    ),
    "Cataract": (
        "Findings are consistent with cataract screening risk. Refer to an ophthalmologist "
        "for visual-function assessment and management options."
    ),
    "AMD": (
        "Findings suggest possible age-related macular degeneration. Refer to a retina "
        "specialist for confirmation and monitoring."
    ),
}

NAVY = colors.HexColor("#0F3D68")
TEAL = colors.HexColor("#1A7A6D")
LIGHT = colors.HexColor("#F4F7FB")
LINE = colors.HexColor("#D5DEE8")


def ensure_reports_dir() -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    return REPORTS_DIR


def recommendation_for(disease: str) -> str:
    return RECOMMENDATIONS.get(
        disease,
        "Clinical correlation is advised. Refer the patient to a qualified eye-care professional.",
    )


def generate_screening_pdf(
    *,
    dest: Path,
    patient_name: str,
    patient_id: str,
    age: str,
    gender: str,
    date_text: str,
    image_path: Path | None,
    disease: str,
    confidence: float,
    probabilities: dict,
) -> None:
    ensure_reports_dir()
    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "VCTitle",
        parent=styles["Title"],
        fontName="Times-Bold",
        fontSize=16,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=6,
    )
    subtitle = ParagraphStyle(
        "VCSub",
        parent=styles["Normal"],
        fontName="Times-Italic",
        fontSize=10,
        textColor=TEAL,
        alignment=TA_CENTER,
        spaceAfter=14,
    )
    heading = ParagraphStyle(
        "VCHead",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=12,
        textColor=NAVY,
        spaceBefore=10,
        spaceAfter=6,
    )
    body = ParagraphStyle(
        "VCBody",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=10,
        leading=14,
        alignment=TA_JUSTIFY,
    )
    small = ParagraphStyle(
        "VCSmall",
        parent=styles["Normal"],
        fontName="Times-Italic",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#444444"),
        alignment=TA_JUSTIFY,
    )

    doc = SimpleDocTemplate(
        str(dest),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        title="VisionCare AI Retinal Screening Report",
        author="VisionCare",
    )

    story = [
        Paragraph("VISIONCARE AI RETINAL SCREENING REPORT", title),
        Paragraph("RetinaSense decision-support screening", subtitle),
    ]

    info = [
        ["Patient Name", patient_name, "Patient ID", patient_id],
        ["Age", age, "Gender", gender],
        ["Date", date_text, "Predicted Condition", disease],
    ]
    info_table = Table(info, colWidths=[32 * mm, 58 * mm, 40 * mm, 50 * mm])
    info_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), LIGHT),
                ("BACKGROUND", (2, 0), (2, -1), LIGHT),
                ("FONTNAME", (0, 0), (0, -1), "Times-Bold"),
                ("FONTNAME", (2, 0), (2, -1), "Times-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Times-Roman"),
                ("FONTNAME", (3, 0), (3, -1), "Times-Roman"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("TEXTCOLOR", (0, 0), (-1, -1), NAVY),
                ("BOX", (0, 0), (-1, -1), 0.4, LINE),
                ("INNERGRID", (0, 0), (-1, -1), 0.3, LINE),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.extend([info_table, Spacer(1, 8)])

    story.append(Paragraph("Retinal Image", heading))
    if image_path and image_path.is_file():
        img = Image(str(image_path))
        img._restrictSize(90 * mm, 90 * mm)
        img.hAlign = "CENTER"
        story.extend([img, Spacer(1, 6)])
    else:
        story.append(Paragraph("Retinal image was not available on disk.", body))

    story.append(Paragraph("AI Screening Result", heading))
    story.append(
        Paragraph(
            f"<b>Predicted Condition:</b> {disease}<br/>"
            f"<b>Confidence:</b> {confidence:.1f}%",
            body,
        )
    )
    story.append(Spacer(1, 8))

    rows = [["Condition", "Probability (%)"]]
    labels = [
        ("Normal", "normal"),
        ("Diabetic Retinopathy", "diabetic_retinopathy"),
        ("Glaucoma", "glaucoma"),
        ("Cataract", "cataract"),
        ("AMD", "amd"),
    ]
    for label, key in labels:
        value = float(probabilities.get(key, 0))
        rows.append([label, f"{value:.1f}"])

    prob_table = Table(rows, colWidths=[110 * mm, 70 * mm])
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Times-Roman"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.4, NAVY),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]
    disease_key = {
        "Normal": "normal",
        "Diabetic Retinopathy": "diabetic_retinopathy",
        "Glaucoma": "glaucoma",
        "Cataract": "cataract",
        "AMD": "amd",
    }.get(disease)
    for i, (_, key) in enumerate(labels, start=1):
        if key == disease_key:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#E6F4F1")))
            style_cmds.append(("FONTNAME", (0, i), (-1, i), "Times-Bold"))
    prob_table.setStyle(TableStyle(style_cmds))
    story.append(prob_table)

    rec = recommendation_for(disease)
    story.append(Paragraph("Recommendation", heading))
    story.append(Paragraph(rec, body))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Disclaimer", heading))
    story.append(Paragraph(DISCLAIMER, small))

    doc.build(story)
