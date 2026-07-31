import os
from dotenv import load_dotenv
from google import genai

# --------------------------------------------
# Load Environment Variables
# --------------------------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# --------------------------------------------
# Gemini Client
# --------------------------------------------
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.6-flash"


# --------------------------------------------
# Generic Gemini Function
# --------------------------------------------
def ask_gemini(prompt):
    """
    Send a prompt to Gemini and return the response.
    """
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if response.text:
            return response.text

        return "No response generated."

    except Exception as e:
        return f"Error: {str(e)}"


# --------------------------------------------
# AI Resume Review
# --------------------------------------------
def generate_resume_review(resume_text):

    prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the resume below.

Provide:

1. Overall Resume Rating (out of 10)
2. Strengths
3. Weaknesses
4. Missing Skills
5. ATS Improvement Suggestions

Resume:

{resume_text}
"""

    return ask_gemini(prompt)


# --------------------------------------------
# AI Interview Questions
# --------------------------------------------
def generate_interview_questions(resume_text, job_description):

    prompt = f"""
You are a Senior Technical Interviewer.

Based on the resume and job description below generate:

1. Five Technical Interview Questions

2. Three HR Interview Questions

3. Two Project Based Questions

Resume:

{resume_text}

Job Description:

{job_description}
"""

    return ask_gemini(prompt)


# --------------------------------------------
# AI Career Suggestions
# --------------------------------------------
def career_suggestions(resume_text):

    prompt = f"""
Read the resume below.

Suggest:

1. Best Job Roles

2. Missing Skills

3. Certifications

4. Learning Roadmap

Resume:

{resume_text}
"""

    return ask_gemini(prompt)


# --------------------------------------------
# AI Resume Summary
# --------------------------------------------
def resume_summary(resume_text):

    prompt = f"""
Summarize the following resume professionally in 5-6 lines.

Resume:

{resume_text}
"""

    return ask_gemini(prompt)

def generate_cover_letter(resume_text, job_description):

    prompt = f"""
You are a professional HR manager.

Using the resume and job description below, write a professional one-page cover letter.

Resume:
{resume_text}

Job Description:
{job_description}

The cover letter should include:
- Introduction
- Why the candidate is suitable
- Relevant skills
- Closing paragraph
"""

    return ask_gemini(prompt)