import re

def calculate_ats_score(resume_text):

    score = 0
    suggestions = []

    text = resume_text.lower()

    # Contact Information
    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", resume_text):
        score += 10
    else:
        suggestions.append("Add an email address.")

    if re.search(r"\d{10}", resume_text):
        score += 10
    else:
        suggestions.append("Add a phone number.")

    # LinkedIn
    if "linkedin" in text:
        score += 10
    else:
        suggestions.append("Add your LinkedIn profile.")

    # GitHub
    if "github" in text:
        score += 10
    else:
        suggestions.append("Add your GitHub profile.")

    # Education
    if "education" in text:
        score += 15
    else:
        suggestions.append("Add an Education section.")

    # Skills
    if "skills" in text:
        score += 15
    else:
        suggestions.append("Add a Skills section.")

    # Projects
    if "project" in text:
        score += 15
    else:
        suggestions.append("Add Projects.")

    # Experience / Internship
    if "experience" in text or "internship" in text:
        score += 15
    else:
        suggestions.append("Mention internships or experience.")

    return score, suggestions