import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.text_extraction import *
from utils.preprocessing import *
from utils.skill_extraction import *
from utils.ranking import *

st.set_page_config(
    page_title="ResumeIQ",
    layout="wide"
)

st.title("ResumeIQ - AI Resume Screening System")

job_file = st.file_uploader(
    "Upload Job Description",
    type=["txt"]
)

resume_files = st.file_uploader(
    "Upload Resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

if job_file and resume_files:

    job_desc = job_file.read().decode("utf-8")

    processed_jd = preprocess_text(job_desc)

    resume_texts = []
    names = []
    skills_list = []

    for file in resume_files:

        if file.name.endswith(".pdf"):
            text = extract_text_from_pdf(file)

        elif file.name.endswith(".docx"):
            text = extract_text_from_docx(file)

        else:
            st.error("Unsupported File Format")
            continue

        names.append(file.name)

        skills = extract_skills(text)

        skills_list.append(", ".join(skills))

        resume_texts.append(
            preprocess_text(text)
        )

    scores = rank_candidates(
        processed_jd,
        resume_texts
    )

    results = pd.DataFrame({
        "Candidate": names,
        "Skills": skills_list,
        "Match Score":
        [round(score * 100, 2)
         for score in scores]
    })

    results = results.sort_values(
        by="Match Score",
        ascending=False
    )

    results["Rank"] = range(
        1,
        len(results)+1
    )

    st.subheader("Candidate Ranking")

    st.dataframe(results)

    fig, ax = plt.subplots()

    ax.bar(
        results["Candidate"],
        results["Match Score"]
    )

    plt.xticks(rotation=45)

    st.pyplot(fig)

    csv = results.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download CSV",
        csv,
        "ranking_results.csv",
        "text/csv"
    )