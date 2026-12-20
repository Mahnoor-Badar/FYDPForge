import streamlit as st
from common import apply_theme, page_header

st.set_page_config(page_title="Project Analysis", layout="wide")
apply_theme()

page_header("Project Analysis", "Review and verify your project understanding.")

if "project_text" not in st.session_state:
    st.warning("Please upload your project documentation first.")
else:
    st.success("Project documentation is available.")

project_title = st.text_input("Project Title")

abstract = st.text_area("Project Abstract", height=120)

objectives = st.text_area("Project Objectives", height=120)

problem = st.text_area("Problem Statement", height=120)

solution = st.text_area("Proposed Solution", height=120)

technology = st.text_input("Technologies and Tools")

domains = st.multiselect(
    "Technical Domains",
    [
        "Artificial Intelligence",
        "Machine Learning",
        "Web Development",
        "Mobile Development",
        "Database Systems",
        "Cybersecurity",
        "Cloud Computing",
        "Internet of Things"
    ]
)

methodology = st.text_area("Project Methodology")

limitations = st.text_area("Scope and Limitations")

if st.button("Save Project Analysis"):
    st.session_state["project_profile"] = {
        "title": project_title,
        "abstract": abstract,
        "objectives": objectives,
        "problem": problem,
        "solution": solution,
        "technology": technology,
        "domains": domains,
        "methodology": methodology,
        "limitations": limitations
    }

    st.success("Project information saved successfully!")

if st.button("Continue to Viva Preparation"):
    st.switch_page("pages/vivapreparation.py")