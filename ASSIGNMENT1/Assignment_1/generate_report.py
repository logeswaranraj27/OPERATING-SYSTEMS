from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, PageBreak
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parent
output = root / "Assignment_1_Report.pdf"

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "AssignmentBody",
    parent=styles["BodyText"],
    fontName="Helvetica",
    fontSize=9,
    leading=12,
    alignment=TA_LEFT,
)

doc = SimpleDocTemplate(
    str(output),
    pagesize=A4,
    rightMargin=36,
    leftMargin=36,
    topMargin=36,
    bottomMargin=36,
)
story = []

def add_markdown(path):
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.rstrip()
        if not line:
            story.append(Spacer(1, 5))
        elif line.startswith("# "):
            story.append(Paragraph(escape(line[2:]), styles["Title"]))
        elif line.startswith("## "):
            story.append(Paragraph(escape(line[3:]), styles["Heading2"]))
        elif line.startswith("### "):
            story.append(Paragraph(escape(line[4:]), styles["Heading3"]))
        elif line.startswith("|"):
            story.append(Preformatted(escape(line), body))
        elif line.startswith("- ") or line.startswith("* ") or line[:1].isdigit():
            story.append(Paragraph(escape(line), body))
        else:
            story.append(Paragraph(escape(line), body))

add_markdown(root / "Assignment_1_Report.md")

for task in range(1, 13):
    task_dir = root / f"Task{task:02d}"
    analysis_dir = task_dir / "2_Design_Analysis"
    if analysis_dir.exists():
        story.append(PageBreak())
        md_files = sorted(analysis_dir.glob("*.md"))
        for md_file in md_files:
            add_markdown(md_file)

story.append(PageBreak())
story.append(Paragraph("Measured Execution Evidence", styles["Heading1"]))
evidence = root / "Task10" / "3_Experiments" / "measured_output.txt"
story.append(Preformatted(escape(evidence.read_text(encoding="utf-8")), body))

doc.build(story)
print(output)

for task in range(1, 13):
    task_dir = root / f"Task{task:02d}"
    analysis_dir = task_dir / "2_Design_Analysis"
    md_files = sorted(analysis_dir.glob("*.md")) if analysis_dir.exists() else []
    if not md_files:
        continue

    task_output = task_dir / f"Task{task:02d}_Final_Report.pdf"
    task_doc = SimpleDocTemplate(
        str(task_output),
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )
    task_story = []
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        for line in text.splitlines():
            line = line.rstrip()
            if not line:
                task_story.append(Spacer(1, 5))
            elif line.startswith("# "):
                task_story.append(Paragraph(escape(line[2:]), styles["Title"]))
            elif line.startswith("## "):
                task_story.append(Paragraph(escape(line[3:]), styles["Heading2"]))
            elif line.startswith("### "):
                task_story.append(Paragraph(escape(line[4:]), styles["Heading3"]))
            elif line.startswith("|"):
                task_story.append(Preformatted(escape(line), body))
            else:
                task_story.append(Paragraph(escape(line), body))

    task_doc.build(task_story)
    print(task_output)
