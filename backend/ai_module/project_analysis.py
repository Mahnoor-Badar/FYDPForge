
import json
from ai_module.gemini_service import client


def analyze_project(project_data):

    prompt = f"""
You are a strict and professional university FYP examiner.

Your task is to critically evaluate the student's project.
Do not simply repeat the submitted project information.

STUDENT PROJECT:
{json.dumps(project_data, indent=2, ensure_ascii=False)}

EVALUATION RULES:

1. Evaluate the actual quality and technical value of the project.
2. Identify genuine strengths and weaknesses.
3. Do not invent features or achievements.
4. Give honest marks out of 100.
5. Explain your evaluation clearly.
6. Give practical improvement recommendations.
7. Evaluate innovation, feasibility, security and performance.
8. Use professional, simple English.
9. Do not return the student's information as your analysis.
10. Return valid JSON only.

SCORING CRITERIA:

- Problem Definition: 15 marks
- Objectives and Scope: 15 marks
- Technical Complexity: 20 marks
- Innovation and Uniqueness: 15 marks
- Feasibility: 15 marks
- Completeness: 10 marks
- Security and Reliability: 10 marks

Return EXACTLY this JSON structure:

{{
    "overall_project_evaluation": "",
    "overall_score": {{
        "marks_obtained": 0,
        "maximum_marks": 100,
        "evaluation": ""
    }},
    "project_strengths": [],
    "project_weaknesses": [],
    "technical_gaps": [],
    "innovation_and_uniqueness": "",
    "technical_feasibility": "",
    "security_and_performance_issues": [],
    "improvement_recommendations": [],
    "final_verdict_and_defence_readiness": {{
        "readiness": "Ready",
        "verdict": ""
    }}
}}

IMPORTANT:

- Overall score must be between 0 and 100.
- Award marks based on actual project evidence.
- Do not automatically give high marks.
- Strengths must explain genuine advantages.
- Weaknesses must explain actual shortcomings.
- Technical gaps must identify missing technical details.
- Recommendations must be specific and actionable.
- Readiness must be one of:
  Ready, Needs Improvement, Not Ready.
- Final verdict must explain whether the project is ready
  for a university FYP defence.
- Do not add any other JSON keys.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)
