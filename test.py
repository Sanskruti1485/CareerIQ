from utils.gemini_ai import generate_resume_review

text = """
John Doe

Skills:
Python
Java
SQL
Machine Learning

Projects:
CareerIQ Resume Analyzer
"""

print(generate_resume_review(text))