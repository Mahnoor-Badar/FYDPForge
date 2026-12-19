
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(
    title="FYDPForge API",
    description="AI-Powered FYP Defence Readiness Platform",
    version="1.0.0"
)

# Temporary storage for hackathon MVP
projects = {}
project_counter = 1

sessions = {}
session_counter = 1


# PROJECT MODELS

class ProjectCreate(BaseModel):
    title: str
    degree: str
    domain: str
    description: str
    technologies: list[str]
    objectives: list[str]
    modules: list[str]


# DEFENCE SESSION MODELS

class SessionCreate(BaseModel):
    project_id: int
    difficulty: Literal["basic", "intermediate", "advanced"] = "intermediate"


class AnswerSubmit(BaseModel):
    question: str
    answer: str = Field(min_length=1)


# HOME API

@app.get("/")
def home():
    return {
        "message": "Welcome to FYDPForge Backend!",
        "status": "Running successfully"
    }


# HEALTH API

@app.get("/health")
def health_check():
    return {"status": "healthy"}


# PROJECT APIs

@app.post("/projects")
def create_project(project: ProjectCreate):
    global project_counter

    project_id = project_counter
    project_counter += 1

    projects[project_id] = project.model_dump()

    return {
        "message": "Project created successfully",
        "project_id": project_id,
        "project": projects[project_id]
    }


@app.get("/projects")
def get_projects():
    return {
        "total_projects": len(projects),
        "projects": projects
    }


# MOCK DEFENCE SESSION APIs

# Start a defence session
@app.post("/sessions")
def start_session(session: SessionCreate):
    global session_counter

    if session.project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found. Please create a project first."
        )

    session_id = session_counter
    session_counter += 1

    sessions[session_id] = {
        "session_id": session_id,
        "project_id": session.project_id,
        "project_title": projects[session.project_id]["title"],
        "difficulty": session.difficulty,
        "status": "active",
        "answers": []
    }

    return {
        "message": "Mock defence session started successfully",
        "session": sessions[session_id]
    }


# Get all defence sessions
@app.get("/sessions")
def get_sessions():
    return {
        "total_sessions": len(sessions),
        "sessions": sessions
    }


# Get a specific defence session
@app.get("/sessions/{session_id}")
def get_session(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Defence session not found"
        )

    return {
        "session": sessions[session_id]
    }


# Submit student answer
@app.post("/sessions/{session_id}/answers")
def submit_answer(session_id: int, submission: AnswerSubmit):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Defence session not found"
        )

    session = sessions[session_id]

    if session["status"] != "active":
        raise HTTPException(
            status_code=400,
            detail="This defence session is not active"
        )

    answer_id = len(session["answers"]) + 1

    answer_data = {
        "answer_id": answer_id,
        "question": submission.question,
        "student_answer": submission.answer,
        "evaluation_status": "pending"
    }

    session["answers"].append(answer_data)

    return {
        "message": "Answer submitted successfully",
        "answer": answer_data
    }


# End defence session
@app.patch("/sessions/{session_id}/end")
def end_session(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Defence session not found"
        )

    sessions[session_id]["status"] = "completed"

    return {
        "message": "Defence session completed successfully",
        "session_id": session_id,
        "total_answers": len(sessions[session_id]["answers"])
    }
# DEFENCE EVALUATION MODEL

class EvaluationCreate(BaseModel):
    technical_correctness: int = Field(ge=0, le=100)
    conceptual_understanding: int = Field(ge=0, le=100)
    explanation_quality: int = Field(ge=0, le=100)
    strengths: list[str]
    weaknesses: list[str]
    suggestions: list[str]


# TEMPORARY EVALUATION STORAGE
evaluations = {}


# SAVE DEFENCE EVALUATION
@app.post("/sessions/{session_id}/evaluation")
def save_evaluation(session_id: int, evaluation: EvaluationCreate):

    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")

    if sessions[session_id]["status"] != "completed":
        raise HTTPException(
            status_code=400,
            detail="End the defence session before evaluation"
        )

    scores = [
        evaluation.technical_correctness,
        evaluation.conceptual_understanding,
        evaluation.explanation_quality
    ]

    overall_score = round(sum(scores) / len(scores))

    evaluations[session_id] = {
        **evaluation.model_dump(),
        "overall_score": overall_score,
        "readiness": (
            "Ready" if overall_score >= 75
            else "Needs Improvement"
        )
    }

    return {
        "message": "Evaluation saved successfully",
        "evaluation": evaluations[session_id]
    }


# GET READINESS REPORT
@app.get("/sessions/{session_id}/report")
def get_report(session_id: int):

    if session_id not in evaluations:
        raise HTTPException(
            status_code=404,
            detail="Evaluation not found"
        )

    return {
        "session_id": session_id,
        "readiness_report": evaluations[session_id]
    }