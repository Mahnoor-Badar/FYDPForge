
from fastapi import FastAPI, HTTPException, UploadFile, File
import fitz
from pydantic import BaseModel, Field
from typing import Literal
from storage import initialize_database, save_data, load_data
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from fastapi.responses import FileResponse
import os

app = FastAPI(
    title="FYDPForge API",
    description="AI-Powered FYP Defence Readiness Platform",
    version="1.0.0"
)

# DATABASE INITIALIZATION

initialize_database()

# Load saved data
projects = {
    int(k): v for k, v in load_data("projects", {}).items()
}

sessions = {
    int(k): v for k, v in load_data("sessions", {}).items()
}

evaluations = {
    int(k): v for k, v in load_data("evaluations", {}).items()
}

# Continue IDs from previously saved records
project_counter = max(projects.keys(), default=0) + 1
session_counter = max(sessions.keys(), default=0) + 1


# PROJECT MODELS

class ProjectCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    degree: str = Field(min_length=2)
    domain: str = Field(min_length=2)
    description: str = Field(min_length=20)

    technologies: list[str] = Field(min_length=1)
    objectives: list[str] = Field(min_length=1)
    modules: list[str] = Field(min_length=1)


# DEFENCE SESSION MODELS

class SessionCreate(BaseModel):
    project_id: int
    difficulty: Literal["basic", "intermediate", "advanced"] = "intermediate"


class AnswerSubmit(BaseModel):
    question: str = Field(min_length=3)
    answer: str = Field(min_length=5)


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
    save_data("projects", projects)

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
    save_data("sessions", sessions)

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
        # Prevent duplicate answer submissions
    normalized_question = submission.question.strip().casefold()
    normalized_answer = submission.answer.strip().casefold()

    for existing_answer in session["answers"]:
        if (
            existing_answer["question"].strip().casefold()
            == normalized_question
            and existing_answer["student_answer"].strip().casefold()
            == normalized_answer
        ):
            raise HTTPException(
                status_code=409,
                detail="This answer has already been submitted for this question."
            )

    answer_id = len(session["answers"]) + 1

    answer_data = {
        "answer_id": answer_id,
        "question": submission.question,
        "student_answer": submission.answer,
        "evaluation_status": "pending"
    }

    session["answers"].append(answer_data)
    save_data("sessions", sessions)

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
    save_data("sessions", sessions)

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
    save_data("evaluations", evaluations)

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
# PDF DOCUMENT UPLOAD AND TEXT EXTRACTION

@app.post("/projects/{project_id}/upload-pdf")
async def upload_project_pdf(
    project_id: int,
    file: UploadFile = File(...)
):

    # Check project exists
    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    # Check PDF extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Read uploaded file
    pdf_bytes = await file.read()

    # Check file size (10 MB maximum)
    if len(pdf_bytes) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF size must not exceed 10 MB"
        )

    if not pdf_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty"
        )

    try:
        # Open PDF
        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        extracted_pages = []

        # Extract text page by page
        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text")

            extracted_pages.append({
                "page": page_number,
                "text": page_text
            })

        full_text = "\n".join(
            page["text"] for page in extracted_pages
        )

        page_count = len(document)
        document.close()

        if not full_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        # Save extracted document information
        projects[project_id]["document"] = {
            "filename": file.filename,
            "page_count": page_count,
            "extracted_text": full_text,
            "pages": extracted_pages
        }
        save_data("projects", projects)

        return {
            "message": "PDF uploaded and processed successfully",
            "project_id": project_id,
            "filename": file.filename,
            "total_pages": page_count,
            "extracted_text": full_text
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file"
        )
        # GET UPLOADED PROJECT DOCUMENT

@app.get("/projects/{project_id}/document")
async def get_project_document(project_id: int):

    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    document = projects[project_id].get("document")

    if not document:
        raise HTTPException(
            status_code=404,
            detail="No document uploaded for this project"
        )

    return {
        "project_id": project_id,
        "filename": document["filename"],
        "page_count": document["page_count"],
        "extracted_text": document["extracted_text"],
        "pages": document["pages"]
    }
# DOWNLOAD PDF DEFENCE REPORT

@app.get("/sessions/{session_id}/report/pdf")
def download_report_pdf(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    if session_id not in evaluations:
        raise HTTPException(
            status_code=404,
            detail="Evaluation not found"
        )

    evaluation = evaluations[session_id]

    os.makedirs("reports", exist_ok=True)

    file_path = f"reports/session_report_{session_id}.pdf"

    pdf = canvas.Canvas(file_path, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "FYDPForge Defence Readiness Report")

    y -= 50

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"Session ID: {session_id}")

    y -= 35

    scores = [
        ("Technical Correctness", evaluation["technical_correctness"]),
        ("Conceptual Understanding", evaluation["conceptual_understanding"]),
        ("Explanation Quality", evaluation["explanation_quality"])
    ]

    for label, score in scores:
        pdf.drawString(50, y, f"{label}: {score}/100")
        y -= 25

    sections = ["strengths", "weaknesses", "suggestions"]

    for section in sections:
        y -= 15
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(50, y, section.capitalize())
        y -= 25

        pdf.setFont("Helvetica", 11)

        for item in evaluation.get(section, []):
            pdf.drawString(60, y, f"- {item}")
            y -= 20

            if y < 60:
                pdf.showPage()
                y = height - 50
                pdf.setFont("Helvetica", 11)

    pdf.save()

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=f"FYDPForge_Report_{session_id}.pdf"
    )

# SESSION CONTEXT TRACKING

@app.get("/sessions/{session_id}/context")
def get_session_context(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    session = sessions[session_id]
    project_id = session["project_id"]

    return {
        "session_id": session_id,
        "project": projects.get(project_id, {}),
        "difficulty": session["difficulty"],
        "status": session["status"],
        "total_answers": len(session["answers"]),
        "answer_history": session["answers"],
        "evaluation": evaluations.get(session_id, {}),
        "context_available": True
    }


# PROJECT WEAKNESS TRACKING

@app.get("/projects/{project_id}/weaknesses")
def get_project_weaknesses(project_id: int):

    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    all_weaknesses = []
    all_suggestions = []
    evaluated_sessions = 0

    for session_id, session in sessions.items():

        if session["project_id"] != project_id:
            continue

        if session_id not in evaluations:
            continue

        evaluated_sessions += 1

        evaluation = evaluations[session_id]

        all_weaknesses.extend(
            evaluation.get("weaknesses", [])
        )

        all_suggestions.extend(
            evaluation.get("suggestions", [])
        )

    return {
        "project_id": project_id,
        "project_title": projects[project_id]["title"],
        "evaluated_sessions": evaluated_sessions,
        "total_weaknesses": len(all_weaknesses),
        "weaknesses": all_weaknesses,
        "suggestions": all_suggestions
    }
@app.get("/projects/{project_id}/dashboard")
def get_project_dashboard(project_id: int):

    if project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")

    project = projects[project_id]

    project_sessions = {
        sid: session
        for sid, session in sessions.items()
        if session["project_id"] == project_id
    }

    completed_sessions = [
        sid for sid, session in project_sessions.items()
        if session["status"] == "completed"
    ]

    evaluated_sessions = [
        sid for sid in completed_sessions
        if sid in evaluations
    ]

    latest_evaluation = {}

    if evaluated_sessions:
        latest_id = max(evaluated_sessions)
        latest_evaluation = evaluations[latest_id]

    return {
        "project_id": project_id,
        "project_title": project["title"],
        "degree": project["degree"],
        "domain": project["domain"],
        "document_uploaded": bool(project.get("document")),
        "total_sessions": len(project_sessions),
        "completed_sessions": len(completed_sessions),
        "evaluated_sessions": len(evaluated_sessions),
        "latest_evaluation": latest_evaluation,
        "readiness": latest_evaluation.get("readiness", "Not Evaluated")
    }
@app.get("/projects/{project_id}/sessions")
def get_project_sessions(project_id: int):

    if project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")

    project_sessions = []

    for session_id, session in sessions.items():
        if session["project_id"] == project_id:
            project_sessions.append({
                "session_id": session_id,
                "project_id": project_id,
                "difficulty": session["difficulty"],
                "status": session["status"],
                "total_answers": len(session["answers"]),
                "evaluation": evaluations.get(session_id, {})
            })

    return {
        "project_id": project_id,
        "project_title": projects[project_id]["title"],
        "total_sessions": len(project_sessions),
        "sessions": project_sessions
    }