# FYDPForge

### AI-Powered Final Year Project Defence Preparation Platform

> **Build your project. Understand your project. Defend your project.**

FYDPForge is a Generative AI platform that helps undergraduate computing students prepare for their Final Year Project (FYP) defence and viva. Students upload their FYP documentation, and the platform analyzes it, identifies the project's technical domains, and turns it into personalized viva questions, model answers, an adaptive mock viva, and a readiness report.

**Status:** MVP / Hackathon Project &nbsp;|&nbsp; **Version:** 1.0

**Live Demo:** _add Streamlit Community Cloud link here_

---

## Table of Contents

- [The Problem](#the-problem)
- [Key Features](#key-features)
- [How It Works](#how-it-works)
- [System Architecture](#system-architecture)
- [Supported Project Domains](#supported-project-domains)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Deployment](#deployment)
- [Project Structure](#project-structure)
- [Evaluation Rubric](#evaluation-rubric)
- [Scope and Limitations](#scope-and-limitations)
- [Roadmap](#roadmap)
- [Team](#team)

---

## The Problem

Students often finish their project and documentation but struggle to defend them. Common challenges:

- **Generic preparation material:** question banks rarely match a student's actual project.
- **Weak technical justification:** students know *what* they used but not *why*.
- **Limited practice:** few students have access to a realistic, project-specific mock examiner.
- **Hidden knowledge gaps:** weaknesses surface only during the real defence.
- **No personalized feedback** on accuracy, completeness, and relevance.
- **Diverse project types:** AI/ML, cybersecurity, IoT, embedded, networking, web, mobile, and more cannot be served by one fixed question bank.

FYDPForge addresses these with document-grounded Generative AI, multi-domain project understanding, and adaptive assessment.

---

## Key Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Documentation Upload** | Upload your FYP report as a PDF, with validation and clear error handling for empty, unreadable, or unsupported files. |
| 2 | **AI Project Analysis** | Extracts title, objectives, methodology, technologies, architecture, testing, limitations and more. Missing information is marked unavailable, never fabricated. |
| 3 | **Multi-Domain Classification** | Detects primary and secondary domains (e.g. AI/ML + IoT + Embedded + Mobile) instead of forcing a single category. |
| 4 | **Project Understanding Profile** | A structured summary you can review and correct before preparation begins. |
| 5 | **Personalized Viva Questions** | Universal, domain-specific, and project-specific questions across multiple categories and four difficulty levels. |
| 6 | **Model Answers** | Suggested answer, explanation, key concepts, project context, and common mistakes. |
| 7 | **Interactive Mock Viva** | An AI examiner asks one question at a time and adapts follow-ups to your previous answer. |
| 8 | **Answer Evaluation** | Rubric-based scoring with feedback on what was correct, missing, and wrong, plus a stronger example answer. |
| 9 | **Weakness Identification** | Tracks performance by category and domain and recommends revision topics. |
| 10 | **Readiness Report** | Consolidated report with domain-wise and category-wise performance, exportable as PDF. |

### Adaptive examiner logic

| Student answer | Examiner response |
|---|---|
| Strong | Ask a more advanced question |
| Incomplete | Ask a clarification question |
| Weak conceptual understanding | Ask a foundational question |
| Unsupported justification | Probe the student's reasoning |
| Incorrect explanation | Ask a related question to test the underlying concept |

---

## How It Works

1. Open FYDPForge and go to the dashboard.
2. Upload your FYP documentation (PDF).
3. The system validates the file and extracts text and page information.
4. Gemini analyzes the content and identifies technical domains.
5. A **Project Understanding Profile** is generated.
6. You review and correct the profile.
7. Choose a mode: generate viva questions, or start a mock viva.
8. Answer questions; the AI evaluates each answer and generates adaptive follow-ups.
9. Weak areas are identified.
10. Receive your final **Viva Readiness Report**.

### Application Workflow

<!--
  PASTE YOUR WORKFLOW DIAGRAM SCREENSHOT BELOW.
  Replace the placeholder path with your image, e.g. docs/images/workflow.png
-->

![Application Workflow Diagram](docs/images/workflow-diagram.png)

> _Placeholder: Application Workflow (Mermaid flowchart screenshot)_

---

## System Architecture

FYDPForge uses a lightweight, Python-based architecture with four processing layers:

1. **Presentation Layer:** Streamlit handles uploads, navigation, question display, mock viva interaction, and feedback.
2. **Application Logic Layer:** Python handles prompt construction, response validation, session management, and module coordination.
3. **Document Processing Layer:** PyMuPDF extracts text and page references from uploaded PDFs.
4. **AI Processing Layer:** Gemini API handles project analysis, domain classification, question generation, model answers, adaptive questioning, and evaluation.

### High-Level Architecture Diagram

<img width="1600" height="789" alt="WhatsApp Image 2026-12-19 at 11 13 34 AM" src="https://github.com/user-attachments/assets/8837689e-dc9d-4d4e-b787-f6ef45103e5a" />


---

## Supported Project Domains

A single project can belong to **multiple domains**. They are identified from the documentation, not picked from a fixed dropdown, and students can review and correct the result.

- Web Development
- Mobile Application Development
- Artificial Intelligence / Machine Learning
- Data Science
- Cybersecurity
- Database Systems
- Computer Networks
- Internet of Things (IoT)
- Embedded Systems
- Robotics
- Software Engineering
- Other / combined computing domains

> Supporting a domain does not guarantee expert-level assessment of every specialized topic. Advanced hardware analysis, mathematical derivations, and specialized engineering verification are future work.

---

## Tech Stack

| Technology | Role |
|---|---|
| **Streamlit** | Frontend and web interface |
| **Python** | Application logic and backend processing |
| **Gemini API** | Project analysis, domain classification, question generation, model answers, evaluation |
| **PyMuPDF** | PDF text extraction and page references |
| **Git / GitHub** | Version control and collaboration |
| **Streamlit Community Cloud** | Hosting and deployment |
| **Streamlit Secrets** | Secure API key management |

---

## Getting Started

### Prerequisites

- Python 3.10+
- A [Gemini API key](https://aistudio.google.com/app/apikey)

### Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd fydpforge

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Configure your API key

Create `.streamlit/secrets.toml` (this file must **never** be committed to GitHub):

```toml
GEMINI_API_KEY = "your-gemini-api-key"
```

Make sure `.streamlit/secrets.toml` is listed in `.gitignore`.

### Run locally

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## Deployment

1. Push the source code to GitHub.
2. Create a new app on [Streamlit Community Cloud](https://streamlit.io/cloud) and point it at the repository.
3. Add `GEMINI_API_KEY` under **App settings → Secrets**.
4. Deploy and test the live app.

The MVP needs no separate database or backend hosting.

---

## Project Structure

> _Suggested layout. Adjust to match your actual repository._

```
FYDPForge/ 
│ 
├── app.py 
├── requirements.txt 
├── README.md 
│ 
├── pages/ 
│   ├── dashboard.py 
│   ├── upload_document.py 
│   ├── project_analysis.py 
│   ├── viva_preparation.py 
│   ├── mock_viva.py 
│   └── performance_report.py 
│ 
├── modules/ 
│   ├── document_processor.py 
│   ├── project_analyzer.py 
│   ├── domain_classifier.py 
│   ├── question_generator.py 
│   ├── answer_evaluator.py 
│   ├── mock_viva_engine.py 
│   └── report_generator.py 
│ 
├── prompts/ 
│   ├── project_analysis.py 
│   ├── domain_classification.py 
│   ├── question_generation.py 
│   ├── answer_evaluation.py 
│   └── mock_viva.py 
│ 
└── .gitignore
```

---

## Evaluation Rubric

Every answer is scored with a fixed rubric so results stay consistent across domains.

| Criterion | Score |
|---|---|
| Technical Accuracy | 0–5 |
| Conceptual Understanding | 0–5 |
| Project Relevance | 0–5 |
| Completeness | 0–5 |
| Technical Justification | 0–5 |
| **Total** | **25** (convertible to %) |

The rubric stays the same across domains, but the technical expectations vary by question. For example, accuracy on an ML question is judged on ML concepts, not on an IoT checklist.

### Readiness classification

- Needs Significant Preparation
- Requires Further Improvement
- Moderately Prepared
- Well Prepared

> These are preparation indicators, **not** predictions or guarantees of actual examination results.

---

## Scope and Limitations

### Design safeguards

- Responses are grounded in the uploaded documentation.
- Undocumented technologies or features are never assumed.
- Documented facts are distinguished from inferred or general explanations.
- AI output is validated (structured JSON) before it is displayed.
- API timeouts and quota errors are handled without losing the session.

### Out of scope for the MVP

FYDPForge does **not**:

- Guarantee success in a real FYP examination
- Replace supervisors or human examiners
- Provide official university grading
- Verify that a student built every documented feature
- Guarantee that generated questions will appear in an actual viva
- Act as a general-purpose academic chatbot

### Known limitations

- Scanned PDFs (no OCR yet) may yield missing content.
- Diagrams and equations are not interpreted.
- Quality depends on documentation quality and Gemini API availability and quota.

### Privacy

Uploaded documents are used only for the current session and are not publicly accessible. Avoid uploading sensitive information you are not comfortable processing through a third-party AI API.

---

## Roadmap

- [ ] DOCX document support
- [ ] OCR for scanned documents
- [ ] Voice-based mock viva (speech-to-text / text-to-speech)
- [ ] Student authentication and persistent accounts
- [ ] Historical examination records
- [ ] University-specific rubrics
- [ ] Supervisor dashboard
- [ ] Multiple examiner personalities
- [ ] GitHub repository / source-code analysis
- [ ] Documented-vs-implemented functionality comparison
- [ ] Architecture and database diagram interpretation

---

## Team

| Member | Role |
|---|---|
| **Mahnoor** (Team Lead) | Research, Documentation, Slides & Presentation |
| **Ayesha Hafeez** | Frontend (Streamlit) |
| **Ijaz Raheem** | LLM Integration (Gemini) |
| **Hooria Shafaat** | Backend (Python) |


---


<p align="center"><i>FYDPForge helps students understand their projects, justify their technical decisions, and defend their work with confidence.</i></p>
