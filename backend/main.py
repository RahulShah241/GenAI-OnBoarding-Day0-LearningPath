"""
main.py
───────
FastAPI application entry point for TalentForge AI.
Coordinates lifespan initialization, CORS security, and modular domain routers.
"""

from __future__ import annotations

import logging
import os
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load environment configuration (.env)
_BACKEND_ENV = Path(__file__).resolve().parent / ".env"
_ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"
if _BACKEND_ENV.exists():
    load_dotenv(_BACKEND_ENV, override=True)
elif _ROOT_ENV.exists():
    load_dotenv(_ROOT_ENV, override=True)
else:
    load_dotenv(override=True)

from auth.router import router as auth_router
from database import init_db
from routers import (
    cag_router,
    chatbot_router,
    employees_router,
    matching_router,
    projects_router,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle manager: initializes SQLite database and runs default seeding."""
    init_db()
    logger.info("TalentForge AI SQLite database initialised and ready.")
    yield


app = FastAPI(
    title="TalentForge AI - Employee–Project Matching Platform",
    description=(
        "AI-assisted HR platform for matching employees to projects with "
        "dual NLP + LLM answer scoring, CAG caching, and real-time evaluation."
    ),
    version="3.1.0",
    lifespan=lifespan,
)

# ── CORS Middleware ────────────────────────────────────────────────────────────
origins_env = os.getenv("ALLOWED_ORIGINS", "*")
if origins_env.strip() == "*":
    ALLOWED_ORIGINS = ["*"]
else:
    raw_list = origins_env.replace('"', '').replace("'", '').split(",")
    ALLOWED_ORIGINS = [o.strip() for o in raw_list if o.strip()]

if "*" not in ALLOWED_ORIGINS:
    for domain in [
        "http://localhost:8080",
        "http://localhost:8081",
        "https://talentforgeai.onrender.com",
        "https://genai-onboarding-day0-learningPath.onrender.com",
    ]:
        if domain not in ALLOWED_ORIGINS:
            ALLOWED_ORIGINS.append(domain)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register Modular Domain Routers ───────────────────────────────────────────
app.include_router(auth_router)
app.include_router(chatbot_router)
app.include_router(projects_router)
app.include_router(employees_router)
app.include_router(matching_router)
app.include_router(cag_router)


@app.get("/health", tags=["System"], summary="Health check endpoint")
def health_check() -> dict:
    return {"status": "ok", "service": "talentforge-backend", "version": "3.1.0"}
