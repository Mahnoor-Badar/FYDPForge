
import streamlit as st
import requests
from common import apply_theme, page_header

st.set_page_config(page_title="Viva Preparation", layout="wide")
apply_theme()

API_URL = "http://127.0.0.1:8000"

page_header(
    "Viva Preparation",
    "Generate AI-powered viva questions based on your project."
)

# Use the correct RateBridge project
PROJECT_ID = 4
st.session_state["project_id"] = PROJECT_ID

st.success("Project: RateBridge")
st.caption(f"Project ID: {PROJECT_ID}")

difficulty = st.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced", "Examiner-Level"]
)

total_questions = st.number_input(
    "Number of Questions",
    min_value=1,
    max_value=30,
    value=12,
    step=1
)

if st.button("Generate AI Questions"):

    request_data = {
        "project_id": PROJECT_ID,
        "total_questions": int(total_questions)
    }

    try:
        with st.spinner("AI is generating your viva questions..."):

            response = requests.post(
                f"{API_URL}/ai/generate-questions",
                json=request_data,
                timeout=120
            )

        if response.status_code == 200:

            result = response.json()

            st.session_state["practice_questions"] = result

            st.success("AI questions generated successfully!")

            st.subheader("Generated Viva Questions")

            # Extract nested questions from API response
            questions = (
                result.get("result", {}).get("questions", [])
                if isinstance(result, dict)
                else []
            )

            if questions:

                for index, item in enumerate(questions, 1):

                    with st.expander(
                        f"Question {index} - {item.get('difficulty', 'General')}",
                        expanded=True
                    ):

                        st.write(f"**{item.get('question', 'Question unavailable')}**")

                        if item.get("answer"):
                            st.write("**Suggested Answer:**")
                            st.info(item["answer"])

            else:
                st.warning("No questions were found in the AI response.")
                st.json(result)

        else:
            st.error(f"Question generation failed: {response.status_code}")
            st.json(response.json())

    except requests.exceptions.RequestException as e:
        st.error(f"Backend connection error: {e}")

st.divider()

st.caption(f"Selected difficulty: {difficulty}")

if st.button("Start Mock Viva"):
    st.switch_page("pages/mockviva.py")