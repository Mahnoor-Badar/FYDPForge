
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Literal

import fitz
import os

from storage import initialize_database, save_data, load_data
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

from ai_module.project_analysis import analyze_project
from ai_module.question_generation import generate_questions
from ai_module.model_answers import generate_model_answers
from ai_module.answer_evaluation import evaluate_answer


app = FastAPI(
    title="FYDPForge API",
    description="AI-Powered FYP Defence Readiness Platform",
    version="1.0.0"
)


# DATABASE INITIALIZATION

initialize_database()

projects = {
    int(k): v for k, v in load_data("projects", {}).items()
}

sessions = {
    int(k): v for k, v in load_data("sessions", {}).items()
}

evaluations = {
    int(k): v for k, v in load_data("evaluations", {}).items()
}

project_counter = max(projects.keys(), default=0) + 1
session_counter = max(sessions.keys(), default=0) + 1


# REQUEST MODELS

class ProjectCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    degree: str = Field(min_length=2)
    domain: str = Field(min_length=2)
    description: str = Field(min_length=20)
    technologies: list[str] = Field(min_length=1)
    objectives: list[str] = Field(min_length=1)
    modules: list[str] = Field(min_length=1)


class SessionCreate(BaseModel):
    project_id: int
    difficulty: Literal["basic", "intermediate", "advanced"] = "intermediate"


class AnswerSubmit(BaseModel):
    question: str = Field(min_length=3)
    answer: str = Field(min_length=1)


class AIProjectRequest(BaseModel):
    project_id: int


class AIQuestionRequest(BaseModel):
    project_id: int
    total_questions: int = Field(default=10, ge=1, le=30)


class AIModelAnswerRequest(BaseModel):
    project_id: int
    questions: list[dict]


class AIEvaluationRequest(BaseModel):
    project_id: int
    question: str = Field(min_length=3)
    student_answer: str = Field(min_length=1)
    total_marks: int = Field(default=10, ge=1, le=100)


class SessionAIEvaluationRequest(BaseModel):
    total_marks: int = Field(default=10, ge=1, le=100)


class EvaluationCreate(BaseModel):
    technical_correctness: int = Field(ge=0, le=100)
    conceptual_understanding: int = Field(ge=0, le=100)
    explanation_quality: int = Field(ge=0, le=100)
    strengths: list[str]
    weaknesses: list[str]
    suggestions: list[str]


# HOME

@app.get("/")
def home():
    return {
        "message": "Welcome to FYDPForge Backend!",
        "status": "Running successfully"
    }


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


# MOCK VIVA SESSION APIs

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


@app.get("/sessions")
def get_sessions():
    return {
        "total_sessions": len(sessions),
        "sessions": sessions
    }


@app.get("/sessions/{session_id}")
def get_session(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Defence session not found"
        )

    return {"session": sessions[session_id]}


# SUBMIT ANSWER - DUPLICATE FIX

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

    question = submission.question.strip()
    answer = submission.answer.strip()

    if not answer:
        raise HTTPException(
            status_code=400,
            detail="Please enter an answer."
        )

    normalized_question = question.casefold()
    normalized_answer = answer.casefold()

    # Return the existing answer instead of raising 409.
    for existing_answer in session["answers"]:

        if (
            existing_answer["question"].strip().casefold()
            == normalized_question
            and existing_answer["student_answer"].strip().casefold()
            == normalized_answer
        ):
            return {
                "message": "Existing answer found. Continuing evaluation.",
                "answer": existing_answer
            }

    answer_id = max(
        (a["answer_id"] for a in session["answers"]),
        default=0
    ) + 1

    answer_data = {
        "answer_id": answer_id,
        "question": question,
        "student_answer": answer,
        "evaluation_status": "pending"
    }

    session["answers"].append(answer_data)
    save_data("sessions", sessions)

    return {
        "message": "Answer submitted successfully",
        "answer": answer_data
    }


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


# MANUAL DEFENCE EVALUATION

@app.post("/sessions/{session_id}/evaluation")
def save_evaluation(session_id: int, evaluation: EvaluationCreate):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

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


# PDF DOCUMENT UPLOAD

@app.post("/projects/{project_id}/upload-pdf")
async def upload_project_pdf(
    project_id: int,
    file: UploadFile = File(...)
):

    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    pdf_bytes = await file.read()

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
        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        extracted_pages = []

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


@app.get("/projects/{project_id}/document")
def get_project_document(project_id: int):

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


# MANUAL DEFENCE REPORT PDF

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
            if y < 60:
                pdf.showPage()
                y = height - 50
                pdf.setFont("Helvetica", 11)

            pdf.drawString(60, y, f"- {item}")
            y -= 20

    pdf.save()

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=f"FYDPForge_Report_{session_id}.pdf"
    )


# SESSION CONTEXT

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


# PROJECT DASHBOARD

@app.get("/projects/{project_id}/dashboard")
def get_project_dashboard(project_id: int):

    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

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
        "readiness": latest_evaluation.get(
            "readiness",
            "Not Evaluated"
        )
    }


@app.get("/projects/{project_id}/sessions")
def get_project_sessions(project_id: int):

    if project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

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


# AI PROJECT ANALYSIS

@app.post("/ai/analyze-project")
def ai_analyze_project(request: AIProjectRequest):

    if request.project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    project_data = projects[request.project_id]

    try:
        analysis = analyze_project(project_data)

        projects[request.project_id]["ai_analysis"] = analysis
        save_data("projects", projects)

        return {
            "message": "AI project analysis completed successfully",
            "project_id": request.project_id,
            "analysis": analysis
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI analysis failed: {str(e)}"
        )


# AI VIVA QUESTION GENERATION

@app.post("/ai/generate-questions")
def ai_generate_questions(request: AIQuestionRequest):

    if request.project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    project_data = projects[request.project_id]

    try:
        result = generate_questions(
            project_data,
            total_questions=request.total_questions
        )

        projects[request.project_id]["ai_questions"] = result
        save_data("projects", projects)

        return {
            "message": "Viva questions generated successfully",
            "project_id": request.project_id,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Question generation failed: {str(e)}"
        )


# AI MODEL ANSWERS

@app.post("/ai/generate-model-answers")
def ai_generate_model_answers(request: AIModelAnswerRequest):

    if request.project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    project_data = projects[request.project_id]

    if not request.questions:
        raise HTTPException(
            status_code=400,
            detail="Questions list cannot be empty"
        )

    try:
        result = generate_model_answers(
            project_data,
            request.questions
        )

        projects[request.project_id]["model_answers"] = result
        save_data("projects", projects)

        return {
            "message": "Model answers generated successfully",
            "project_id": request.project_id,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Model answer generation failed: {str(e)}"
        )


# AI ANSWER EVALUATION

@app.post("/ai/evaluate-answer")
def ai_evaluate_answer(request: AIEvaluationRequest):

    if request.project_id not in projects:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    project_data = projects[request.project_id]

    try:
        result = evaluate_answer(
            project_data,
            request.question,
            request.student_answer,
            total_marks=request.total_marks
        )

        return {
            "message": "AI answer evaluation completed successfully",
            "project_id": request.project_id,
            "evaluation": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI answer evaluation failed: {str(e)}"
        )


# SESSION-BASED AI ANSWER EVALUATION

@app.post("/sessions/{session_id}/answers/{answer_id}/ai-evaluate")
def evaluate_session_answer(
    session_id: int,
    answer_id: int,
    request: SessionAIEvaluationRequest
):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    session = sessions[session_id]

    answer = next(
        (
            a for a in session["answers"]
            if a["answer_id"] == answer_id
        ),
        None
    )

    if answer is None:
        raise HTTPException(
            status_code=404,
            detail="Answer not found"
        )

    project_data = projects[session["project_id"]]

    try:
        result = evaluate_answer(
            project_data,
            answer["question"],
            answer["student_answer"],
            total_marks=request.total_marks
        )

        answer["ai_evaluation"] = result
        answer["evaluation_status"] = "completed"

        save_data("sessions", sessions)

        return {
            "message": "Session answer evaluated successfully",
            "session_id": session_id,
            "answer_id": answer_id,
            "evaluation": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Session evaluation failed: {str(e)}"
        )


# AI READINESS REPORT

@app.get("/sessions/{session_id}/ai-readiness-report")
def get_ai_readiness_report(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    session = sessions[session_id]

    evaluated_answers = [
        answer for answer in session["answers"]
        if answer.get("ai_evaluation")
    ]

    if not evaluated_answers:
        raise HTTPException(
            status_code=400,
            detail="No AI-evaluated answers found for this session"
        )

    total_marks = sum(
        answer["ai_evaluation"].get("total_marks", 0)
        for answer in evaluated_answers
    )

    obtained_marks = sum(
        answer["ai_evaluation"].get("obtained_marks", 0)
        for answer in evaluated_answers
    )

    percentage = round(
        (obtained_marks / total_marks) * 100, 2
    ) if total_marks else 0

    all_missing_points = []
    all_suggestions = []

    for answer in evaluated_answers:
        evaluation = answer["ai_evaluation"]

        all_missing_points.extend(
            evaluation.get("missing_points", [])
        )

        all_suggestions.extend(
            evaluation.get("improvement_suggestions", [])
        )

    return {
        "session_id": session_id,
        "project_id": session["project_id"],
        "project_title": session["project_title"],
        "total_evaluated_answers": len(evaluated_answers),
        "total_marks": total_marks,
        "obtained_marks": obtained_marks,
        "overall_percentage": percentage,
        "readiness": (
            "Ready" if percentage >= 75
            else "Needs Improvement"
        ),
        "weaknesses": all_missing_points,
        "improvement_suggestions": all_suggestions
    }


# DOWNLOAD AI READINESS REPORT PDF

@app.get("/sessions/{session_id}/ai-readiness-report/pdf")
def download_ai_readiness_pdf(session_id: int):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    session = sessions[session_id]

    evaluated_answers = [
        answer for answer in session["answers"]
        if answer.get("ai_evaluation")
    ]

    if not evaluated_answers:
        raise HTTPException(
            status_code=400,
            detail="No AI evaluations found"
        )

    total_marks = sum(
        a["ai_evaluation"].get("total_marks", 0)
        for a in evaluated_answers
    )

    obtained_marks = sum(
        a["ai_evaluation"].get("obtained_marks", 0)
        for a in evaluated_answers
    )

    percentage = round(
        obtained_marks / total_marks * 100, 2
    ) if total_marks else 0

    os.makedirs("reports", exist_ok=True)

    file_path = f"reports/ai_readiness_{session_id}.pdf"

    pdf = canvas.Canvas(file_path, pagesize=A4)

    width, height = A4
    y = height - 50

    def write_line(text, font="Helvetica", size=11):
        nonlocal y

        pdf.setFont(font, size)

        wrapped = simpleSplit(
            str(text),
            font,
            size,
            width - 100
        )

        for line in wrapped:

            if y < 60:
                pdf.showPage()
                y = height - 50

            pdf.setFont(font, size)
            pdf.drawString(50, y, line)
            y -= 16

    write_line(
        "FYDPForge AI Readiness Report",
        "Helvetica-Bold",
        18
    )

    y -= 20

    write_line(f"Project: {session['project_title']}")
    write_line(f"Session ID: {session_id}")
    write_line(f"Evaluated Answers: {len(evaluated_answers)}")
    write_line(f"Obtained Marks: {obtained_marks}/{total_marks}")
    write_line(f"Overall Percentage: {percentage}%")

    write_line(
        f"Readiness: {'Ready' if percentage >= 75 else 'Needs Improvement'}",
        "Helvetica-Bold",
        12
    )

    y -= 20

    write_line(
        "ANSWER EVALUATIONS",
        "Helvetica-Bold",
        14
    )

    for index, answer in enumerate(evaluated_answers, start=1):

        evaluation = answer["ai_evaluation"]

        y -= 15

        write_line(
            f"Question {index}: {answer['question']}",
            "Helvetica-Bold"
        )

        write_line(
            f"Student Answer: {answer['student_answer']}"
        )

        write_line(
            f"Marks: {evaluation.get('obtained_marks', 0)}/"
            f"{evaluation.get('total_marks', 0)}"
        )

        write_line(
            f"Feedback: {evaluation.get('feedback', '')}"
        )

        for point in evaluation.get("missing_points", []):
            write_line(f"Missing point: {point}")

        for suggestion in evaluation.get("improvement_suggestions", []):
            write_line(f"Suggestion: {suggestion}")

        write_line(
            f"Improved Answer: {evaluation.get('improved_answer', '')}"
        )

    pdf.save()

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=f"FYDPForge_AI_Report_{session_id}.pdf"
    )
