# import os
# from dotenv import load_dotenv
# from google import genai

# load_dotenv()

# client = genai.Client(
#     api_key=os.getenv("GEMINI_API_KEY")
# )

# def analyze_resume(resume_text):

#     prompt = f"""
# You are an expert AI Resume Reviewer.

# Analyze the following resume.

# Give:

# 1. ATS Score (out of 100)

# 2. Resume Summary

# 3. Strengths

# 4. Weaknesses

# 5. Missing Skills

# 6. Suggestions to Improve

# Resume:

# {resume_text}
# """

#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=prompt
#     )

#     return response.text
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def analyze_resume(resume_text):

    prompt = f"""
You are an expert AI Resume Reviewer.

Analyze the following resume.

Give:

1. ATS Score (out of 100)

2. Resume Summary

3. Strengths

4. Weaknesses

5. Missing Skills

6. Suggestions to Improve

Resume:

{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text