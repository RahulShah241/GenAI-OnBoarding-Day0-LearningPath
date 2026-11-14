"""
routers/chatbot.py
──────────────────
Onboarding chatbot endpoints (topic response evaluation, progress resume, profile finalization).
"""

from __future__ import annotations

import logging
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from auth.dependencies import get_current_user, require_roles
from database import (
    get_all_profiles,
    get_chat_history,
    get_employee_by_email,
    get_employee_by_id,
    get_profile,
    save_chat_history,
    save_employee,
    save_profile,
)
from schemas import (
    TokenData,
    TopicResponseCreate,
)
from services.llm_scoring import llm_score
from services.nlp_scoring import SCORE_THRESHOLD, nlp_score
from services.profile_generator import generate_profile
from services.scoring_engine import combine_scores

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Chatbot"])


def _sync_skills_to_employee(employee_id: str, merged_skills: list[str]) -> None:
    """Update the skills array in SQLite employees table with NLP-extracted skills."""
    emp = get_employee_by_id(employee_id)
    if emp:
        existing = set(s.lower() for s in emp.get("skills", []))
        new_skills = [s for s in merged_skills if s.lower() not in existing]
        if new_skills:
            emp["skills"] = emp.get("skills", []) + new_skills
            save_employee(emp)


def _regenerate_and_save_profile(response_data: dict) -> dict:
    """Generate profile, save directly to SQLite, sync skills. Returns the profile dict."""
    employee_id = response_data.get("employee_id", "")
    base_emp = get_employee_by_id(employee_id)
    profile = generate_profile(response_data, base_employee=base_emp)

    # Save profile directly to SQLite
    save_profile(employee_id, profile)

    # Sync skills back to employee in SQLite
    merged = profile.get("merged_skills", [])
    if merged:
        _sync_skills_to_employee(employee_id, merged)

    logger.info(
        "Profile regenerated and saved in SQLite for %s (score=%.2f)",
        employee_id,
        profile.get("overall_score", 0.0),
    )
    return profile


@router.post(
    "/employee/topic-response",
    summary="Submit a chatbot answer and receive an evaluation score",
)
def save_topic_response(
    payload: TopicResponseCreate,
    _current: TokenData = Depends(get_current_user),
) -> dict:
    # Score the answer
    nlp_result = nlp_score(payload.answer, payload.topic)
    llm_result = llm_score(payload.topic, payload.question, payload.answer)
    scoring = combine_scores(nlp_result, llm_result)

    # ── Threshold gate ─────────────────────────────────────────────────────────
    if not nlp_result.get("threshold_passed", True):
        return {
            "message": "Answer did not meet the quality threshold. Please provide a more detailed response.",
            "topic": payload.topic,
            "final_score": scoring["final_score"],
            "feedback": llm_result.get("feedback", ""),
            "threshold_passed": False,
            "min_score_required": SCORE_THRESHOLD,
        }

    # ── Persist to SQLite ──────────────────────────────────────────────────────
    chat_data = get_chat_history(payload.employee_id)
    if not chat_data or not chat_data.get("responses"):
        chat_data = {
            "employee_id": payload.employee_id,
            "employee_email": payload.employee_email,
            "role": payload.role,
            "responses": [],
        }
    else:
        chat_data["employee_email"] = payload.employee_email
        chat_data["role"] = payload.role

    chat_data["responses"].append(
        {
            "topic": payload.topic,
            "question": payload.question,
            "answer": payload.answer,
            "score": scoring,
        }
    )

    save_chat_history(payload.employee_id, chat_data)

    # ── Regenerate profile in SQLite ───────────────────────────────────────────
    profile = _regenerate_and_save_profile(chat_data)

    return {
        "message": "Response saved & evaluated",
        "topic": payload.topic,
        "final_score": scoring["final_score"],
        "feedback": llm_result.get("feedback", ""),
        "threshold_passed": True,
        "profile_snapshot": {
            "overall_score": profile["overall_score"],
            "readiness": profile["readiness"],
            "extracted_skills": profile.get("extracted_skills", []),
        },
    }


@router.post(
    "/employee/finalize-profile",
    summary="Explicitly regenerate and store the employee profile",
)
def finalize_profile(
    payload: dict,
    current: TokenData = Depends(get_current_user),
) -> dict:
    employee_id = payload.get("employee_id", current.employee_id)

    if current.role == "EMPLOYEE" and current.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden",
        )

    base_emp = get_employee_by_id(employee_id)
    if not base_emp:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    chat_data = get_chat_history(employee_id)
    if not chat_data.get("responses"):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No chatbot responses found",
        )

    profile = _regenerate_and_save_profile(chat_data)
    return {"message": "Profile finalized", "profile": profile}


@router.get(
    "/employee/progress/{employee_id}",
    summary="Get chatbot resume state — completed topics, next topic, next question index",
)
def get_employee_progress(
    employee_id: str,
    current: TokenData = Depends(get_current_user),
) -> dict:
    if current.role == "EMPLOYEE" and current.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden",
        )

    base_emp = get_employee_by_id(employee_id)
    if not base_emp:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    chat_data = get_chat_history(employee_id)
    responses: list[dict] = chat_data.get("responses", [])

    answered_questions: dict[str, list[str]] = {}
    for r in responses:
        topic = r.get("topic", "")
        q = r.get("question", "")
        answered_questions.setdefault(topic, [])
        if q not in answered_questions[topic]:
            answered_questions[topic].append(q)

    profile_snapshot = None
    profile = get_profile(employee_id)
    if profile:
        profile_snapshot = {
            "overall_score": profile.get("overall_score", 0),
            "readiness": profile.get("readiness", "Needs Development"),
            "extracted_skills": profile.get("extracted_skills", []),
        }

    return {
        "has_progress": len(responses) > 0,
        "completed_topics": list(answered_questions.keys()),
        "answered_questions": answered_questions,
        "conversation_history": responses,
        "profile_snapshot": profile_snapshot,
    }


@router.get(
    "/employee/profile/{employee_id}",
    summary="Get the generated profile for an employee",
)
def get_employee_profile(
    employee_id: str,
    current: TokenData = Depends(get_current_user),
) -> dict:
    if current.role == "EMPLOYEE" and current.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden",
        )

    profile = get_profile(employee_id)
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found",
        )

    return profile


@router.get(
    "/hr/employee-profiles",
    summary="List all generated employee profiles (HR / ADMIN)",
    tags=["HR"],
)
def list_employee_profiles(
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> list[dict]:
    return get_all_profiles()


@router.get(
    "/employee/{email}",
    summary="Get chatbot response data by employee email",
)
def get_employee_data(
    email: str,
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> dict:
    emp = get_employee_by_email(email)
    emp_id = emp["employee_id"] if emp else email
    chat_data = get_chat_history(emp_id)
    if not chat_data.get("responses"):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee responses not found",
        )
    return chat_data
