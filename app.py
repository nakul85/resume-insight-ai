from utils.recommendations import get_missing_skills
from utils.matcher import calculate_match_score
from utils.skill_extractor import extract_skills
import streamlit as st
from utils.pdf_parser import extract_text_from_pdf

st.set_page_config(
    page_title="Resume Insight AI",
    page_icon="📄",
    layout="wide"
)

st.title("Resume Insight AI")
st.subheader("AI-Powered Resume Analyzer")

uploaded_resume = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)

if uploaded_resume:
    resume_text = extract_text_from_pdf(uploaded_resume)

    st.success("Resume uploaded successfully!")

    st.subheader("Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=250
    )

    skills = extract_skills(resume_text)

    st.subheader("Extracted Skills")

    if skills:
        st.success(f"Found {len(skills)} skills!")

        for skill in skills:
            st.write(f"✅ {skill}")

    else:
        st.warning("No skills detected.")

    st.subheader("Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250
)

if job_description:

    with st.spinner("Analyzing resume match..."):

        match_score = calculate_match_score(
            resume_text,
            job_description
        )

    st.subheader("Resume Match Score")

    st.progress(int(match_score))

    st.metric(
        label="Match Score",
        value=f"{match_score}%"
    )

    if match_score >= 80:
        st.success("Excellent match!")

    elif match_score >= 60:
        st.warning("Good match. Consider improving your resume.")

    else:
        st.error("Low match score. Add more relevant skills.")

    missing_skills = get_missing_skills(
        resume_text,
        job_description
    )

    st.subheader("Skill Gap Analysis")

    if missing_skills:
        skill_count = len(missing_skills)
        skill_word = "skill" if skill_count == 1 else "skills"
        st.warning(
            f"You may want to add {skill_count} relevant {skill_word}:"
        )

        for skill in missing_skills:
            st.write(f"❌ {skill}")

    else:
        st.success(
            "Amazing! Your resume covers all detected job skills. 🎉"
        )