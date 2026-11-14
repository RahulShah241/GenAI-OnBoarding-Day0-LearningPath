"""
backend/routers package
───────────────────────
Domain-specific APIRouters for TalentForge AI.
"""

from .chatbot import router as chatbot_router
from .projects import router as projects_router
from .employees import router as employees_router
from .matching import router as matching_router
from .cag import router as cag_router

__all__ = [
    "chatbot_router",
    "projects_router",
    "employees_router",
    "matching_router",
    "cag_router",
]
