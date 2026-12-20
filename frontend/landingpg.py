
import streamlit as st
from common import apply_theme


st.set_page_config(
    page_title="FYDPForge",
    page_icon="🎓",
    layout="wide"
)

apply_theme()


# =====================================
# HOME PAGE
# =====================================

def home_page():

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.title("🎓 FYDPForge")

    st.subheader(
        "Your AI-Powered Final Year Project Viva Preparation Platform"
    )

    st.write("""
    Prepare confidently for your final year project defense.

    FYDPForge helps students understand their project documentation,
    generate personalized viva questions, practice mock examinations,
    and evaluate their preparation.
    """)

    st.markdown("### Why FYDPForge?")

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

    if st.button("Explore FYDPForge", use_container_width=True):
        st.switch_page("pages/studentdashboard.py")


# =====================================
# SIDEBAR NAVIGATION
# =====================================

pages = [
    st.Page(
        home_page,
        title="Home",
        icon="🏠",
        default=True
    ),

    st.Page(
        "pages/documentupload.py",
        title="Document Upload",
        icon="📄"
    ),

    st.Page(
        "pages/projectanalysis.py",
        title="Project Analysis",
        icon="🔍"
    ),

    st.Page(
        "pages/vivapreparation.py",
        title="Viva Preparation",
        icon="📚"
    ),

    st.Page(
        "pages/mockviva.py",
        title="AI Mock Viva",
        icon="🤖"
    ),

    st.Page(
        "pages/report.py",
        title="Final Report",
        icon="📊"
    ),

    st.Page(
        "pages/studentdashboard.py",
        title="Student Dashboard",
        icon="🎓"
    )
]

navigation = st.navigation(
    pages,
    position="sidebar"
)

navigation.run()
