from utils.gemini import client

def generate_cover_letter(resume_text, job_description):

    prompt = f"""
You are a professional career coach.

Write a professional cover letter using the resume and job description below.

Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text