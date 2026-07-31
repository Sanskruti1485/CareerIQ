from utils.report_generator import generate_pdf

path = generate_pdf(
    filename="sample_report.pdf",
    match_score=85,
    ats_score=90,
    resume_skills=["Python", "SQL", "Java"],
    matched_skills=["Python", "SQL"],
    missing_skills=["Power BI", "Docker"],
    ai_review="Excellent resume. Add more projects.",
    interview_questions="1. Explain Python.\n2. Explain SQL JOIN.",
    career_suggestions="Suitable roles: Data Analyst, AI Engineer."
)

print("PDF Generated Successfully!")
print(path)