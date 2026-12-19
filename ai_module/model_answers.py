import json
from ai_module.gemini_service import client


def generate_model_answers(project_data, questions):

    prompt = f"""
    You are an experienced university FYP examiner
    and technical instructor.

    Your task is to generate model answers for the
    following Final Year Project viva questions.

    PROJECT INFORMATION:
    {json.dumps(project_data, indent=2)}

    VIVA QUESTIONS:
    {json.dumps(questions, indent=2)}

    INSTRUCTIONS:

    1. Generate a model answer for every question.
    2. Keep answers simple, clear, and technically correct.
    3. Answers should be suitable for BSCS and BSSE students.
    4. Provide enough explanation to help students understand.
    5. Answers must be relevant to the given project.
    6. Do not invent project features or technologies.
    7. If information is missing, clearly mention that.
    8. Keep answers appropriate to the question's difficulty.
    9. Preserve the original question IDs and difficulty levels.
    10. Return valid JSON only.

    OUTPUT FORMAT:

    {{
        "project_title": "",
        "model_answers": [
            {{
                "question_id": 1,
                "difficulty": "Basic",
                "question": "",
                "model_answer": ""
            }}
        ]
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )

    result = json.loads(response.text)

    return result