import streamlit as st
from common import apply_theme, page_header

st.set_page_config(page_title="Student Dashboard", layout="wide")
apply_theme()

page_header("Student Dashboard", "Welcome to your FYDPForge workspace.")

st.subheader("Your Project Progress")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Documents Uploaded", "0")

with col2:
    st.metric("Questions Practiced", "0")

with col3:
    st.metric("Viva Readiness", "Not Assessed")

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