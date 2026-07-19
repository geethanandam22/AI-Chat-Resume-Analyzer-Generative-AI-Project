from utils.gemini import client

def generate_interview_questions(resume_text, job_description):

    prompt = f"""
You are an expert Technical Interviewer.

Using the resume and job description below, generate:

1. 10 Technical Interview Questions
2. 5 HR Interview Questions
3. 5 Behavioral Questions
4. 5 Project-Based Questions
5. Tips to crack the interview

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