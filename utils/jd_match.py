from utils.gemini import client

def match_resume_with_jd(resume_text, job_description):

    prompt = f"""
You are an ATS Resume Expert.

Compare the following Resume with the Job Description.

Provide your response in this format:

# Resume Match Score
(out of 100)

# Matching Skills

# Missing Skills

# Strengths

# Weaknesses

# Suggestions to Improve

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