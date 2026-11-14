"""
backend/tests/conftest.py
─────────────────────────
Pytest configuration for backend test suite.
Ensures backend package root is added to sys.path.
"""

import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
