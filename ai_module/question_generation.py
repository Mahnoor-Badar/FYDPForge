import json
from ai_module.gemini_service import client


def generate_questions(project_data, total_questions=12):

    prompt = f"""
    You are an experienced university FYP examiner.

    Generate viva defence questions based on the
    following student project information.

    PROJECT INFORMATION:

    {json.dumps(project_data, indent=2)}

    REQUIREMENTS:

    Generate exactly {total_questions} questions.

    Divide the questions into three difficulty levels:

    1. Basic
       Questions about project introduction,
       objectives, features and basic concepts.

    2. Intermediate
       Questions about technologies, architecture,
       database, algorithms and implementation.

    3. Advanced
       Questions about technical decisions,
       limitations, alternatives and problem-solving.

    IMPORTANT INSTRUCTIONS:

    - Questions must be specific to the given project.
    - Avoid repeating questions.
    - Use simple and clear English.
    - Do not invent project features.
    - Test actual technical understanding.
    - Return valid JSON only.

    OUTPUT FORMAT:

    {{
        "project_title": "",
        "total_questions": {total_questions},
        "questions": [
            {{
                "question_id": 1,
                "difficulty": "Basic",
                "question": ""
            }}
        ]
    }}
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