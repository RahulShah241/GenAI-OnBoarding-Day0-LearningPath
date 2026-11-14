"""
routers/matching.py
───────────────────
Project matching, skill gap analysis, course recommendations, and AI tutor learning paths.
"""

from __future__ import annotations

import logging
import time
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status

from auth.dependencies import get_current_user, require_roles
from database import (
    get_all_employees,
    get_profile,
    get_project_by_id,
)
from matching import calculate_match
from schemas import (
    SuggestedEmployee,
    TokenData,
)
from services.cag_cache import get_cag_cache
from services.course_recommender import get_course_recommendations
from services.learning_path import generate_learning_path
from services.realtime_evaluator import (
    evaluate_course_recommendations_realtime,
    evaluate_learning_path_realtime,
)

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Matching"])


@router.get(
    "/projects/{project_id}/suggested-employees",
    response_model=List[SuggestedEmployee],
    summary="Get ranked employee suggestions for a project",
)
def suggest_employees(
    project_id: str,
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> list[SuggestedEmployee]:
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    employees: list[dict] = get_all_employees()
    suggestions = [calculate_match(project, emp) for emp in employees]
    suggestions.sort(key=lambda x: x.match_percentage, reverse=True)
    return suggestions


@router.get(
    "/projects/{project_id}/recommended-courses",
    summary="Get LLM course recommendations for skill match gap",
)
def get_recommended_courses(
    project_id: str,
    missing_skills: Optional[str] = Query(None, description="Comma-separated list of missing skills gap"),
    current: TokenData = Depends(get_current_user),
) -> dict:
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    gap_skills: list[str] = []

    if missing_skills is not None:
        gap_skills = [s.strip() for s in missing_skills.split(",") if s.strip()]
    else:
        emp_skills: list[str] = getattr(current, "skills", []) or []
        prof = get_profile(current.employee_id)
        if prof and isinstance(prof.get("merged_skills"), list):
            emp_skills = prof["merged_skills"]

        req_skills = [
            s.get("skill_name", "")
            for s in project.get("required_skills", [])
            if isinstance(s, dict) and s.get("skill_name")
        ]
        for req in req_skills:
            matched = any(
                emp_s.lower() in req.lower() or req.lower() in emp_s.lower()
                for emp_s in emp_skills
            )
            if not matched:
                gap_skills.append(req)

    t_start = time.perf_counter()
    cag = get_cag_cache()
    cag_key_skills = sorted(s.strip().lower() for s in gap_skills if s.strip())
    is_cached = cag.get("course_recs", cag_key_skills) is not None

    courses = get_course_recommendations(gap_skills)
    latency_ms = (time.perf_counter() - t_start) * 1000.0
    source = "cag_cache_hit" if is_cached else "llm_generation"

    evaluation = evaluate_course_recommendations_realtime(
        project_data=project,
        gap_skills=gap_skills,
        courses=courses,
        source=source,
        latency_ms=latency_ms,
    )

    return {
        "project_id": project_id,
        "gap_skills": gap_skills,
        "recommended_courses": courses,
        "evaluation": evaluation,
    }


@router.get(
    "/projects/{project_id}/learning-path",
    summary="Get AI Professional Tutor learning path ordered by high-to-low priority with practical code demos",
)
def get_tutor_learning_path(
    project_id: str,
    current: TokenData = Depends(get_current_user),
) -> dict:
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    emp_skills: list[str] = getattr(current, "skills", []) or []
    prof = get_profile(current.employee_id)
    if prof and isinstance(prof.get("merged_skills"), list):
        emp_skills = prof["merged_skills"]

    t_start = time.perf_counter()
    path_data = generate_learning_path(project, emp_skills)
    latency_ms = (time.perf_counter() - t_start) * 1000.0
    path_data["project_id"] = project_id

    source = "cag_cache_hit" if path_data.get("cag_cached") else "llm_generation"

    evaluation = evaluate_learning_path_realtime(
        project_data=project,
        employee_skills=emp_skills,
        learning_path=path_data,
        source=source,
        latency_ms=latency_ms,
    )
    path_data["evaluation"] = evaluation
    return path_data
