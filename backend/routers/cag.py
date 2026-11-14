"""
routers/cag.py
──────────────
Cache-Augmented Generation (CAG) cache analytics and invalidation endpoints.
"""

from __future__ import annotations

import logging

from fastapi import APIRouter

from services.cag_cache import get_cag_cache

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/cag", tags=["CAG Optimization"])


@router.get(
    "/stats",
    summary="Get real-time Cache-Augmented Generation (CAG) cost and token reduction metrics",
)
def get_cag_metrics() -> dict:
    return get_cag_cache().get_stats()


@router.post(
    "/clear",
    summary="Clear CAG cached generations",
)
def clear_cag_cache() -> dict:
    cag = get_cag_cache()
    cleared = cag.invalidate("learning_path") + cag.invalidate("course_recs")
    return {
        "status": "success",
        "message": "CAG cache successfully cleared",
        "cleared_items": cleared,
    }
