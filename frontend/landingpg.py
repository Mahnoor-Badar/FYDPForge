
import streamlit as st
from common import apply_theme

st.set_page_config(
    page_title="FYDPForge",
    page_icon="🎓",
    layout="wide"
)

apply_theme()

# Landing Page Header
st.markdown("<br><br>", unsafe_allow_html=True)

st.title("🎓 FYDPForge")
st.subheader("Your AI-Powered Final Year Project Viva Preparation Platform")

st.write("""
Prepare confidently for your final year project defense.

FYDPForge helps students understand their project documentation,
generate personalized viva questions, practice mock examinations,
and evaluate their preparation.
""")

st.markdown("### Why FYDPForge?")

# Feature Cards
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 📄")
        st.subheader("Document Analysis")
        st.write(
            "Upload your project documentation and understand its contents."
        )

with col2:
    with st.container(border=True):
        st.markdown("### 🤖")
        st.subheader("AI Viva Preparation")
        st.write(
            "Prepare with project-related viva questions and explanations."
        )

with col3:
    with st.container(border=True):
        st.markdown("### 📊")
        st.subheader("Performance Tracking")
        st.write(
            "Identify weaknesses and improve your viva performance."
        )

st.divider()

# How It Works
st.markdown("### How It Works")

with st.container(border=True):
    st.write("""
    1. Upload your final year project documentation.
    2. Review your project analysis.
    3. Generate personalized viva questions.
    4. Attempt a mock viva examination.
    5. Review your performance report.
    """)

st.divider()

# Navigation
if st.button("Explore FYDPForge", use_container_width=True):
    st.switch_page("pages/studentdashboard.py")
st.info(
    "Use the sidebar to navigate between the seven application screens."
)
