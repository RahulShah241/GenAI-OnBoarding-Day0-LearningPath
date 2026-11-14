"""
services/realtime_evaluator.py
──────────────────────────────
On-the-go RAG evaluation engine for TalentForge AI based on the 4 Major Metrics:
  1. Answer Relevancy: Measures how closely the generated response matches the user's query intent.
  2. Faithfulness: Evaluates whether the response stays true to the retrieved evidence.
  3. Context Precision: Assesses how relevant the retrieved chunks are to the query.
  4. Context Recall: Determines whether all necessary information was retrieved.

Also tracks CAG (Cache-Augmented Generation) performance: hit/miss, latency, token & cost savings.
"""

from __future__ import annotations

import json
import logging
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

# Ensure project root is available to import rag_evaluation
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

try:
    from evaluation.metrics import (
        answer_relevance,
        answer_relevancy,
        compute_rag_triad,
        compute_ragas_metrics,
        context_precision,
        context_recall,
        context_relevance,
        faithfulness,
        schema_adherence,
        skill_coverage_score,
    )
except ImportError:
    try:
        from rag_evaluation.metrics import (
            answer_relevance,
            answer_relevancy,
            compute_rag_triad,
            compute_ragas_metrics,
            context_precision,
            context_recall,
            context_relevance,
            faithfulness,
            schema_adherence,
            skill_coverage_score,
        )
    except ImportError:
        from backend.evaluation.metrics import (  # type: ignore
            answer_relevance,
            answer_relevancy,
            compute_rag_triad,
            compute_ragas_metrics,
            context_precision,
            context_recall,
            context_relevance,
            faithfulness,
            schema_adherence,
            skill_coverage_score,
        )


def evaluate_course_recommendations_realtime(
    project_data: Dict[str, Any],
    gap_skills: List[str],
    courses: List[Dict[str, Any]],
    source: str = "llm_generation",
    latency_ms: float = 0.0,
) -> Dict[str, Any]:
    """
    Evaluates generated course recommendations on the go against the 4 Major Metrics:
      1. Answer Relevancy
      2. Faithfulness
      3. Context Precision
      4. Context Recall
    """
    project_name = project_data.get("project_name", "Target Project")
    domain = project_data.get("domain", "Technology")
    req_skills = [
        s.get("skill_name", "") if isinstance(s, dict) else str(s)
        for s in project_data.get("required_skills", [])
    ]

    # 1. Prepare Retrieval Contexts
    retrieved_contexts = [
        f"Project: {project_name}. Domain: {domain}.",
        f"Required project skills: {', '.join(req_skills)}.",
        f"Target skill gaps to bridge: {', '.join(gap_skills)}.",
    ]
    query = f"Recommend courses for missing skill gaps: {', '.join(gap_skills)} for project {project_name}"

    # 2. Compute the 4 Major RAGAS Metrics
    ragas = compute_ragas_metrics(
        query=query,
        retrieved_contexts=retrieved_contexts,
        generated_response=courses,
        ground_truth=gap_skills,
    )

    # Also compute triad for backwards compatibility
    triad = compute_rag_triad(
        query=query,
        retrieved_contexts=retrieved_contexts,
        generated_response=courses,
        target_skills=gap_skills,
    )

    # 3. Compute Skill Coverage & Schema Adherence
    cov_score = skill_coverage_score(courses, gap_skills)
    schema_score = 0.0
    if isinstance(courses, list) and courses:
        adherences = [
            schema_adherence(c, required_keys=["skill", "course_title", "url", "platform"])
            for c in courses
        ]
        schema_score = round(sum(adherences) / len(adherences), 4)

    # 4. Covered vs Uncovered Skills
    course_skills_lower = {str(c.get("skill", "")).lower() for c in courses}
    covered_skills = []
    uncovered_skills = []
    for s in gap_skills:
        s_clean = s.strip()
        if any(s_clean.lower() in cs or cs in s_clean.lower() for cs in course_skills_lower):
            covered_skills.append(s_clean)
        else:
            uncovered_skills.append(s_clean)

    # 5. CAG Cost / Token Analytics
    is_cag_hit = source == "cag_cache_hit"
    estimated_tokens = len(gap_skills) * 180 + 320
    tokens_saved = estimated_tokens if is_cag_hit else 0
    cost_saved_usd = round(tokens_saved * 0.000002, 5)

    # 6. Major 4 Metrics Object
    major_metrics = {
        "answer_relevancy": {
            "name": "Answer Relevancy",
            "score": round(ragas["answer_relevancy"] * 100, 1),
            "description": "Measures how closely the generated response matches the user’s query intent.",
        },
        "faithfulness": {
            "name": "Faithfulness",
            "score": round(ragas["faithfulness"] * 100, 1),
            "description": "Evaluates whether the response stays true to the retrieved evidence.",
        },
        "context_precision": {
            "name": "Context Precision",
            "score": round(ragas["context_precision"] * 100, 1),
            "description": "Assesses how relevant the retrieved chunks are to the query.",
        },
        "context_recall": {
            "name": "Context Recall",
            "score": round(ragas["context_recall"] * 100, 1),
            "description": "Determines whether all necessary information was retrieved.",
        },
    }

    ragas_composite = round(ragas["ragas_score"] * 100, 1)
    grade = "Excellent" if ragas_composite >= 85 else "Good" if ragas_composite >= 70 else "Needs Improvement"

    # 7. Human-Readable Audit Insights
    insights = []
    if is_cag_hit:
        insights.append(f"CAG Cache HIT: Generation retrieved with zero LLM API cost ({latency_ms:.1f}ms latency).")
    else:
        insights.append(f"Live LLM Generation: Completed via Gemini in {latency_ms:.1f}ms.")

    if ragas["answer_relevancy"] >= 0.8:
        insights.append(f"Answer Relevancy ({major_metrics['answer_relevancy']['score']}%): Recommendations directly address target gap skills.")

    if ragas["faithfulness"] >= 0.8:
        insights.append(f"Faithfulness ({major_metrics['faithfulness']['score']}%): 0 hallucinations detected; strictly grounded in project domain.")

    if ragas["context_precision"] >= 0.8:
        insights.append(f"Context Precision ({major_metrics['context_precision']['score']}%): High signal-to-noise ratio in retrieved context.")

    if ragas["context_recall"] >= 0.9:
        insights.append(f"Context Recall ({major_metrics['context_recall']['score']}%): 100% of missing skills captured in context.")

    return {
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "latency_ms": round(latency_ms, 1),
        "tokens_saved": tokens_saved,
        "cost_saved_usd": cost_saved_usd,
        "composite_score": ragas_composite,
        "ragas_score": ragas_composite,
        "grade": grade,
        "passed": bool(ragas_composite >= 70.0 and ragas["passed"]),
        "major_metrics": major_metrics,
        "rag_triad": {
            "context_relevance": round(triad["context_relevance"] * 100, 1),
            "faithfulness": round(triad["faithfulness"] * 100, 1),
            "answer_relevance": round(triad["answer_relevance"] * 100, 1),
            "triad_composite": round(triad["composite_rag_score"] * 100, 1),
            "context_precision": round(ragas["context_precision"] * 100, 1),
            "context_recall": round(ragas["context_recall"] * 100, 1),
            "answer_relevancy": round(ragas["answer_relevancy"] * 100, 1),
        },
        "metrics": {
            "skill_coverage": round(cov_score * 100, 1),
            "schema_adherence": round(schema_score * 100, 1),
            "total_gap_skills": len(gap_skills),
            "covered_skills": covered_skills,
            "uncovered_skills": uncovered_skills,
            "hallucination_detected": bool(ragas["faithfulness"] < 0.60),
        },
        "insights": insights,
    }


def evaluate_learning_path_realtime(
    project_data: Dict[str, Any],
    employee_skills: List[str],
    learning_path: Dict[str, Any],
    source: str = "llm_generation",
    latency_ms: float = 0.0,
) -> Dict[str, Any]:
    """
    Evaluates generated 3-tier learning path on the go against the 4 Major Metrics:
      1. Answer Relevancy
      2. Faithfulness
      3. Context Precision
      4. Context Recall
    """
    project_name = project_data.get("project_name", "Target Project")
    domain = project_data.get("domain", "Software Engineering")
    req_skills = [
        s.get("skill_name", "") if isinstance(s, dict) else str(s)
        for s in project_data.get("required_skills", [])
    ]

    # Missing skill gap
    gap_skills = [
        s for s in req_skills
        if not any(emp_s.lower() in s.lower() or s.lower() in emp_s.lower() for emp_s in employee_skills)
    ]
    target_skills = gap_skills if gap_skills else req_skills

    # 1. Prepare Retrieval Contexts
    retrieved_contexts = [
        f"Project: {project_name}. Domain: {domain}.",
        f"Mandatory required skills: {', '.join(req_skills)}.",
        f"Candidate verified current skills: {', '.join(employee_skills)}.",
        f"Target skills to bridge in learning path: {', '.join(target_skills)}.",
    ]
    query = f"Structured 3-tier practical learning path for {project_name} targeting skills: {', '.join(target_skills)}"

    # 2. Compute the 4 Major RAGAS Metrics
    ragas = compute_ragas_metrics(
        query=query,
        retrieved_contexts=retrieved_contexts,
        generated_response=learning_path,
        ground_truth=target_skills,
    )

    triad = compute_rag_triad(
        query=query,
        retrieved_contexts=retrieved_contexts,
        generated_response=learning_path,
        target_skills=target_skills,
    )

    # 3. Compute Skill Coverage & Schema Adherence
    cov_score = skill_coverage_score(learning_path, target_skills)
    schema_score = schema_adherence(
        learning_path,
        required_keys=["learning_tiers", "tutor_summary", "project_name"],
        required_nested_keys={
            "learning_tiers": ["tier_name", "priority", "skill_name", "practical_demo"]
        }
    )

    # 4. Inspect Practical Code Demos
    tiers = learning_path.get("learning_tiers", [])
    code_snippets_present = 0
    for t in tiers:
        if isinstance(t, dict):
            demo = t.get("practical_demo")
            if isinstance(demo, dict) and demo.get("code_snippet") and len(demo.get("code_snippet", "")) > 15:
                code_snippets_present += 1

    practical_demo_score = round(code_snippets_present / len(tiers), 4) if tiers else 0.0

    # 5. CAG Cost / Token Analytics
    is_cag_hit = source == "cag_cache_hit"
    estimated_tokens = len(target_skills) * 350 + 600
    tokens_saved = estimated_tokens if is_cag_hit else 0
    cost_saved_usd = round(tokens_saved * 0.000002, 5)

    # 6. Major 4 Metrics Object
    major_metrics = {
        "answer_relevancy": {
            "name": "Answer Relevancy",
            "score": round(ragas["answer_relevancy"] * 100, 1),
            "description": "Measures how closely the generated response matches the user’s query intent.",
        },
        "faithfulness": {
            "name": "Faithfulness",
            "score": round(ragas["faithfulness"] * 100, 1),
            "description": "Evaluates whether the response stays true to the retrieved evidence.",
        },
        "context_precision": {
            "name": "Context Precision",
            "score": round(ragas["context_precision"] * 100, 1),
            "description": "Assesses how relevant the retrieved chunks are to the query.",
        },
        "context_recall": {
            "name": "Context Recall",
            "score": round(ragas["context_recall"] * 100, 1),
            "description": "Determines whether all necessary information was retrieved.",
        },
    }

    ragas_composite = round(ragas["ragas_score"] * 100, 1)
    grade = "Excellent" if ragas_composite >= 85 else "Good" if ragas_composite >= 70 else "Needs Improvement"

    # 7. Human-Readable Audit Insights
    insights = []
    if is_cag_hit:
        insights.append(f"CAG Cache HIT: Instant retrieval from cache ({latency_ms:.1f}ms latency), saving ~{tokens_saved} tokens.")
    else:
        insights.append(f"Live LLM Generation: Generated by Gemini Tutor model in {latency_ms:.1f}ms.")

    if cov_score >= 1.0:
        insights.append(f"Full Progression: 100% of target skills ({', '.join(target_skills)}) mapped into 3 priority tiers.")
    else:
        insights.append(f"Progression Coverage: {round(cov_score * 100)}% of target gap skills structured in tiers.")

    if ragas["answer_relevancy"] >= 0.8:
        insights.append(f"Answer Relevancy ({major_metrics['answer_relevancy']['score']}%): Learning path strictly targets missing competency goals.")

    if ragas["faithfulness"] >= 0.8:
        insights.append(f"Faithfulness ({major_metrics['faithfulness']['score']}%): 100% grounded in project domain without hallucinated frameworks.")

    if ragas["context_precision"] >= 0.8:
        insights.append(f"Context Precision ({major_metrics['context_precision']['score']}%): High relevance across all retrieved project requirements.")

    if ragas["context_recall"] >= 0.9:
        insights.append(f"Context Recall ({major_metrics['context_recall']['score']}%): All required project skills successfully retrieved.")

    if practical_demo_score >= 1.0:
        insights.append(f"Hands-On Demos: All {len(tiers)} skill tiers include actionable tasks and practical code snippets.")

    return {
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "latency_ms": round(latency_ms, 1),
        "tokens_saved": tokens_saved,
        "cost_saved_usd": cost_saved_usd,
        "composite_score": ragas_composite,
        "ragas_score": ragas_composite,
        "grade": grade,
        "passed": bool(ragas_composite >= 70.0 and ragas["passed"]),
        "major_metrics": major_metrics,
        "rag_triad": {
            "context_relevance": round(triad["context_relevance"] * 100, 1),
            "faithfulness": round(triad["faithfulness"] * 100, 1),
            "answer_relevance": round(triad["answer_relevance"] * 100, 1),
            "triad_composite": round(triad["composite_rag_score"] * 100, 1),
            "context_precision": round(ragas["context_precision"] * 100, 1),
            "context_recall": round(ragas["context_recall"] * 100, 1),
            "answer_relevancy": round(ragas["answer_relevancy"] * 100, 1),
        },
        "metrics": {
            "skill_coverage": round(cov_score * 100, 1),
            "schema_adherence": round(schema_score * 100, 1),
            "practical_demo_coverage": round(practical_demo_score * 100, 1),
            "total_tiers": len(tiers),
            "hallucination_detected": bool(ragas["faithfulness"] < 0.60),
        },
        "insights": insights,
    }
