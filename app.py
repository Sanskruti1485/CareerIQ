from utils.gemini_ai import (
    ask_gemini,
    generate_resume_review,
    generate_interview_questions,
    career_suggestions,
    resume_summary,
    generate_cover_letter
)
from utils.report_generator import generate_pdf
import streamlit as st
from utils.resume_parser import extract_text
from utils.skill_extractor import extract_skills, calculate_match
from utils.charts import create_pie_chart, create_bar_chart
from utils.ats_score import calculate_ats_score
from utils.predictor import predict_role
from utils.auth import register_user, login_user

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="CareerIQ",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

# -------------------------------------------------
# Load CSS
# -------------------------------------------------
def load_css():
    try:
        with open("assets/style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except:
        pass

load_css()

# -----------------------------
# Login / Signup
# -----------------------------
if not st.session_state.logged_in:

    st.title("🔐 Welcome to CareerIQ")

    option = st.radio(
        "Choose an option",
        ["Login", "Sign Up"]
    )

    if option == "Login":

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(email, password)

            if user:

                st.session_state.logged_in = True
                st.session_state.user = user[1]

                st.success("Login Successful!")

                st.rerun()

            else:

                st.error("Invalid Email or Password")

    else:

        name = st.text_input("Full Name")

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        confirm = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Create Account"):

            if password != confirm:

                st.error("Passwords do not match")

            else:

                success = register_user(
                    name,
                    email,
                    password
                )

                if success:

                    st.success("Account Created Successfully!")

                else:

                    st.error("Email already exists")

    st.stop()

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
with st.sidebar:
    st.success(f"👋 Welcome {st.session_state.user}")

    st.title("📄 CareerIQ")

    st.markdown("---")

    st.subheader("Navigation")

    st.write("🏠 Dashboard")
    st.write("📄 Resume Analysis")
    st.write("📊 Reports")
    st.write("⚙ Settings")

    st.markdown("---")

    st.info("""
CareerIQ analyses your resume and compares it with the Job Description.
""")

    st.markdown("---")

if st.button("🚪 Logout"):

    st.session_state.logged_in = False
    st.session_state.user = None

    st.rerun()

# -------------------------------------------------
# Header
# -------------------------------------------------
st.markdown("""
<div class="card">
<h1>📄 CareerIQ Dashboard</h1>
<p>AI Resume & Job Description Analyzer</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -------------------------------------------------
# Dashboard Cards
# -------------------------------------------------
card1, card2, card3, card4 = st.columns(4)

match_card = card1.empty()
ats_card = card2.empty()
skill_card = card3.empty()
role_card = card4.empty()

match_card.metric("🎯 Resume Match", "0%")
ats_card.metric("📑 ATS Score", "0/100")
skill_card.metric("🛠 Skills Found", "0")
role_card.metric("🧠 Predicted Role", "None")


st.markdown("---")

# -------------------------------------------------
# Upload Section
# -------------------------------------------------
left, right = st.columns([2, 1])

with left:

    uploaded_file = st.file_uploader(
        "📂 Upload Resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "📝 Paste Job Description",
        height=250
    )

with right:

    st.info("""
### 💡 Tips

✅ Upload PDF Resume

✅ Mention Skills

✅ Mention Projects

✅ Mention Internship

✅ Mention Certifications
""")

# -------------------------------------------------
# Process Resume
# -------------------------------------------------
if uploaded_file is not None:

    # Extract Resume Text
    resume_text = extract_text(uploaded_file)

    # Predict Job Role
    predicted_role, confidence = predict_role(resume_text)

    # AI Resume Review
    ai_prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the following resume and provide:

1. Overall Resume Rating out of 10
2. Strengths
3. Weaknesses
4. Missing Skills
5. ATS Improvement Suggestions

Resume:
{resume_text}
"""

    ai_review = ask_gemini(ai_prompt)

    # ATS Score
    ats_score, suggestions = calculate_ats_score(resume_text)

    # Skills
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    # Match Calculation
    matched, missing, score = calculate_match(
        resume_skills,
        jd_skills
    )

    # Dashboard Cards
    match_card.metric("🎯 Resume Match", f"{score}%")
    ats_card.metric("📑 ATS Score", f"{ats_score}/100")
    skill_card.metric("🛠 Skills Found", len(resume_skills))
    role_card.metric("🧠 Predicted Role", predicted_role)

    st.info(f"🎯 Prediction Confidence: {confidence}%")

    st.markdown("---")

    # Resume & Job Description
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Resume Text")
        st.text_area("Resume", resume_text, height=300)

    with col2:
        st.subheader("💼 Job Description")
        st.text_area("Job Description", job_description, height=300)

    st.markdown("---")

    # Skills
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🛠 Resume Skills")

        if resume_skills:
            st.success(", ".join(resume_skills))
        else:
            st.warning("No skills found.")

    with col2:
        st.subheader("💼 Job Description Skills")

        if jd_skills:
            st.info(", ".join(jd_skills))
        else:
            st.warning("No skills found.")

    st.markdown("---")

    # Match Score
    st.subheader("🎯 Resume Match Score")

    st.progress(score / 100)
    st.metric("Overall Match", f"{score}%")

    st.markdown("---")

    # Charts
    st.subheader("📊 Skill Analysis")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.plotly_chart(
            create_pie_chart(matched, missing),
            use_container_width=True
        )

    with chart_col2:
        st.plotly_chart(
            create_bar_chart(matched, missing),
            use_container_width=True
        )

    st.markdown("---")

    # Matched & Missing Skills
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("✅ Matched Skills")

        if matched:
            for skill in matched:
                st.success(skill)
        else:
            st.warning("No matched skills.")

    with col2:
        st.subheader("❌ Missing Skills")

        if missing:
            for skill in missing:
                st.error(skill)
        else:
            st.success("Excellent! No missing skills.")

    st.markdown("---")

    # AI Interview Questions
    st.subheader("🎤 AI Interview Questions")

    if st.button("Generate Interview Questions"):
        with st.spinner("Generating interview questions..."):
            questions = generate_interview_questions(
                resume_text,
                job_description
            )

        st.success("Interview Questions Generated!")
        st.write(questions)

    st.markdown("---")

    # AI Cover Letter
    st.subheader("📄 AI Cover Letter")

    if st.button("Generate Cover Letter"):
        with st.spinner("Generating Cover Letter..."):
            cover_letter = generate_cover_letter(
                resume_text,
                job_description
            )

        st.success("✅ Cover Letter Generated")
        st.write(cover_letter)

    st.markdown("---")

    # ATS Suggestions
    st.subheader("📑 ATS Suggestions")

    if suggestions:
        for item in suggestions:
            st.warning(item)
    else:
        st.success("Your resume is ATS Friendly.")

    st.markdown("---")

    # AI Review
    st.subheader("🤖 AI Resume Review")
    st.write(ai_review)

    st.markdown("---")

    # PDF Report
    st.subheader("📥 Download Resume Report")

    if st.button("Generate PDF Report"):

        with st.spinner("Generating Report..."):

            pdf_path = generate_pdf(
                filename="CareerIQ_Report.pdf",
                match_score=score,
                ats_score=ats_score,
                resume_skills=resume_skills,
                matched_skills=matched,
                missing_skills=missing,
                ai_review=ai_review,
                interview_questions=questions if 'questions' in locals() else "Not Generated",
                career_suggestions="Not Generated"
            )

        st.success("✅ PDF Generated Successfully!")

        with open(pdf_path, "rb") as pdf_file:
            st.download_button(
                label="📥 Download Report",
                data=pdf_file,
                file_name="CareerIQ_Report.pdf",
                mime="application/pdf"
            )

# -------------------------------------------------
# Footer
# -------------------------------------------------
st.markdown("---")

st.caption("© 2026 CareerIQ | AI Resume & ATS Analyzer")