# 🧪 Real-Time RAG Evaluation Suite — TalentForge AI

Real-time, on-the-go automated evaluation suite for Retrieval-Augmented Generation (RAG) and Cache-Augmented Generation (CAG) within the **TalentForge AI** platform.

---

## 📌 Overview

Rather than relying on static or manually loaded offline datasets, evaluation runs **dynamically on the go** whenever a user triggers an LLM response or cache retrieval:
1. **Curated Course Recommendations** (`backend/services/course_recommender.py` & `/projects/{project_id}/recommended-courses`)
2. **AI Professional Tutor Learning Path** (`backend/services/learning_path.py` & `/projects/{project_id}/learning-path`)

---

## 📐 The 4 Major Metrics

| Metric | Target Dimension | Definition | Target |
| :--- | :--- | :--- | :--- |
| **Answer Relevancy** | Query $\leftrightarrow$ Response | Measures how closely the generated response matches the user's query intent. | $\ge 70\%$ |
| **Faithfulness** | Context $\leftrightarrow$ Response | Evaluates whether the response stays true to the retrieved evidence (groundedness / hallucination detection). | $\ge 70\%$ |
| **Context Precision** | Query $\leftrightarrow$ Context | Assesses how relevant the retrieved chunks are to the query (signal-to-noise ratio). | $\ge 70\%$ |
| **Context Recall** | Ground Truth $\leftrightarrow$ Context | Determines whether all necessary information was retrieved into the context. | $\ge 90\%$ |

---

## 📂 Directory Structure

```
rag_evaluation/
├── __init__.py                  # Package exports
├── metrics.py                   # The 4 Major Metrics & IR evaluation algorithms
├── test_realtime_evaluator.py   # Automated pytest suite for real-time evaluator & API
├── requirements.txt             # Python dependencies
└── README.md                    # Documentation
```

---

## 🚀 Running the Automated Tests

Run the test suite using `pytest`:

```bash
pytest rag_evaluation/test_realtime_evaluator.py -v
```

Or run all backend tests:

```bash
pytest backend/test_sqlite_db.py backend/test_api_sqlite.py rag_evaluation/ -v
```
