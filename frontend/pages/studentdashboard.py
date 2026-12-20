
import streamlit as st
import requests
from common import apply_theme, page_header

st.set_page_config(page_title="Student Dashboard", layout="wide")
apply_theme()

API_URL = "http://127.0.0.1:8000"
PROJECT_ID = 1

page_header("Student Dashboard", "Welcome to your FYDPForge workspace.")

st.subheader("Your Project Progress")

try:
    dashboard_response = requests.get(
        f"{API_URL}/projects/{PROJECT_ID}/dashboard",
        timeout=10
    )
    dashboard_response.raise_for_status()
    dashboard = dashboard_response.json()

    sessions_response = requests.get(
        f"{API_URL}/projects/{PROJECT_ID}/sessions",
        timeout=10
    )
    sessions_response.raise_for_status()
    sessions_data = sessions_response.json()

    documents = 1 if dashboard.get("document_uploaded") else 0

    questions = sum(
        session.get("total_answers", 0)
        for session in sessions_data.get("sessions", [])
    )

    readiness = dashboard.get("readiness", "Not Assessed")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Documents Uploaded", documents)

    with col2:
        st.metric("Questions Practiced", questions)

    with col3:
        st.metric("Viva Readiness", readiness)

    st.divider()

    st.subheader("Project Information")
    st.write("**Project:**", dashboard.get("project_title", "N/A"))
    st.write("**Degree:**", dashboard.get("degree", "N/A"))
    st.write("**Domain:**", dashboard.get("domain", "N/A"))

    evaluation = dashboard.get("latest_evaluation", {})

    if evaluation:
        st.subheader("Latest Evaluation")
        st.metric(
            "Overall Score",
            f"{evaluation.get('overall_score', 0)}/100"
        )

        st.write("**Strengths**")
        for item in evaluation.get("strengths", []):
            st.write(f"- {item}")

        st.write("**Weaknesses**")
        for item in evaluation.get("weaknesses", []):
            st.write(f"- {item}")

        st.write("**Suggestions**")
        for item in evaluation.get("suggestions", []):
            st.write(f"- {item}")

except requests.exceptions.RequestException as e:
    st.error(f"Unable to connect to backend: {e}")

st.divider()

st.subheader("Quick Actions")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📄 Upload Documentation")
    st.write("Upload your final year project PDF.")
    if st.button("Upload Document"):
        st.switch_page("pages/documentupload.py")

with col2:
    st.markdown("### 🎤 Mock Viva")
    st.write("Practice answering viva questions.")
    if st.button("Start Mock Viva"):
        st.switch_page("pages/mockviva.py")

st.divider()

st.subheader("Your Preparation Modules")

st.write("1. Document Upload")
st.write("2. Project Analysis")
st.write("3. Viva Preparation")
st.write("4. Mock Viva")
st.write("5. Performance Report")

if st.button("Refresh Dashboard"):
    st.rerun()
