import json

from ai_module.gemini_service import client


def evaluate_answer(
    project_data,
    question,
    student_answer,
    total_marks=10
):

    prompt = f"""
    You are an experienced university FYP examiner.

    Evaluate the student's answer based on the
    provided project details and examination question.

    PROJECT DETAILS:
    {json.dumps(project_data, indent=2)}

    EXAMINATION QUESTION:
    {question}

    STUDENT ANSWER:
    {student_answer}

    TOTAL MARKS:
    {total_marks}

    Evaluate the answer fairly.

    Consider the following criteria:

    1. Technical correctness
    2. Conceptual understanding
    3. Explanation quality
    4. Relevance to the question
    5. Important missing points

    Do not give marks simply because the answer is long.

    Do not invent project features or technical details.

    Return the result in the following JSON format:

    {{
        "question": "The examination question",
        "student_answer": "The student's answer",
        "total_marks": {total_marks},
        "obtained_marks": 0,
        "technical_correctness": "Poor/Fair/Good/Excellent",
        "conceptual_understanding": "Poor/Fair/Good/Excellent",
        "explanation_quality": "Poor/Fair/Good/Excellent",
        "missing_points": [],
        "feedback": "Detailed feedback",
        "improvement_suggestions": []
    }}

    Return valid JSON only.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    return result