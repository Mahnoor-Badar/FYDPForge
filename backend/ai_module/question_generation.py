
import json
import secrets
from ai_module.gemini_service import client


def generate_questions(project_data, total_questions=10):

    variation_code = secrets.token_hex(4)

    prompt = f"""
You are an experienced university FYP defence examiner.

Generate a realistic mock viva examination for this project.

PROJECT INFORMATION:
{json.dumps(project_data, indent=2)}

EXAMINATION SETTINGS:
Total questions: {total_questions}
Variation code: {variation_code}

DIFFICULTY DISTRIBUTION:

- Basic: approximately 30 percent
- Intermediate: approximately 40 percent
- Advanced: approximately 30 percent

QUESTION REQUIREMENTS:

1. Questions must be specific to the actual project.
2. Test the student's real technical understanding.
3. Cover project objectives, problem, solution,
   technologies, architecture, database and implementation.
4. Include technical decisions and their justification.
5. Include limitations, testing and possible improvements.
6. Ask questions like a real university examiner.
7. Avoid generic questions whenever project details
   allow a more specific question.
8. Do not invent project features.
9. Do not repeat questions.
10. Use clear and professional English.
11. Generate a varied question set for each new examination.
12. Keep the examiner strict but fair.

Return exactly {total_questions} questions.

Return valid JSON only in this format:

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
