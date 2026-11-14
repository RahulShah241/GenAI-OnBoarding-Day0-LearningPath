"""
routers/projects.py
───────────────────
Project management endpoints (list, details, single view, create).
"""

from __future__ import annotations

import logging
import uuid
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from auth.dependencies import require_roles
from database import (
    get_all_projects,
    get_project_by_id,
    save_project,
)
from schemas import (
    ProjectCreate,
    ProjectDescription,
    TokenData,
)

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Projects"])


@router.get(
    "/projects",
    response_model=List[dict],
    summary="List all projects (lightweight summary)",
)
def get_projects(
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> list[dict]:
    projects: list[dict] = get_all_projects()
    return [
        {
            "project_id": p["project_id"],
            "project_name": p.get("project_name", ""),
            "domain": p.get("domain", ""),
            "business_unit": p.get("business_unit", ""),
            "project_type": p.get("project_type", ""),
            "current_status": (
                p.get("status", {}).get("current_status", "Open")
                if isinstance(p.get("status"), dict)
                else "Open"
            ),
            "deployment_stage": (
                p.get("status", {}).get("deployment_stage", "Planning")
                if isinstance(p.get("status"), dict)
                else "Planning"
            ),
        }
        for p in projects
    ]


@router.get(
    "/projects/details",
    summary="List all projects with full details",
)
def get_projects_description(
    _current: TokenData = Depends(require_roles("HR", "ADMIN", "EMPLOYEE")),
) -> list[dict]:
    return get_all_projects()


# Backwards compatibility alias for legacy typo endpoint
@router.get(
    "/projectsDescrition",
    summary="List all projects with full details (legacy alias)",
    include_in_schema=False,
)
def get_projects_description_legacy(
    current: TokenData = Depends(require_roles("HR", "ADMIN", "EMPLOYEE")),
) -> list[dict]:
    return get_projects_description(_current=current)


@router.get(
    "/projects/{project_id}",
    summary="Get full details for a single project",
)
def get_project(
    project_id: str,
    _current: TokenData = Depends(require_roles("HR", "ADMIN", "EMPLOYEE")),
) -> dict:
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return project


@router.post(
    "/projects",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new project",
)
def add_project(
    project: ProjectCreate,
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> dict:
    project_id = str(uuid.uuid4())
    new_project = ProjectDescription(project_id=project_id, **project.model_dump())
    save_project(new_project.model_dump())
    logger.info("Project created: %s (%s)", project_id, project.project_name)
    return {"message": "Project added successfully", "project_id": project_id}


# Backwards compatibility alias for singular POST /project
@router.post(
    "/project",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new project (legacy alias)",
    include_in_schema=False,
)
def add_project_legacy(
    project: ProjectCreate,
    current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> dict:
    return add_project(project=project, _current=current)
