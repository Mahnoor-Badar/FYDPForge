
import streamlit as st
import requests
import json
from common import apply_theme, page_header

st.set_page_config(page_title="Project Analysis", layout="wide")
apply_theme()

API_URL = "http://127.0.0.1:8000"

page_header(
    "Project Analysis",
    "Enter your FYP details to prepare for your project defence."
)

# SESSION STATE

defaults = {
    "saved_project_id": None,
    "rb_ai_result": None,
    "rb_title": "",
    "rb_degree": None,
    "rb_abstract": "",
    "rb_objectives": "",
    "rb_problem": "",
    "rb_solution": "",
    "rb_technology": "",
    "rb_domain": [],
    "rb_methodology": "",
    "rb_limitations": "",
    "rb_modules": "",
    "rb_form_data": {}
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# RESTORE DETAILS AFTER PAGE NAVIGATION
# Restore BEFORE creating the widgets.

if st.session_state["rb_form_data"]:
    for key, value in st.session_state["rb_form_data"].items():
        st.session_state[key] = value


# BUTTON STYLING

st.markdown("""
<style>
div[data-testid="stFormSubmitButton"] > button {
    width: 203px !important;
    min-width: 203px !important;
    height: 44px !important;
    min-height: 44px !important;
    background: linear-gradient(100deg, #8B5CF6 0%, #06C6DF 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    padding: 0 15px !important;
}

div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(100deg, #7C3AED 0%, #0891B2 100%) !important;
    color: white !important;
}

div.stButton > button {
    background: linear-gradient(100deg, #8B5CF6 0%, #06C6DF 100%);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)


# OPTIONS

degree_options = [
    "BS Artificial Intelligence",
    "BS Computer Science",
    "BS Information Technology",
    "BS Software Engineering",
    "BS Computer Engineering",
    "BS Data Science",
    "BS Cyber Security",
    "BS Information Systems",
    "BS Bioinformatics",
    "BS Robotics",
    "BS Computer Games Development",
    "BS Multimedia",
    "BS Mathematics and Computing",
    "Other"
]

domain_options = [
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "Computer Vision",
    "Web Development",
    "Mobile Application Development",
    "Desktop Application Development",
    "Database Systems",
    "Cybersecurity",
    "Cloud Computing",
    "Internet of Things",
    "Data Science",
    "Data Analytics",
    "Software Engineering",
    "Computer Networks",
    "Blockchain",
    "Robotics",
    "Game Development",
    "Human Computer Interaction",
    "Computer Graphics"
]


# PROJECT FORM

st.subheader("Enter Your Project Information")

with st.form("project_form"):

    title = st.text_input(
        "Project Title",
        key="rb_title"
    )

    degree = st.selectbox(
        "Degree Program",
        degree_options,
        index=None,
        placeholder="Choose an option",
        key="rb_degree"
    )

    abstract = st.text_area(
        "Project Abstract",
        height=120,
        key="rb_abstract"
    )

    objectives = st.text_area(
        "Project Objectives",
        key="rb_objectives"
    )

    problem = st.text_area(
        "Problem Statement",
        height=100,
        key="rb_problem"
    )

    solution = st.text_area(
        "Proposed Solution",
        height=100,
        key="rb_solution"
    )

    technologies = st.text_input(
        "Technologies and Tools",
        key="rb_technology"
    )

    domains = st.multiselect(
        "Technical Domains",
        domain_options,
        placeholder="Choose an option",
        key="rb_domain"
    )

    methodology = st.text_area(
        "Project Methodology",
        height=100,
        key="rb_methodology"
    )

    limitations = st.text_area(
        "Scope and Limitations",
        height=100,
        key="rb_limitations"
    )

    modules = st.text_area(
        "Project Modules",
        key="rb_modules"
    )

    submitted = st.form_submit_button(
        "Save Project",
        type="primary",
        disabled=bool(st.session_state["saved_project_id"])
    )


# SAVE PROJECT

if submitted:

    if not title.strip():
        st.error("Please enter your Project Title.")

    elif not degree:
        st.error("Please select your Degree Program.")

    elif not domains:
        st.error("Please select at least one Technical Domain.")

    elif len(abstract.strip()) < 20:
        st.error("Please enter a detailed Project Abstract.")

    else:

        description = f"""
Project Abstract:
{abstract}

Problem Statement:
{problem}

Proposed Solution:
{solution}

Project Methodology:
{methodology}

Scope and Limitations:
{limitations}
"""

        project_data = {
            "title": title.strip(),
            "degree": degree,
            "domain": ", ".join(domains),
            "description": description.strip(),
            "technologies": [
                x.strip() for x in technologies.split(",") if x.strip()
            ] or ["Not specified"],
            "objectives": [
                x.strip() for x in objectives.splitlines() if x.strip()
            ] or ["Not specified"],
            "modules": [
                x.strip() for x in modules.splitlines() if x.strip()
            ] or ["Not specified"]
        }

        try:
            with st.spinner("Saving your project..."):

                response = requests.post(
                    f"{API_URL}/projects",
                    json=project_data,
                    timeout=30
                )

            if response.status_code == 200:

                project_id = response.json()["project_id"]

                st.session_state["saved_project_id"] = project_id
                st.session_state["project_id"] = project_id

                # SAVE ALL FORM DETAILS SEPARATELY
                st.session_state["rb_form_data"] = {
                    "rb_title": title,
                    "rb_degree": degree,
                    "rb_abstract": abstract,
                    "rb_objectives": objectives,
                    "rb_problem": problem,
                    "rb_solution": solution,
                    "rb_technology": technologies,
                    "rb_domain": domains,
                    "rb_methodology": methodology,
                    "rb_limitations": limitations,
                    "rb_modules": modules
                }

                st.success("Project saved successfully!")

            else:
                st.error(f"Project save failed: {response.text}")

        except requests.exceptions.RequestException as e:
            st.error(f"Backend connection error: {e}")


# SAVED PROJECT STATUS

project_id = st.session_state.get("saved_project_id")

if project_id:
    st.success(f"Project saved successfully! Project ID: {project_id}")


# AI ANALYSIS

st.divider()
st.subheader("AI Project Analysis")

if st.button(
    "Run AI Project Analysis",
    type="primary",
    disabled=not project_id
):

    try:
        with st.spinner("AI is analyzing your project..."):

            response = requests.post(
                f"{API_URL}/ai/analyze-project",
                json={"project_id": project_id},
                timeout=120
            )

        if response.status_code == 200:
            st.session_state["rb_ai_result"] = response.json()
            st.success("AI analysis completed!")

        else:
            st.error(f"AI analysis failed: {response.text}")

    except requests.exceptions.RequestException as e:
        st.error(f"Connection error: {e}")


# DISPLAY AI ANALYSIS

if st.session_state["rb_ai_result"]:

    st.divider()
    st.subheader("AI Analysis Results")

    result = st.session_state["rb_ai_result"]
    analysis = result.get("analysis", result)

    if isinstance(analysis, str):
        try:
            analysis = json.loads(analysis)
        except (ValueError, TypeError):
            analysis = None

    if isinstance(analysis, dict):

        # 1. OVERALL PROJECT EVALUATION
        st.markdown("#### 1. Overall Project Evaluation")
        st.write(
            analysis.get("overall_project_evaluation", "Not provided")
        )

        # 2. OVERALL SCORE
        st.markdown("#### 2. Overall Score")

        score = analysis.get("overall_score", {})

        if isinstance(score, dict):
            marks = score.get("marks_obtained", 0)
            maximum = score.get("maximum_marks", 100)

            st.markdown(f"**{marks} / {maximum}**")
            st.write(score.get("evaluation", "Not provided"))
        else:
            st.write(score if score else "Not provided")

        # 3. PROJECT STRENGTHS
        st.markdown("#### 3. Project Strengths")

        strengths = analysis.get("project_strengths", [])

        if strengths:
            for item in strengths:
                st.markdown(f"- {item}")
        else:
            st.write("Not provided")

        # 4. PROJECT WEAKNESSES
        st.markdown("#### 4. Project Weaknesses")

        weaknesses = analysis.get("project_weaknesses", [])

        if weaknesses:
            for item in weaknesses:
                st.markdown(f"- {item}")
        else:
            st.write("Not provided")

        # 5. TECHNICAL GAPS
        st.markdown("#### 5. Technical Gaps")

        gaps = analysis.get("technical_gaps", [])

        if gaps:
            for item in gaps:
                st.markdown(f"- {item}")
        else:
            st.write("Not provided")

        # 6. INNOVATION AND UNIQUENESS
        st.markdown("#### 6. Innovation and Uniqueness")
        st.write(
            analysis.get("innovation_and_uniqueness", "Not provided")
        )

        # 7. TECHNICAL FEASIBILITY
        st.markdown("#### 7. Technical Feasibility")
        st.write(
            analysis.get("technical_feasibility", "Not provided")
        )

        # 8. SECURITY AND PERFORMANCE ISSUES
        st.markdown("#### 8. Security and Performance Issues")

        issues = analysis.get("security_and_performance_issues", [])

        if issues:
            for item in issues:
                st.markdown(f"- {item}")
        else:
            st.write("Not provided")

        # 9. IMPROVEMENT RECOMMENDATIONS
        st.markdown("#### 9. Improvement Recommendations")

        recommendations = analysis.get(
            "improvement_recommendations", []
        )

        if recommendations:
            for item in recommendations:
                st.markdown(f"- {item}")
        else:
            st.write("Not provided")

        # 10. FINAL VERDICT AND DEFENCE READINESS
        st.markdown("#### 10. Final Verdict and Defence Readiness")

        verdict = analysis.get(
            "final_verdict_and_defence_readiness", {}
        )

        if isinstance(verdict, dict):
            readiness = verdict.get("readiness", "Not provided")
            verdict_text = verdict.get("verdict", "Not provided")

            st.markdown(f"**Defence Readiness: {readiness}**")
            st.write(verdict_text)
        else:
            st.write(verdict if verdict else "Not provided")

    else:
        st.error("AI returned an invalid analysis format. Please try again.")

    st.divider()

    if st.button(
        "Continue to Viva Preparation",
        type="primary"
    ):
        st.switch_page("pages/vivapreparation.py")
