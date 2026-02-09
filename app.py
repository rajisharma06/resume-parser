import streamlit as st
from parser.resume_parser import ResumeParser

st.title("Resume Parser App")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")

if uploaded_file:
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.read())

    parser = ResumeParser("temp_resume.pdf")
    result = parser.parse()

    st.subheader("Extracted Information")
    st.json(result)
