import json
from ai_module.gemini_service import client


def analyze_project(project_data):

    prompt = f"""
    You are an expert Final Year Project analyst.

    Analyze the following student project information.

    Project Information:
    {json.dumps(project_data, indent=2)}

    Extract and organize the following information:

    1. Project title
    2. Project domain
    3. Project summary
    4. Technologies
    5. Main objectives
    6. Main modules
    7. Technical concepts
    8. Important technical decisions

    Important instructions:
    - Use only the information provided.
    - Do not invent missing project details.
    - Return valid JSON only.
    - Use simple and clear English.

    Return this JSON structure:

    {{
        "project_title": "",
        "project_domain": "",
        "project_summary": "",
        "technologies": [],
        "main_objectives": [],
        "main_modules": [],
        "technical_concepts": [],
        "important_decisions": []
    }}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)