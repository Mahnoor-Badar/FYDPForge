# from dotenv import load_dotenv
# import os

# load_dotenv("gapiKey.env")

# api_key = os.getenv("GEMINI_API_KEY")

# print("API key loaded successfully!" if api_key else "API key not found!")

#############################################################################

# from ai_module.gemini_service import generate_response

# prompt = """
# You are an AI-powered FYP defence assistant.

# Explain what a Final Year Project is
# in simple English for a BSCS student.
# """

# answer = generate_response(prompt)

# print("\nGemini AI Response:\n")
# print(answer)

###########################################################################

# from ai_module.project_analysis import analyze_project

# project_data = {
#     "project_title": "Online Food Ordering System",

#     "description": "A web application for ordering food online.",

#     "technology_stack": [
#         "Python",
#         "FastAPI",
#         "React",
#         "MySQL"
#     ],

#     "objectives": [
#         "Simplify online food ordering",
#         "Improve order management"
#     ],

#     "modules": [
#         "User Management",
#         "Restaurant Management",
#         "Order Management"
#     ]
# }

# result = analyze_project(project_data)

# print("\nPROJECT ANALYSIS RESULT:\n")

# import json

# print(json.dumps(result, indent=4))


##########################################################################

# import json

# from ai_module.question_generation import generate_questions


# project_data = {
#     "project_title": "Online Food Ordering System",

#     "project_domain": "Web Development",

#     "project_summary": "A web application for ordering food online.",

#     "technologies": [
#         "Python",
#         "FastAPI",
#         "React",
#         "MySQL"
#     ],

#     "main_objectives": [
#         "Simplify online food ordering",
#         "Improve order management"
#     ],

#     "main_modules": [
#         "User Management",
#         "Restaurant Management",
#         "Order Management"
#     ],

#     "technical_concepts": [
#         "REST API",
#         "Database Management",
#         "Client-Server Architecture"
#     ]
# }


# result = generate_questions(
#     project_data,
#     total_questions=12
# )


# print("\n===== GENERATED VIVA QUESTIONS =====\n")

# print(json.dumps(result, indent=4))

##############################################################################

# import json

# from ai_module.model_answers import generate_model_answers


# project_data = {
#     "project_title": "Online Food Ordering System",

#     "project_domain": "Web Development",

#     "project_summary": "A web application for ordering food online.",

#     "technologies": [
#         "Python",
#         "FastAPI",
#         "React",
#         "MySQL"
#     ],

#     "main_objectives": [
#         "Simplify online food ordering",
#         "Improve order management"
#     ],

#     "main_modules": [
#         "User Management",
#         "Restaurant Management",
#         "Order Management"
#     ],

#     "technical_concepts": [
#         "REST API",
#         "Database Management",
#         "Client-Server Architecture"
#     ]
# }


# questions = {
#     "project_title": "Online Food Ordering System",

#     "questions": [
#         {
#             "question_id": 1,
#             "difficulty": "Basic",
#             "question": "What is the main purpose of your project?"
#         },
#         {
#             "question_id": 2,
#             "difficulty": "Intermediate",
#             "question": "Why did you use FastAPI in your project?"
#         },
#         {
#             "question_id": 3,
#             "difficulty": "Advanced",
#             "question": "What are the limitations of your project?"
#         }
#     ]
# }


# result = generate_model_answers(project_data, questions)


# print("\n===== GENERATED MODEL ANSWERS =====\n")

# print(json.dumps(result, indent=4))


######################################################################

from ai_module.answer_evaluation import evaluate_answer


project_data = {
    "project_title": "Online Food Ordering System",
    "problem_statement": (
        "Customers face difficulties ordering food "
        "and tracking their orders."
    ),
    "objectives": [
        "Provide online food ordering",
        "Allow customers to track orders",
        "Manage restaurant orders"
    ],
    "technologies": [
        "Python",
        "FastAPI",
        "MySQL"
    ]
}


question = "Why did you use FastAPI in your project?"


student_answer = """
I used FastAPI because it is a Python framework
that helps developers create APIs.
It is fast and supports communication
between the frontend and backend.
"""


result = evaluate_answer(
    project_data,
    question,
    student_answer,
    total_marks=10
)


print("\n===== ANSWER EVALUATION =====\n")

print(result)