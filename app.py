import streamlit as st
from parser import extract_text
from matcher import extract_skills, calculate_similarity 
from chatbot import improve_resume

st.title("AI Resume Scanner")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf","docx"])

job_desc = st.text_area("Paste Job Description")

if uploaded_file:

    resume_text = extract_text(uploaded_file)

    skills = extract_skills(resume_text)

    st.subheader("Detected Skills")
    st.write(skills)

    if job_desc:

        score = calculate_similarity(resume_text, job_desc)

        st.subheader("Resume Match Score")
        st.write(str(score) + "%") 
        st.subheader("AI Resume Improvement")

st.subheader("AI Resume Suggestions")

if st.button("Improve Resume"):
    tips = improve_resume(resume_text)

    for tip in tips:
        st.write("•", tip)