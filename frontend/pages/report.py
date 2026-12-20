import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO
from common import apply_theme, page_header

st.set_page_config(page_title="Performance Report", layout="wide")
apply_theme()

page_header("Performance Report", "Review your viva preparation performance.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Overall Score", "Not Evaluated")

with col2:
    st.metric("Questions Attempted", len(
        st.session_state.get("mock_answers", [])
    ))

with col3:
    st.metric("Readiness Level", "Pending")

st.divider()

st.subheader("Performance by Category")

data = pd.DataFrame({
    "Category": [
        "Technical",
        "Methodology",
        "Architecture",
        "Implementation",
        "Testing"
    ],
    "Score": [0, 0, 0, 0, 0]
})

st.bar_chart(data.set_index("Category"))

st.subheader("Strengths")
st.info("Your strengths will appear here after AI evaluation is integrated.")

st.subheader("Areas for Improvement")
st.warning("Your weak areas will appear here after AI evaluation is integrated.")

st.subheader("Revision Recommendations")

st.write("""
- Review your project objectives.
- Understand your technical architecture.
- Revise the technologies used.
- Practice explaining your methodology.
- Prepare to justify your design decisions.
""")

def generate_report():
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, 800, "FYDPForge Performance Report")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 760, "Viva Preparation Report")

    answers = st.session_state.get("mock_answers", [])

    pdf.drawString(50, 720, f"Questions Attempted: {len(answers)}")

    pdf.drawString(50, 680, "Revision Recommendations:")
    pdf.drawString(60, 655, "Review project objectives and technical concepts.")

    pdf.save()
    buffer.seek(0)

    return buffer

st.download_button(
    "Download Performance Report",
    data=generate_report(),
    file_name="FYDPForge_Report.pdf",
    mime="application/pdf"
)