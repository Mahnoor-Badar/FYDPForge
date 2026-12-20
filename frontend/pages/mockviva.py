
import streamlit as st
from common import apply_theme, page_header

st.set_page_config(
    page_title="Mock Viva",
    layout="wide"
)

apply_theme()

page_header(
    "Mock Viva Examination",
    "Test your knowledge through a practice examination."
)

# =====================================
# INITIALIZE SESSION STATE
# =====================================

if "mock_question" not in st.session_state:
    st.session_state["mock_question"] = 0

if "mock_answers" not in st.session_state:
    st.session_state["mock_answers"] = {}

if "mock_status" not in st.session_state:
    st.session_state["mock_status"] = "in_progress"


# =====================================
# MOCK VIVA QUESTIONS
# =====================================

mock_questions = [
    "Introduce your final year project.",
    "What problem does your project solve?",
    "Explain the technologies used in your project.",
    "Describe your project architecture.",
    "What are the limitations of your project?"
]

total_questions = len(mock_questions)


# =====================================
# RESTART EXAMINATION FUNCTION
# =====================================

def restart_examination():

    for i in range(total_questions):
        key = f"answer_{i}"

        if key in st.session_state:
            del st.session_state[key]

    st.session_state["mock_question"] = 0
    st.session_state["mock_answers"] = {}
    st.session_state["mock_status"] = "in_progress"


# =====================================
# EXAMINATION IN PROGRESS
# =====================================

if st.session_state["mock_status"] == "in_progress":

    current_question = st.session_state["mock_question"]

    st.subheader("Your Examination Progress")

    st.progress(
        current_question / total_questions
    )

    st.write(
        f"Question {current_question + 1} of {total_questions}"
    )

    st.divider()

    # Display current question
    if current_question < total_questions:

        st.subheader(mock_questions[current_question])

        answer = st.text_area(
            "Your Answer",
            key=f"answer_{current_question}",
            height=180,
            placeholder="Write your answer here..."
        )

        # Submit answer button
        if st.button(
            "Submit Answer",
            use_container_width=True
        ):

            if answer.strip():

                st.session_state["mock_answers"][
                    current_question
                ] = answer.strip()

                st.session_state["mock_question"] += 1

                if st.session_state["mock_question"] >= total_questions:
                    st.session_state["mock_status"] = "completed"

                st.rerun()

            else:
                st.warning("Please enter your answer first.")

    # End evaluation button
    st.divider()

    if st.button(
        "End Evaluation",
        type="secondary",
        use_container_width=True,
        key="end_evaluation_button"
    ):

        # Save the currently typed answer if available
        current_key = f"answer_{current_question}"

        current_answer = st.session_state.get(
            current_key, ""
        )

        if current_question < total_questions and current_answer.strip():
            st.session_state["mock_answers"][
                current_question
            ] = current_answer.strip()

        st.session_state["mock_status"] = "completed"

        st.rerun()


# =====================================
# EXAMINATION COMPLETED
# =====================================

if st.session_state["mock_status"] == "completed":

    st.success("Mock Viva Evaluation Completed!")

    answered_count = len(st.session_state["mock_answers"])

    st.subheader("Evaluation Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Questions",
            total_questions
        )

    with col2:
        st.metric(
            "Questions Answered",
            answered_count
        )

    st.progress(
        answered_count / total_questions
    )

    st.divider()

    st.subheader("Your Submitted Answers")

    for index, question in enumerate(mock_questions):

        st.markdown(f"### Question {index + 1}")

        st.write(question)

        submitted_answer = st.session_state[
            "mock_answers"
        ].get(index)

        if submitted_answer:
            st.success("Answer submitted")
            st.write(submitted_answer)
        else:
            st.warning("This question was not answered.")

        st.divider()

    st.success(
    "Your Mock Viva has been successfully completed! "
    "Your responses have been recorded."
     )

    st.write(
    "Review your submitted answers below and use this session "
    "to identify areas where you can improve your viva preparation."
    )
    if st.button(
        "Restart Examination",
        use_container_width=True
    ):

        restart_examination()
        st.rerun()
