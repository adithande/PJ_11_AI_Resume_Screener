import streamlit as st
from PyPDF2 import PdfReader
import re

st.title("AI Resume Screening Assistant")

skills = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "aws",
    "docker",
    "git",
    "power bi",
    "tableau",
    "excel"
]

# jobs_skills_weight = {
#     "python": 5,
#     "sql": 5,
#     "machine learning": 5,
#     "deep learning": 4,
#     "aws": 4,
#     "docker": 4,
#     "scikit-learn": 3,
#     "git": 2,
#     "pandas": 2
# }

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text
def extract_skills(text):
    text = text.lower()
    found_skills = []
    for skill in skills:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found_skills.append(skill)
    return list(set(found_skills))

uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
if uploaded_file:
    resume_text  = extract_text(uploaded_file)
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    matched_skills = set(resume_skills).intersection(set(job_skills)
)
    score = (len(matched_skills) /len(job_skills)
) * 100
    missing_skills = list(
    set(job_skills) - set(resume_skills))
    st.metric("Match Score",f"{score:.2f}%")
    st.progress(
    int(score)
    )
    st.subheader("Detected Skills")

    st.markdown(
    " | ".join(
        [f"`{skill}`" for skill in resume_skills]
    )
)

    st.subheader("Matched Skills")

    st.write(
    list(matched_skills)
    )

    st.subheader("Missing Skills")

    st.write(missing_skills)

    

    if score >= 80:

        st.success(
            "Excellent Match"
        )

    elif score >= 55:

        st.warning(
            "Good Match"
        )

    else:

        st.error(
            "Needs Skill Improvement"
        )



