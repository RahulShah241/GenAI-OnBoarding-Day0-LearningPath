"""
routers/employees.py
────────────────────
Employee management endpoints (list, get, add, update, chat history).
"""

from __future__ import annotations

import logging
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from auth.dependencies import get_current_user, require_roles
from auth.security import hash_password
from database import (
    get_all_employees,
    get_chat_history,
    get_employee_by_email,
    get_employee_by_id,
    get_profile,
    save_employee,
    save_profile,
)
from schemas import (
    EmployeePublic,
    EmployeeUpdate,
    TokenData,
)

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Employees"])


def _employee_to_public(emp: dict) -> dict:
    """Strip password field before returning employee data."""
    return {k: v for k, v in emp.items() if k != "password"}


@router.get(
    "/employees",
    response_model=List[EmployeePublic],
    summary="List all employees",
)
def get_employees(
    _current: TokenData = Depends(require_roles("HR", "ADMIN")),
) -> list[dict]:
    employees: list[dict] = get_all_employees()
    return [_employee_to_public(e) for e in employees]


@router.get(
    "/employees/{employee_id}",
    response_model=EmployeePublic,
    summary="Get a single employee by ID",
)
def get_employee_by_id_endpoint(
    employee_id: str,
    current_user: TokenData = Depends(get_current_user),
) -> dict:
    if current_user.role == "EMPLOYEE" and current_user.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Employees may only view their own record",
        )
    emp = get_employee_by_id(employee_id)
    if not emp:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )
    return _employee_to_public(emp)


@router.get(
    "/employees/chatdata/{employee_id}",
    summary="Get chatbot response data by employee_id",
)
def get_employee_chat_data(
    employee_id: str,
    current_user: TokenData = Depends(get_current_user),
) -> dict:
    if current_user.role == "EMPLOYEE" and current_user.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Employees may only view their own chatbot data",
        )
    chat_data = get_chat_history(employee_id)
    if not chat_data.get("responses"):
        base_emp = get_employee_by_id(employee_id)
        if base_emp and base_emp.get("email"):
            chat_data = get_chat_history(base_emp["email"])
    if not chat_data.get("responses"):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat data not found",
        )
    return chat_data


@router.post(
    "/employees",
    response_model=EmployeePublic,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new employee record (ADMIN only)",
)
def add_employee(
    employee: dict,
    _current: TokenData = Depends(require_roles("ADMIN")),
) -> dict:
    emp_id = employee.get("employee_id")
    if not emp_id or get_employee_by_id(emp_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Employee ID already exists",
        )
    if employee.get("email") and get_employee_by_email(employee["email"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    if employee.get("password"):
        pwd = employee["password"]
        if not (pwd.startswith("$2b$") or pwd.startswith("$2a$")):
            employee["password"] = hash_password(pwd)
    save_employee(employee)
    logger.info("Employee added via /employees: %s", emp_id)
    return _employee_to_public(employee)


@router.put(
    "/employees/{employee_id}",
    response_model=EmployeePublic,
    summary="Update employee details (ADMIN only)",
)
def update_employee(
    employee_id: str,
    payload: EmployeeUpdate,
    _current: TokenData = Depends(require_roles("ADMIN")),
) -> dict:
    emp = get_employee_by_id(employee_id)
    if emp is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    if payload.email and payload.email.lower() != emp["email"].lower():
        existing_emp = get_employee_by_email(payload.email)
        if existing_emp and existing_emp["employee_id"] != employee_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email '{payload.email}' is already registered to another user",
            )

    if payload.name is not None:
        emp["name"] = payload.name
    if payload.email is not None:
        emp["email"] = payload.email
    if payload.role is not None:
        emp["role"] = payload.role
    if payload.skills is not None:
        emp["skills"] = payload.skills
    if payload.experience is not None:
        emp["experience"] = payload.experience
    if payload.status is not None:
        emp["status"] = payload.status
    if payload.designation is not None:
        emp["designation"] = payload.designation
    if payload.department is not None:
        emp["department"] = payload.department
    if payload.password and payload.password.strip():
        emp["password"] = hash_password(payload.password)

    save_employee(emp)
    logger.info("Updated employee %s", employee_id)

    prof = get_profile(employee_id)
    if prof:
        if payload.name is not None:
            prof["name"] = payload.name
        if payload.email is not None:
            prof["email"] = payload.email
        save_profile(employee_id, prof)

    return _employee_to_public(emp)
