from utils.gemini import client

def chat_with_resume(resume_text, user_question):

    prompt = f"""
You are an AI Career Assistant.

Use ONLY the resume below to answer the user's question.

Resume:
{resume_text}

Question:
{user_question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text