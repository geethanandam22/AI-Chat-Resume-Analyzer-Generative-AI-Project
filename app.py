import streamlit as st

from utils.pdf_reader import extract_text
from utils.gemini import analyze_resume
from utils.jd_match import match_resume_with_jd
from utils.chat import chat_with_resume
from utils.dashboard import extract_ats_score
from utils.pdf_report import create_pdf_report
from utils.cover_letter import generate_cover_letter
from utils.interview import generate_interview_questions   



# Page Configuration
st.set_page_config(
    page_title="AI Chat Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)



# Header
st.title("🤖 AI Chat Resume Analyzer")

st.write(
    "Upload your resume and get AI-powered resume analysis, ATS score, "
    "job matching, AI chat, cover letter generation, and interview preparation."
)



# Sidebar

st.sidebar.title("About")

st.sidebar.info("""
### AI Chat Resume Analyzer

✅ ATS Score

✅ Resume Analysis

✅ Resume Summary

✅ Strengths & Weaknesses

✅ Missing Skills

✅ Resume vs Job Description

✅ AI Chat with Resume

✅ AI Cover Letter Generator

✅ AI Interview Question Generator

✅ Download PDF Report

Powered by Google Gemini AI
""")



# Upload Resume

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)



# Job Description

job_description = st.text_area(
    "📋 Paste Job Description",
    height=200,
    placeholder="Paste the complete Job Description here..."
)


if uploaded_file:

    resume_text = extract_text(uploaded_file)

    st.success("✅ Resume Uploaded Successfully")

    st.write("**File Name:**", uploaded_file.name)
    st.write(
        "**File Size:**",
        round(uploaded_file.size / 1024, 2),
        "KB"
    )


   
    # Tabs
   
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
        [
            "📄 Resume",
            "🤖 Analysis",
            "📋 JD Match",
            "💬 AI Chat",
            "✉️ Cover Letter",
            "🎤 Interview Prep"
        ]
    )


    
    # Resume Tab
  
    with tab1:

        st.subheader("📄 Extracted Resume")

        st.text_area(
            "Resume",
            resume_text,
            height=450
        )


    
    # Resume Analysis
    
    with tab2:

        if st.button("🤖 Analyze Resume"):

            with st.spinner("Analyzing Resume..."):

                result = analyze_resume(resume_text)


            ats_score = extract_ats_score(result)


            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "ATS Score",
                    f"{ats_score}/100"
                )


            with col2:

                if ats_score >= 80:
                    status = "Excellent"

                elif ats_score >= 60:
                    status = "Good"

                else:
                    status = "Needs Improvement"


                st.metric(
                    "Resume Status",
                    status
                )


            with col3:

                st.metric(
                    "Analysis",
                    "Completed"
                )


            st.progress(ats_score / 100)


            st.divider()


            st.subheader("🤖 AI Resume Analysis")

            st.markdown(result)


            create_pdf_report(
                "resume_report.pdf",
                result
            )


            with open(
                "resume_report.pdf",
                "rb"
            ) as pdf_file:


                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_file,
                    file_name="AI_Resume_Report.pdf",
                    mime="application/pdf"
                )



   
    # Resume vs JD Match
    
    with tab3:


        if st.button("📋 Match Resume with JD"):


            if job_description.strip() == "":

                st.warning(
                    "Please paste the Job Description."
                )


            else:


                with st.spinner(
                    "Matching Resume with Job Description..."
                ):


                    jd_result = match_resume_with_jd(
                        resume_text,
                        job_description
                    )


                st.success(
                    "✅ Matching Completed"
                )


                st.markdown(jd_result)



    
    # AI Chat
    
    with tab4:


        question = st.text_input(
            "Ask anything about your resume"
        )


        if st.button("💬 Ask AI"):


            if question.strip() == "":

                st.warning(
                    "Please enter a question."
                )


            else:


                with st.spinner(
                    "Thinking..."
                ):


                    answer = chat_with_resume(
                        resume_text,
                        question
                    )


                st.success(
                    "✅ AI Response"
                )


                st.write(answer)



    
    # Cover Letter Generator
    
    with tab5:


        st.subheader(
            "✉️ AI Cover Letter Generator"
        )


        if st.button(
            "Generate Cover Letter"
        ):


            if job_description.strip() == "":

                st.warning(
                    "Please paste the Job Description."
                )


            else:


                with st.spinner(
                    "Generating Cover Letter..."
                ):


                    letter = generate_cover_letter(
                        resume_text,
                        job_description
                    )


                st.success(
                    "✅ Cover Letter Generated"
                )


                st.markdown(letter)



    
    # Interview Preparation
   
    with tab6:


        st.subheader(
            "🎤 AI Interview Question Generator"
        )


        if st.button(
            "Generate Interview Questions"
        ):


            if job_description.strip() == "":

                st.warning(
                    "Please paste the Job Description."
                )


            else:


                with st.spinner(
                    "Generating Interview Questions..."
                ):


                    questions = generate_interview_questions(
                        resume_text,
                        job_description
                    )


                st.success(
                    "✅ Interview Questions Generated"
                )


                st.markdown(questions)