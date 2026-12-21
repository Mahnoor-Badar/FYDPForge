
import streamlit as st
import requests
from common import apply_theme, page_header

st.set_page_config(page_title="Mock Viva", layout="wide")
apply_theme()

# SAME PURPLE-TO-CYAN GRADIENT FOR ALL BUTTONS
st.markdown("""
<style>
/* Apply gradient to every Mock Viva button */
div[data-testid="stButton"] button,
div[data-testid="stFormSubmitButton"] button,
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(110deg, #8B5CF6 0%, #06C6D9 100%) !important;
    background-image: linear-gradient(110deg, #8B5CF6 0%, #06C6D9 100%) !important;
    background-color: #8B5CF6 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}

/* Keep the same gradient on hover */
div[data-testid="stButton"] button:hover,
div[data-testid="stFormSubmitButton"] button:hover,
.stButton button:hover,
.stFormSubmitButton button:hover {
    background: linear-gradient(110deg, #8B5CF6 0%, #06C6D9 100%) !important;
    background-image: linear-gradient(110deg, #8B5CF6 0%, #06C6D9 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* Keep button text white */
div[data-testid="stButton"] button *,
div[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

API_URL = "http://127.0.0.1:8000"
TOTAL_QUESTIONS = 10

page_header(
    "AI Mock Viva",
    "Practice your project defence with an AI examiner and improve your confidence."
)


def get_projects():
    response = requests.get(f"{API_URL}/projects", timeout=30)
    response.raise_for_status()
    data = response.json()

    raw_projects = data.get("projects", {})
    project_list = []

    if isinstance(raw_projects, dict):
        for key, value in raw_projects.items():
            project = value.copy()
            project["project_id"] = int(
                project.get("project_id", key)
            )
            project_list.append(project)

    elif isinstance(raw_projects, list):
        project_list = raw_projects

    return project_list


def start_viva(project_id, difficulty):
    session_response = requests.post(
        f"{API_URL}/sessions",
        json={
            "project_id": project_id,
            "difficulty": difficulty
        },
        timeout=60
    )
    session_response.raise_for_status()

    session_data = session_response.json()
    session_id = session_data["session"]["session_id"]

    question_response = requests.post(
        f"{API_URL}/ai/generate-questions",
        json={
            "project_id": project_id,
            "total_questions": TOTAL_QUESTIONS
        },
        timeout=180
    )
    question_response.raise_for_status()

    result = question_response.json().get("result", {})
    raw_questions = result.get("questions", [])

    questions = []

    for item in raw_questions:
        if isinstance(item, str):
            question_text = item
        else:
            question_text = (
                item.get("question")
                or item.get("text")
                or item.get("question_text")
            )

        if question_text:
            questions.append(question_text)

    if len(questions) < TOTAL_QUESTIONS:
        raise ValueError(
            f"AI generated only {len(questions)} questions. "
            "Please start a new session."
        )

    questions = questions[:TOTAL_QUESTIONS]

    st.session_state.mv_session_id = session_id
    st.session_state.mv_project_id = project_id
    st.session_state.mv_questions = questions
    st.session_state.mv_index = 0
    st.session_state.mv_evaluation = None
    st.session_state.mv_finished = False
    st.session_state.mv_started = True


def finish_viva():
    session_id = st.session_state.mv_session_id

    end_response = requests.patch(
        f"{API_URL}/sessions/{session_id}/end",
        timeout=30
    )
    end_response.raise_for_status()

    report_response = requests.get(
        f"{API_URL}/sessions/{session_id}/ai-readiness-report",
        timeout=60
    )
    report_response.raise_for_status()

    st.session_state.mv_report = report_response.json()
    st.session_state.mv_finished = True


# Initialize state
if "mv_started" not in st.session_state:
    st.session_state.mv_started = False

if "mv_finished" not in st.session_state:
    st.session_state.mv_finished = False


# Load saved projects
try:
    projects = get_projects()
except Exception as e:
    st.error(f"Could not load projects: {e}")
    st.stop()

if not projects:
    st.warning(
        "No saved projects found. Please create and save a project "
        "first in the Project Analysis page."
    )
    st.stop()


# START SCREEN
if not st.session_state.mv_started:

    st.subheader("Start Your Mock Viva")

    project_options = {
        f'{p.get("title", "Untitled Project")} (ID: {p["project_id"]})':
        p["project_id"]
        for p in projects
    }

    selected_project = st.selectbox(
        "Select your project",
        list(project_options.keys())
    )

    difficulty = st.selectbox(
        "Select difficulty",
        ["basic", "intermediate", "advanced"],
        index=1
    )

    st.info(
        "Your AI examiner will ask exactly 10 "
        "project-specific questions. Each answer will be evaluated."
    )

    if st.button("Start Mock Viva", type="primary"):
        try:
            with st.spinner(
                "Starting your viva and generating 10 questions..."
            ):
                start_viva(
                    project_options[selected_project],
                    difficulty
                )
            st.rerun()

        except Exception as e:
            st.error(f"Could not start Mock Viva: {e}")


# ACTIVE VIVA
elif st.session_state.mv_started and not st.session_state.mv_finished:

    questions = st.session_state.mv_questions
    index = st.session_state.mv_index

    if index >= TOTAL_QUESTIONS:
        try:
            with st.spinner("Preparing your final readiness report..."):
                finish_viva()
            st.rerun()

        except Exception as e:
            st.error(f"Could not generate final report: {e}")
            st.stop()

    question_text = questions[index]

    st.progress((index + 1) / TOTAL_QUESTIONS)

    st.subheader(
        f"Question: {index + 1} of {TOTAL_QUESTIONS}"
    )

    st.markdown(f"### {question_text}")

    # Answer submission
    if st.session_state.mv_evaluation is None:

        with st.form("mock_viva_answer_form"):
            student_answer = st.text_area(
                "Your Answer",
                placeholder="Write your answer here...",
                height=180
            )

            submitted = st.form_submit_button(
                "Submit Answer for Evaluation",
                type="primary"
            )

        if submitted:
            if not student_answer.strip():
                st.warning("Please write your answer first.")

            else:
                try:
                    with st.spinner(
                        "The AI examiner is evaluating your answer..."
                    ):
                        session_id = st.session_state.mv_session_id

                        save_response = requests.post(
                            f"{API_URL}/sessions/{session_id}/answers",
                            json={
                                "question": question_text,
                                "answer": student_answer.strip()
                            },
                            timeout=60
                        )
                        save_response.raise_for_status()

                        answer_data = save_response.json()["answer"]
                        answer_id = answer_data["answer_id"]

                        evaluation_response = requests.post(
                            f"{API_URL}/sessions/{session_id}/answers/"
                            f"{answer_id}/ai-evaluate",
                            json={"total_marks": 10},
                            timeout=180
                        )
                        evaluation_response.raise_for_status()

                        evaluation = evaluation_response.json()["evaluation"]

                        st.session_state.mv_evaluation = evaluation

                    st.rerun()

                except Exception as e:
                    st.error(f"Answer evaluation failed: {e}")

    # DISPLAY AI FEEDBACK
    else:
        evaluation = st.session_state.mv_evaluation

        obtained = evaluation.get("obtained_marks", 0)
        total = evaluation.get("total_marks", 10)

        st.divider()
        st.subheader("Examiner's Evaluation")

        st.metric(
            "Your Marks",
            f"{obtained} / {total}"
        )

        st.write("**Correctness**")
        st.write(
            evaluation.get(
                "correctness",
                evaluation.get(
                    "technical_correctness",
                    evaluation.get("is_correct", "Evaluation completed")
                )
            )
        )

        st.write("**Feedback**")
        st.write(
            evaluation.get(
                "feedback",
                evaluation.get("overall_feedback", "No feedback returned.")
            )
        )

        missing = evaluation.get("missing_points", [])

        st.write("**Concepts / Points You Missed**")
        if missing:
            for point in missing:
                st.write(f"- {point}")
        else:
            st.write("No major missing points identified.")

        suggestions = evaluation.get("improvement_suggestions", [])

        st.write("**How to Improve**")
        if suggestions:
            for suggestion in suggestions:
                st.write(f"- {suggestion}")

        improved = evaluation.get("improved_answer")

        if improved:
            with st.expander("See an Improved Sample Answer"):
                st.write(improved)

        st.divider()

        if index < TOTAL_QUESTIONS - 1:
            button_label = "Continue to Next Question"
        else:
            button_label = "View Final Report"

        if st.button(button_label, type="primary"):
            st.session_state.mv_index += 1
            st.session_state.mv_evaluation = None
            st.rerun()


# FINAL REPORT
elif st.session_state.mv_finished:

    report = st.session_state.mv_report

    st.success("Your Mock Viva has been completed!")

    st.subheader("Final Viva Readiness Report")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Overall Score",
        f'{report.get("overall_percentage", 0)}%'
    )

    col2.metric(
        "Marks Obtained",
        f'{report.get("obtained_marks", 0)} / '
        f'{report.get("total_marks", 0)}'
    )

    col3.metric(
        "Evaluated Answers",
        report.get("total_evaluated_answers", 0)
    )

    readiness = report.get("readiness", "Not Available")

    if readiness == "Ready":
        st.success("Readiness Status: Ready")
    else:
        st.warning("Readiness Status: Needs Improvement")

    st.subheader("Your Weak Areas")

    weaknesses = report.get("weaknesses", [])

    if weaknesses:
        for item in weaknesses:
            st.write(f"- {item}")
    else:
        st.write("No major weaknesses identified.")

    st.subheader("Improvement Suggestions")

    suggestions = report.get("improvement_suggestions", [])

    if suggestions:
        for item in suggestions:
            st.write(f"- {item}")
    else:
        st.write("Keep practising to maintain your preparation.")

    st.divider()

    if st.button("Start a New Mock Viva", type="primary"):
        st.session_state.mv_started = False
        st.session_state.mv_finished = False
        st.session_state.mv_evaluation = None
        st.session_state.mv_report = None
        st.rerun()
