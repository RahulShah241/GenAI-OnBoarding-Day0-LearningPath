# 🚀 TalentForge AI — Employee–Project Matching Platform

> Full-stack AI-assisted HR platform featuring interactive chatbot onboarding, dual NLP + LLM answer scoring, automatic employee profile generation, intelligent project–employee matching, AI tutor learning paths, and real-time RAG/CAG evaluation.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green?style=flat-square&logo=fastapi)
![React](https://img.shields.io/badge/React-18-61dafb?style=flat-square&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5-blue?style=flat-square&logo=typescript)
![SQLite](https://img.shields.io/badge/Database-SQLite_WAL-003B57?style=flat-square&logo=sqlite)
![Redis](https://img.shields.io/badge/Cache-Redis_CAG-DC382D?style=flat-square&logo=redis)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker)

---

## 📌 What It Solves

Traditional onboarding captures job titles and years of experience — capturing little about **actual technical depth**. New hires fill out static forms, HR relies on guesswork, and project assignment becomes an inefficient manual process.

**TalentForge AI solves three core operational bottlenecks:**
1. **Knowledge Quality Problem** — A real-time scoring threshold gate evaluates responses during onboarding. Low-substance answers are flagged for re-attempt before persistence, ensuring only validated data builds employee profiles.
2. **Dynamic Skills Gap Problem** — An NLP skill extraction pipeline identifies competencies from conversational responses and syncs them directly into the employee record, enriching matching continuously as more topics are completed.
3. **Project Allocation Problem** — A weighted matching algorithm (70% skill overlap + 30% experience) ranks candidates against open projects, surfacing exact matched and missing competencies for HR action.

---

## 🏗️ Architecture & Core Components

```
┌────────────────────────────────────────────────────────┐
│               React + TypeScript Frontend              │
│       (Role-Based UI: Employee, HR, Administrator)     │
└───────────────────────────┬────────────────────────────┘
                            │ REST API (JWT Bearer)
┌───────────────────────────▼────────────────────────────┐
│                  FastAPI Backend Server                │
│                                                        │
│  ├── /auth        JWT Authentication & Session Mgmt    │
│  ├── /employee    Chatbot Flow & Profile Generation    │
│  ├── /projects    Project Catalog & Allocation Details │
│  ├── /employees   Employee Management & Chat History   │
│  ├── /matching    Ranked Suggestions & Skill Gaps      │
│  └── /cag         Cache-Augmented Generation Metrics   │
└─────────────┬───────────────────────────┬──────────────┘
              │                           │
┌─────────────▼──────────────┐ ┌──────────▼──────────────┐
│     SQLite DB (WAL Mode)   │ │    Redis Cache (CAG)    │
│  - Employees               │ │  - Learning Paths       │
│  - Projects                │ │  - Course Recs          │
│  - Responses & Profiles    │ │  - In-Memory Fallback   │
└────────────────────────────┘ └─────────────────────────┘
```

### 1. Dual Scoring Pipeline
- **NLP Scorer**: Evaluates keyword density, topic relevance, answer length, and structured markers.
- **LLM Scorer**: Evaluates relevance, depth, and clarity (0–5 scale) with constructive written feedback.
- **Scoring Engine**: Combines both sub-scores: `mean(nlp_score, llm_avg)` capped at 5.0. Responses below `SCORE_THRESHOLD` (2.5) prompt for refinement before storage.

### 2. Weighted Matching Formula
```python
skill_score = (matched_skills / required_skills) * 100   # 0–100
exp_score   = min(employee_exp / required_exp, 1) * 100  # 0–100
final_score = round(0.7 * skill_score + 0.3 * exp_score) # 0–100 integer
```
*Required experience is derived from required role levels: Junior (1 yr), Mid (3 yrs), Senior (5 yrs), Lead (7 yrs).*

---

## ⚡ Quick Start Options

### Option A: Running with Docker (Recommended)

Build and launch the complete stack (**FastAPI Backend + Redis + React Frontend**):

```bash
docker compose up --build
```

- **Frontend UI**: [http://localhost:8080](http://localhost:8080)
- **Backend API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

To stop the services:
```bash
docker compose down
```

---

### Option B: Native One-Command Local Startup

Run the root automation script (starts backend, initialises SQLite, and launches Vite):

```bash
python start.py
```

Windows shortcuts:
- **Batch**: `start.bat`
- **PowerShell**: `.\start.ps1`

---

### Option C: Manual Development Setup

#### 1. Backend Setup (FastAPI + SQLite)
```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate      # Windows (or: source .venv/bin/activate on Linux/macOS)
pip install -r requirements.txt
python -c "from database import init_db; init_db()"
uvicorn main:app --reload --port 8000
```

#### 2. Frontend Setup (React + Vite)
```bash
cd frontend
npm install
npm run dev
```

---

## 🔑 Demo Credentials

| Role | Email | Password | Access Capabilities |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin@aionboarding.com` | `admin123` | Full access, user creation, employee edits, system governance |
| **HR Director** | `hr@aionboarding.com` | `hr123` | Project catalog, employee profiles, project-candidate matching |
| **Employee 1** | `rahul@aionboarding.com` | `password123` | Interactive chatbot onboarding, personal profile, job matches |
| **Employee 2** | `anita@aionboarding.com` | `anita123` | Interactive chatbot onboarding, personal profile, job matches |
| **Employee 3** | `priya@aionboarding.com` | `e003123` | Interactive chatbot onboarding, personal profile, job matches |

---

## 🧪 Automated Testing & Evaluation

### Running Backend Unit & Integration Tests
```bash
pytest backend/tests/ -v
```

### Running Real-Time RAG Evaluation Suite
```bash
pytest rag_evaluation/ -v
```

### 📐 Evaluation Scorecard (The 4 Major RAGAS Metrics)

| Case ID | Category | Context Relevance | Faithfulness | Answer Relevance | Composite Score | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **LP-001** | Learning Path | 0.78 | 0.77 | 0.87 | 0.84 | **[PASS]** |
| **LP-002** | Learning Path | 0.60 | 0.77 | 0.80 | 0.79 | **[PASS]** |
| **CR-001** | Course Recommendations | 0.60 | 0.81 | 0.84 | 0.84 | **[PASS]** |
| **RET-001** | Candidate Retrieval | 1.00 | 1.00 | 0.67 | 0.90 | **[PASS]** |
| **RET-002** | Candidate Retrieval | 1.00 | 1.00 | 0.33 | 0.80 | **[PASS]** |

---

## 📂 Project Structure

```
.
├── backend/
│   ├── auth/                # JWT tokens, password hashing, and role dependencies
│   ├── data/                # SQLite embedded app.db storage (auto-seeded)
│   ├── evaluation/          # Evaluation metrics package for backend
│   ├── routers/             # Modular domain routes (auth, chatbot, projects, employees, matching, cag)
│   ├── services/            # NLP scorer, LLM scorer, scoring engine, CAG cache, learning path
│   ├── tests/               # Backend test suite (test_api_sqlite.py, test_cag.py, test_sqlite_db.py)
│   ├── database.py          # SQLite repository layer with WAL concurrency
│   ├── Dockerfile           # Backend container specification
│   ├── main.py              # Application entry point (< 85 lines)
│   ├── matching.py          # 70/30 weighted project-candidate algorithm
│   ├── requirements.txt     # Python dependencies
│   ├── schemas.py           # Pydantic request/response validation models
│   └── seed_data.py         # 10 enterprise employee & project records (bcrypt hashed)
├── frontend/
│   ├── src/
│   │   ├── api/             # api.ts (REST helpers) & hooks.ts (TanStack Query hooks)
│   │   ├── auth/            # ProtectedRoute wrapper
│   │   ├── components/      # UI components (Radix + Tailwind CSS + Lucide)
│   │   ├── pages/           # Admin, HR, and Employee views
│   │   ├── store/           # authStore.ts (Zustand state) & questions.ts (Typed questions)
│   │   └── types/           # TypeScript interfaces (Employee, Project, ChatData)
│   ├── package.json
│   └── Dockerfile
├── rag_evaluation/          # Automated RAG evaluation test suite
├── docker-compose.yml       # Production stack orchestration (FastAPI + Redis + Vite)
├── start.py                 # Cross-platform single-command runner
├── .env.example             # Documented environment template
└── README.md                # Project documentation
```
