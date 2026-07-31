import pandas as pd

# Load skills from CSV
skills_df = pd.read_csv("data/skills.csv")

# Convert all skills to lowercase
skills_list = skills_df["skill"].str.lower().tolist()


def extract_skills(text):
    """
    Extract skills from text.
    """

    text = text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill.title())

    return sorted(list(set(found_skills)))


def calculate_match(resume_skills, jd_skills):
    """
    Calculate skill match.
    """

    matched = list(set(resume_skills) & set(jd_skills))

    missing = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) == 0:
        score = 0
    else:
        score = round((len(matched) / len(jd_skills)) * 100)

    return matched, missing, score