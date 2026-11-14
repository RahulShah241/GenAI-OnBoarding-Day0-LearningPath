"""
services/course_recommender.py
───────────────────────────────
LLM-based skill course recommendation service.
Dynamically fetches famous online learning courses, YouTube playlists, and platform resources
for skill match gaps using google-genai SDK or direct REST API, with full Free/Paid tagging.
"""

from __future__ import annotations

import json
import logging
import os
from pathlib import Path
from typing import List, Dict, Any
import requests
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Quiet verbose third-party loggers
logging.getLogger("google_genai").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)

try:
    from google import genai
    from google.genai import types
    HAS_GENAI_SDK = True
except ImportError:
    HAS_GENAI_SDK = False


# ══════════════════════════════════════════════════════════════════════════════
# CURATED FAMOUS ONLINE COURSES & YOUTUBE PLAYLISTS LIBRARY
# ══════════════════════════════════════════════════════════════════════════════
FAMOUS_COURSES_DB: Dict[str, List[Dict[str, Any]]] = {
    "python": [
        {
            "course_title": "Python for Everybody (Complete Specialization)",
            "platform": "Coursera",
            "pricing": "Free / Freemium",
            "type": "Specialization",
            "url": "https://www.coursera.org/specializations/python",
            "description": "Dr. Chuck's world-famous University of Michigan Python specialization covering data structures, web scraping, and database access.",
        },
        {
            "course_title": "Python Programming Full Course for Beginners",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
            "description": "Programming with Mosh's comprehensive 6-hour Python foundational tutorial playlist with over 40M+ views.",
        },
        {
            "course_title": "Core Python & OOP Deep Dive",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhCoUxCVCkwxVV",
            "description": "Corey Schafer's definitive YouTube playlist on Python decorators, generators, OOP, and advanced concepts.",
        },
    ],
    "fastapi": [
        {
            "course_title": "FastAPI Full Course - Build Modern Python APIs",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=0sOvCWFmrtA",
            "description": "freeCodeCamp's 19-hour comprehensive course by Sanjeev Thiyagarajan covering FastAPI, PostgreSQL, and Docker.",
        },
        {
            "course_title": "Complete FastAPI Masterclass from Scratch",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/topic/fastapi/",
            "description": "Comprehensive practical course covering asynchronous endpoints, Pydantic v2 schemas, and JWT authentication.",
        },
    ],
    "react": [
        {
            "course_title": "React 19 & Next.js - The Complete Guide",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/react-the-complete-guide-incl-redux/",
            "description": "Maximilian Schwarzmüller's best-selling 50+ hour React course with hooks, Redux Toolkit, and Server Components.",
        },
        {
            "course_title": "React Course 2024 - Beginner to Advanced",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=bMknfKXIFA8",
            "description": "freeCodeCamp & Bob Ziroll's interactive 12-hour modern React tutorial playlist.",
        },
        {
            "course_title": "React Hooks & State Management Tutorials",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/playlist?list=PLC3y8-rFHvwisvxhZ135nSlfQDZZGuDxO",
            "description": "Codevolution's full playlist mastering every React hook with step-by-step practical examples.",
        },
    ],
    "typescript": [
        {
            "course_title": "Understanding TypeScript - 2024 Edition",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/understanding-typescript/",
            "description": "In-depth guide to TypeScript compiler, generics, decorators, and modern enterprise TypeScript architecture.",
        },
        {
            "course_title": "TypeScript Tutorial Playlist for Beginners",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/playlist?list=PL4cUxeGkcC9gUgr39Q_yD6v-bSyMwKPUI",
            "description": "The Net Ninja's concise, high-rated 21-part TypeScript playlist covering types, interfaces, and DOM integration.",
        },
    ],
    "machine learning": [
        {
            "course_title": "Machine Learning Specialization",
            "platform": "Coursera",
            "pricing": "Paid",
            "type": "Specialization",
            "url": "https://www.coursera.org/specializations/machine-learning-introduction",
            "description": "Stanford University & Andrew Ng's world-famous 3-course foundational machine learning program.",
        },
        {
            "course_title": "Neural Networks & Deep Learning Playlist",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
            "description": "3Blue1Brown's visually stunning, intuitive breakdown of backpropagation, gradient descent, and transformers.",
        },
        {
            "course_title": "Practical Deep Learning for Coders",
            "platform": "fast.ai",
            "pricing": "Free",
            "type": "Full Video Course",
            "url": "https://course.fast.ai/",
            "description": "Jeremy Howard's famous top-down deep learning course teaching PyTorch, computer vision, and NLP.",
        },
    ],
    "docker": [
        {
            "course_title": "Docker & Kubernetes: The Complete Guide",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/docker-and-kubernetes-the-complete-guide/",
            "description": "Stephen Grider's top-rated container masterclass from multi-container apps to Kubernetes production clusters.",
        },
        {
            "course_title": "Docker Tutorial for Beginners Full Course",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=3c-iBn73dDE",
            "description": "TechWorld with Nana's 3-hour hands-on Docker masterclass with containerization, images, and docker-compose.",
        },
    ],
    "kubernetes": [
        {
            "course_title": "Certified Kubernetes Administrator (CKA) with Practice Tests",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/certified-kubernetes-administrator-with-practice-tests/",
            "description": "Mumshad Mannambeth / KodeKloud's gold-standard hands-on training for Kubernetes operations and pods.",
        },
        {
            "course_title": "Kubernetes Course for Beginners",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=X48VuDVv0do",
            "description": "freeCodeCamp & Nana Janashia's 4-hour comprehensive Kubernetes course covering deployments, services, and ingresses.",
        },
    ],
    "langchain": [
        {
            "course_title": "LangChain for LLM Application Development",
            "platform": "DeepLearning.AI",
            "pricing": "Free",
            "type": "Interactive Tutorial",
            "url": "https://www.deeplearning.ai/short-courses/langchain-for-llm-application-development/",
            "description": "Harrison Chase & Andrew Ng's official short course on prompt templates, chains, output parsers, and memory.",
        },
        {
            "course_title": "Complete LangChain & Generative AI Playlist",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/playlist?list=PLZoTAELRMXVORE4VDCg1h34u4Xbkyttls",
            "description": "Krish Naik's extensive step-by-step YouTube playlist building real-world RAG agents, FAISS vector stores, and CAG apps.",
        },
    ],
    "sql": [
        {
            "course_title": "SQL Tutorial - Full Database Course for Beginners",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
            "description": "freeCodeCamp's famous 4-hour complete course by Mike Dane covering schema design, queries, and joins.",
        },
        {
            "course_title": "The Complete SQL Bootcamp: Go from Zero to Hero",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/the-complete-sql-bootcamp/",
            "description": "Jose Portilla's best-selling PostgreSQL and SQL analytics course covering aggregation, subqueries, and window functions.",
        },
    ],
    "aws": [
        {
            "course_title": "Ultimate AWS Certified Solutions Architect Associate",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/aws-certified-solutions-architect-associate-saa-c03/",
            "description": "Stephane Maarek's industry-standard 27-hour preparation course for AWS architectures, IAM, EC2, and S3.",
        },
        {
            "course_title": "AWS Certified Cloud Practitioner Certification Course",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=SOTamWNgDKc",
            "description": "freeCodeCamp's 14-hour full training course by Andrew Brown covering cloud fundamentals and AWS services.",
        },
    ],
    "node": [
        {
            "course_title": "Node.js, Express, MongoDB & More: The Complete Bootcamp",
            "platform": "Udemy",
            "pricing": "Paid",
            "type": "Full Video Course",
            "url": "https://www.udemy.com/course/nodejs-express-mongodb-bootcamp/",
            "description": "Jonas Schmedtmann's comprehensive masterclass on asynchronous JavaScript, REST APIs, and authentication.",
        },
        {
            "course_title": "Node.js and Express.js - Full Course",
            "platform": "YouTube",
            "pricing": "Free",
            "type": "YouTube Playlist",
            "url": "https://www.youtube.com/watch?v=Oe421EPjeBE",
            "description": "freeCodeCamp & John Smilga's 8-hour hands-on backend tutorial building production Express servers.",
        },
    ],
}


def _get_api_key() -> str:
    """Load valid Gemini API key from backend/.env or root .env with override=True."""
    backend_env = Path(__file__).resolve().parent.parent / ".env"
    root_env = Path(__file__).resolve().parent.parent.parent / ".env"
    if backend_env.exists():
        load_dotenv(backend_env, override=True)
    elif root_env.exists():
        load_dotenv(root_env, override=True)
    else:
        load_dotenv(override=True)

    return (os.getenv("GEMINI_API_KEY") or os.getenv("LLM_API_KEY") or "").strip()


def _get_curated_matches(gap_skills: list[str]) -> list[dict]:
    """Finds curated famous online courses and YouTube playlists from our verified library."""
    results = []
    seen_urls = set()

    for skill in gap_skills:
        s_clean = skill.strip()
        s_lower = s_clean.lower()
        matched = False

        for key, course_list in FAMOUS_COURSES_DB.items():
            if key in s_lower or s_lower in key:
                for c in course_list:
                    if c["url"] not in seen_urls:
                        item = dict(c)
                        item["skill"] = s_clean
                        results.append(item)
                        seen_urls.add(c["url"])
                matched = True
                break

        if not matched:
            # High-reputation fallbacks with YouTube & Free/Paid tagging
            query_encoded = s_clean.replace(" ", "+")
            results.append({
                "skill": s_clean,
                "course_title": f"Mastering {s_clean} - Complete Industry Guide",
                "platform": "Coursera",
                "pricing": "Free / Freemium",
                "type": "Specialization",
                "url": f"https://www.coursera.org/search?query={query_encoded}",
                "description": f"Comprehensive university and industry specialization covering modern {s_clean} fundamentals and real-world architectures.",
            })
            results.append({
                "skill": s_clean,
                "course_title": f"{s_clean} Full Course & Playlist for Developers",
                "platform": "YouTube",
                "pricing": "Free",
                "type": "YouTube Playlist",
                "url": f"https://www.youtube.com/results?search_query={query_encoded}+course+playlist",
                "description": f"Curated YouTube video playlist and step-by-step practical coding projects for {s_clean}.",
            })

    return results


def get_course_recommendations(gap_skills: list[str]) -> list[dict]:
    """
    Fetches online learning course recommendations via Gemini LLM API with high-priority famous courses,
    YouTube playlists, and explicit Free/Paid tags for the specified skill match gap.
    Gracefully falls back to the curated famous courses library if the API key is not registered or rate-limited.
    """
    if not gap_skills:
        return []

    # ── CAG: Cache-Augmented Generation Check ─────────────────────────────────
    from services.cag_cache import get_cag_cache
    cag = get_cag_cache()
    cag_key_skills = sorted(s.strip().lower() for s in gap_skills if s.strip())

    cached_courses = cag.get("course_recs", cag_key_skills)
    if cached_courses and isinstance(cached_courses, list) and len(cached_courses) > 0:
        logger.info("CAG Cache HIT: Reusing cached courses for %s (0 LLM cost)", cag_key_skills)
        return cached_courses

    api_key = _get_api_key()
    if not api_key:
        logger.info("No Gemini API key registered. Using curated famous courses catalog.")
        curated = _get_curated_matches(gap_skills)
        cag.set("course_recs", cag_key_skills, curated, ttl_seconds=86400)
        return curated

    skills_str = ", ".join(gap_skills)
    prompt = (
        f"You are an expert technical career coach. An employee has a skill gap in: {skills_str}.\n"
        "Recommend famous, reputable online courses and YouTube playlists available on the internet to bridge this gap.\n"
        "Requirements:\n"
        "1. Prioritize famous YouTube playlists (freeCodeCamp, Traversy Media, Programming with Mosh, etc.) and top platforms (Coursera, Udemy, edX, DeepLearning.AI).\n"
        "2. Include BOTH Free options (especially YouTube playlists) and Paid options.\n"
        "3. Return ONLY a valid JSON array of objects with exact keys:\n"
        "   - 'skill': Skill name\n"
        "   - 'course_title': Official, famous course or playlist title\n"
        "   - 'platform': 'YouTube', 'Coursera', 'Udemy', 'freeCodeCamp', 'edX', etc.\n"
        "   - 'pricing': 'Free' or 'Paid' (or 'Free / Freemium')\n"
        "   - 'type': 'YouTube Playlist', 'Full Video Course', 'Specialization', or 'Interactive Tutorial'\n"
        "   - 'url': Direct, working web link to the course or YouTube playlist\n"
        "   - 'description': Brief 1-2 sentence description explaining why this famous course is ideal for this skill.\n"
        "Do NOT include markdown formatting or commentary outside the JSON array."
    )

    models_to_try = ["gemini-3-flash-preview", "gemini-3.5-flash", "gemini-3.7-flash", "gemini-3.8-flash"]

    # Approach 1: Use google-genai SDK if available
    if HAS_GENAI_SDK:
        for m_name in models_to_try:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model=m_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.2,
                        response_mime_type="application/json"
                    )
                )
                raw = response.text
                if raw:
                    clean_raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
                    parsed = json.loads(clean_raw)
                    if isinstance(parsed, list) and len(parsed) > 0:
                        cag.set("course_recs", cag_key_skills, parsed, ttl_seconds=86400)
                        return parsed
            except Exception as exc:
                err_str = str(exc)
                if "400" in err_str or "INVALID_ARGUMENT" in err_str or "API key" in err_str:
                    logger.warning("Gemini API Key rejected (HTTP 400 Bad Request): %s", exc)
                    break
                logger.debug("SDK call error for %s: %s", m_name, exc)

    # Approach 2: HTTP REST API fallback
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json"
        }
    }

    for m_name in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m_name}:generateContent?key={api_key}"
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=12)
            if res.status_code == 200:
                data = res.json()
                raw = data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")
                if raw:
                    clean_raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
                    parsed = json.loads(clean_raw)
                    if isinstance(parsed, list) and len(parsed) > 0:
                        cag.set("course_recs", cag_key_skills, parsed, ttl_seconds=86400)
                        return parsed
            elif res.status_code == 400:
                logger.warning("Gemini REST API call rejected key (HTTP 400): %s", res.text[:150])
                break
        except Exception as exc:
            logger.debug("REST API error for %s: %s", m_name, exc)

    # Fallback to curated library
    curated = _get_curated_matches(gap_skills)
    cag.set("course_recs", cag_key_skills, curated, ttl_seconds=86400)
    return curated
