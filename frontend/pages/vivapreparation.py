import streamlit as st
from common import apply_theme, page_header

st.set_page_config(page_title="Viva Preparation", layout="wide")
apply_theme()

page_header("Viva Preparation", "Practice questions related to your project.")

category = st.selectbox(
    "Select Question Category",
    [
        "General Project Questions",
        "Technical Questions",
        "Methodology",
        "Database",
        "Architecture",
        "Implementation",
        "Testing and Evaluation"
    ]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced", "Examiner-Level"]
)

questions = {
    "General Project Questions": [
        "What is the main purpose of your project?",
        "What problem does your project solve?"
    ],
    "Technical Questions": [
        "Which technologies did you use and why?",
        "What are the main technical challenges?"
    ],
    "Methodology": [
        "Which development methodology did you follow?",
        "Why did you select this methodology?"
    ],
    "Database": [
        "Explain your database design.",
        "What relationships exist between your tables?"
    ],
    "Architecture": [
        "Explain your system architecture.",
        "How do the different system components communicate?"
    ],
    "Implementation": [
        "Explain the most important feature you implemented.",
        "What challenges did you face during implementation?"
    ],
    "Testing and Evaluation": [
        "How did you test your system?",
        "How did you evaluate your project?"
    ]
}

if st.button("Generate Questions"):
    selected_questions = questions[category]

    st.session_state["practice_questions"] = selected_questions

    st.subheader("Generated Questions")

    for index, question in enumerate(selected_questions, 1):
        with st.expander(f"Question {index}"):
            st.write(question)

            st.write("**Suggested Answer:**")
            st.info(
                "Write an answer based on your actual project documentation "
                "and implementation."
            )

            st.write("**Important Concepts:**")
            st.write("Understand the terminology and technical reasoning behind your answer.")

st.caption(f"Selected difficulty: {difficulty}")

if st.button("Start Mock Viva"):
    st.switch_page("pages/mockviva.py")