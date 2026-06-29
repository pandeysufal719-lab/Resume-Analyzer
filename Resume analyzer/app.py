import streamlit as st
import PyPDF2

# Skill database
skills_db = [
    "Python",
    "Java",
    "C++",
    "DSA",
    "Machine Learning",
    "Deep Learning",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Git",
    "GitHub"
]

st.set_page_config(page_title="Smart Resume Analyzer")

st.title("📄 Smart Resume Analyzer")
st.write("Upload your resume and get skill analysis.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf_reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    found_skills = []

    for skill in skills_db:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    st.subheader("Detected Skills")

    if found_skills:
        for skill in found_skills:
            st.success(skill)
    else:
        st.warning("No skills detected")

    score = min(len(found_skills) * 10, 100)

    st.subheader("Resume Score")
    st.progress(score)
    st.write(f"Score: {score}/100")

    missing_skills = [
        skill for skill in skills_db
        if skill not in found_skills
    ]

    st.subheader("Recommended Skills")

    if missing_skills:
        for skill in missing_skills:
            st.info(skill)
    else:
        st.success("Excellent Resume!")