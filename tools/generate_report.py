from pathlib import Path

from PIL import Image, ImageOps
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image as RLImage,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
IMG_DIR = DOCS / "images"
OUT_DIR = DOCS / "report"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT = OUT_DIR / "head_tilt_controlled_wheelchair_report.pdf"


def prepared_image(src: Path, name: str, width: int = 900, height: int = 1100) -> Path:
    """Create a clean report-friendly image copy with the phone screenshot bars cropped."""
    out_dir = ROOT / "tmp" / "report_images"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / name

    image = Image.open(src).convert("RGB")
    # The source WhatsApp images include black phone UI bars. Crop them for the report.
    crop_top = int(image.height * 0.09)
    crop_bottom = int(image.height * 0.92)
    image = image.crop((0, crop_top, image.width, crop_bottom))
    image = ImageOps.contain(image, (width, height), Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", (width, height), "white")
    canvas.paste(image, ((width - image.width) // 2, (height - image.height) // 2))
    canvas.save(out, quality=94)
    return out


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.drawCentredString(A4[0] / 2, 0.45 * inch, str(doc.page))
    canvas.restoreState()


def image_flowable(path: Path, caption: str, max_width: float = 4.8 * inch):
    img = Image.open(path)
    ratio = img.height / img.width
    flow = [
        RLImage(str(path), width=max_width, height=max_width * ratio),
        Spacer(1, 6),
        Paragraph(caption, STYLES["Caption"]),
        Spacer(1, 14),
    ]
    return flow


styles = getSampleStyleSheet()
STYLES = {
    "Title": ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontName="Times-Bold",
        fontSize=24,
        leading=30,
        alignment=TA_CENTER,
        spaceAfter=24,
    ),
    "Heading1": ParagraphStyle(
        "Heading1",
        parent=styles["Heading1"],
        fontName="Times-Bold",
        fontSize=18,
        leading=22,
        spaceBefore=12,
        spaceAfter=10,
    ),
    "Heading2": ParagraphStyle(
        "Heading2",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=14,
        leading=18,
        spaceBefore=10,
        spaceAfter=8,
    ),
    "Body": ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=11,
        leading=15,
        alignment=TA_LEFT,
        spaceAfter=8,
    ),
    "Caption": ParagraphStyle(
        "Caption",
        parent=styles["BodyText"],
        fontName="Times-Italic",
        fontSize=9,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#333333"),
    ),
}


def bullet(text: str) -> Paragraph:
    return Paragraph(f"- {text}", STYLES["Body"])


def build_report():
    front = prepared_image(IMG_DIR / "prototype-front.jpeg", "prototype-front-report.jpg")
    angle = prepared_image(IMG_DIR / "prototype-angle.jpeg", "prototype-angle-report.jpg")

    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
        title="Head Tilt Controlled Wheelchair Project Report",
        author="Head Tilt Controlled Wheelchair Project",
    )

    story = []
    story.append(Paragraph("Head Tilt Controlled Wheelchair", STYLES["Title"]))
    story.append(Paragraph("Project Report", STYLES["Heading2"]))
    story.append(Paragraph("Prepared from reconstructed repository files and real prototype media.", STYLES["Body"]))
    story.append(Spacer(1, 18))
    story.extend(image_flowable(front, "Figure 1: Real prototype front view with electronics mounted below the seat.", 4.2 * inch))
    story.append(PageBreak())

    story.append(Paragraph("Abstract", STYLES["Heading1"]))
    story.append(
        Paragraph(
            "This project presents a low-cost head tilt controlled wheelchair for users with limited limb movement. "
            "A head-mounted GY-61 / ADXL335 accelerometer senses tilt direction. An Arduino UNO processes the "
            "sensor values and transmits movement commands through an NRF24L01+ radio module. A second Arduino "
            "UNO receives the commands and drives the wheelchair motors through an L293D motor driver.",
            STYLES["Body"],
        )
    )

    story.append(Paragraph("Objectives", STYLES["Heading1"]))
    for item in [
        "Design a wheelchair control system that can be operated using head gestures.",
        "Use low-cost and locally available components.",
        "Provide wireless separation between the headband unit and wheelchair base.",
        "Include a receiver-side failsafe that stops motors if communication is lost.",
        "Prepare a repository that includes firmware, documentation, report, media, and testing notes.",
    ]:
        story.append(bullet(item))

    story.append(Paragraph("Prototype Evidence", STYLES["Heading1"]))
    story.extend(image_flowable(angle, "Figure 2: Real prototype angle view showing frame, seat, footrest, motors, and wiring.", 4.4 * inch))

    story.append(Paragraph("System Architecture", STYLES["Heading1"]))
    data = [
        ["Subsystem", "Main Components", "Function"],
        ["Headband transmitter", "GY-61 / ADXL335, Arduino UNO, NRF24L01+", "Detects head tilt and sends command packets."],
        ["Wheelchair receiver", "NRF24L01+, Arduino UNO, L293D", "Receives command and drives motors."],
        ["Power system", "12V battery, 5V regulator, 3.3V regulator", "Supplies motors, controller, and radio modules."],
        ["Mechanical frame", "Metal chair frame, seat, footrest, motor mounts", "Carries user and supports drive hardware."],
    ]
    table = Table(data, colWidths=[1.35 * inch, 2.15 * inch, 2.6 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF5")),
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Times-Roman"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("LEADING", (0, 0), (-1, -1), 11),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#B8C0CC")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FAFBFC")]),
            ]
        )
    )
    story.append(table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Implementation", STYLES["Heading1"]))
    story.append(
        Paragraph(
            "The transmitter firmware samples analog X, Y, and Z accelerometer values. During startup, it records "
            "the neutral head position. Direction commands are generated by comparing live readings against this "
            "neutral value. The receiver applies the command to the left and right motor driver pins. If no packet "
            "arrives within the timeout window, the receiver stops all motors.",
            STYLES["Body"],
        )
    )

    story.append(Paragraph("Testing", STYLES["Heading1"]))
    for item in [
        "Neutral head position keeps the motors stopped.",
        "Forward tilt drives both motors forward.",
        "Left and right tilt rotate the chair in the corresponding direction.",
        "Radio loss triggers the receiver failsafe and stops the motors.",
        "The included video file records a real prototype demonstration.",
    ]:
        story.append(bullet(item))

    story.append(Paragraph("Future Work", STYLES["Heading1"]))
    for item in [
        "Add a hardware emergency stop switch before user trials.",
        "Replace L293D with a higher-current driver for heavier loads.",
        "Add PWM speed control and ramping for smoother motion.",
        "Add health monitoring sensors and GSM/GPRS emergency alerts.",
        "Design a protective enclosure for wiring and electronics.",
    ]:
        story.append(bullet(item))

    story.append(Paragraph("Repository Deliverables", STYLES["Heading1"]))
    for item in [
        "Firmware for transmitter and receiver Arduino boards.",
        "Wiring, assembly, testing, and bill-of-materials documentation.",
        "Real prototype photos and demo video.",
        "Generated PDF report and Markdown project report.",
    ]:
        story.append(bullet(item))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(OUTPUT)


if __name__ == "__main__":
    build_report()

