from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os


def generate_pdf(
    filename,
    match_score,
    ats_score,
    resume_skills,
    matched_skills,
    missing_skills,
    ai_review,
    interview_questions,
    career_suggestions
):

    os.makedirs("reports", exist_ok=True)

    filepath = os.path.join("reports", filename)

    doc = SimpleDocTemplate(filepath)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>CareerIQ Resume Analysis Report</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(f"<b>Resume Match Score:</b> {match_score}%", styles["Normal"]))
    story.append(Paragraph(f"<b>ATS Score:</b> {ats_score}/100", styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Resume Skills</b>", styles["Heading2"]))

    for skill in resume_skills:
        story.append(Paragraph(f"• {skill}", styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Matched Skills</b>", styles["Heading2"]))

    for skill in matched_skills:
        story.append(Paragraph(f"• {skill}", styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    for skill in missing_skills:
        story.append(Paragraph(f"• {skill}", styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>AI Resume Review</b>", styles["Heading2"]))
    story.append(Paragraph(ai_review.replace("\n", "<br/>"), styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Interview Questions</b>", styles["Heading2"]))
    story.append(Paragraph(interview_questions.replace("\n", "<br/>"), styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Career Suggestions</b>", styles["Heading2"]))
    story.append(Paragraph(career_suggestions.replace("\n", "<br/>"), styles["Normal"]))

    doc.build(story)

    return filepath