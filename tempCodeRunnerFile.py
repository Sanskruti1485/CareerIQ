import streamlit as st
from utils.resume_parser import extract_text
from utils.skill_extractor import extract_skills, calculate_match

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="CareerIQ",
    page_icon="📄",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------
st.title("📄 CareerIQ")
st.subheader("AI Resume & Job Description Analyzer")

# -------------------------------
# Resume Upload
# -------------------------------
uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# -------------------------------
# Job Description Input
# -------------------------------
job_description = st.text_area(
    "Paste Job Description Here",
    height=250
)

# -------------------------------
# Process Resume
# -------------------------------
if uploaded_file is not None:

    st.success("✅ Resume Uploaded Successfully!")

    # Extract Resume Text
    resume_text = extract_text(uploaded_file)

    # Extract Skills
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    # -------------------------------
    # Resume Text
    # -------------------------------
    st.subheader("📄 Resume Text")

    st.text_area(
        "Resume",
        resume_text,
        height=250
    )

    # -------------------------------
    # Resume Skills
    # -------------------------------
    st.subheader("🛠 Resume Skills")

    if resume_skills:
        st.write(resume_skills)
    else:
        st.warning("No skills found in Resume.")

    # -------------------------------
    # Job Description
    # -------------------------------
    st.subheader("💼 Job Description")

    st.text_area(
        "Job Description",
        job_description,
        height=200
    )

    # -------------------------------
    # Job Description Skills
    # -------------------------------
    st.subheader("💼 Job Description Skills")

    if jd_skills:
        st.write(jd_skills)
    else:
        st.warning("No skills found in Job Description.")

    # -------------------------------
    # Match Calculation
    # -------------------------------
    matched, missing, score = calculate_match(
        resume_skills,
        jd_skills
    )

    # -------------------------------
    # Match Score
    # -------------------------------
    st.subheader("📊 Resume Match Score")

    st.progress(score / 100)

    st.metric(
        label="Overall Match",
        value=f"{score}%"
    )

    # -------------------------------
    # Matched Skills
    # -------------------------------
    st.subheader("✅ Matched Skills")

    if matched:
        st.success(", ".join(matched))
    else:
        st.warning("No matched skills found.")

    # -------------------------------
    # Missing Skills
    # -------------------------------
    st.subheader("❌ Missing Skills")

    if missing:
        st.error(", ".join(missing))
    else:
        st.success("No missing skills. Excellent match! 🎉")