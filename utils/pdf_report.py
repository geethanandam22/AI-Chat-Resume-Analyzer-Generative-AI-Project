# from reportlab.platypus import SimpleDocTemplate, Paragraph
# from reportlab.lib.styles import getSampleStyleSheet

# def create_pdf_report(filename, analysis):

#     doc = SimpleDocTemplate(filename)
#     styles = getSampleStyleSheet()

#     story = []

#     story.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles["Heading1"]))
#     story.append(Paragraph("<br/>", styles["Normal"]))

#     for line in analysis.split("\n"):
#         if line.strip():
#             story.append(Paragraph(line, styles["BodyText"]))

#     doc.build(story)
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf_report(filename, analysis):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles["Heading1"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    for line in analysis.split("\n"):
        if line.strip():
            story.append(Paragraph(line, styles["BodyText"]))

    doc.build(story)