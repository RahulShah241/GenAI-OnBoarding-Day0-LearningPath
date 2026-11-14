"""
rag_evaluation/test_realtime_evaluator.py
─────────────────────────────────────────
Test suite for live, on-the-go RAG and CAG evaluation engine in TalentForge AI.

Tests:
  1. Unit tests for RAG metrics (Answer Relevancy, Faithfulness, Context Precision, Context Recall, Schema Adherence).
  2. Live evaluation for Course Recommendations (RAGAS metrics, CAG cache savings, insights).
  3. Live evaluation for AI Learning Path (3-tier progression, practical demos, latency).
  4. Integration tests for live FastAPI endpoints returning real-time evaluation payloads on the go.
"""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from rag_evaluation.metrics import (
    answer_relevance,
    answer_relevancy,
    compute_rag_triad,
    compute_ragas_metrics,
    context_precision,
    context_recall,
    context_relevance,
    faithfulness,
    retrieval_metrics,
    schema_adherence,
    skill_coverage_score,
)
from backend.services.realtime_evaluator import (
    evaluate_course_recommendations_realtime,
    evaluate_learning_path_realtime,
)


class TestRAGMetrics(unittest.TestCase):
    """Unit tests for individual RAG evaluation metrics."""

    def test_context_relevance_high(self):
        query = "React Node.js Python GenAI required skills for AI Talent Matching Platform"
        contexts = [
            "Project P001: AI Talent Matching Platform. Required skills: React, Node.js, Python, GenAI.",
            "Employee profile: Backend Developer with Java experience.",
        ]
        score = context_relevance(query, contexts)
        self.assertGreaterEqual(score, 0.70)

    def test_context_relevance_empty_or_low(self):
        query = "Kubernetes Docker AWS Terraform cloud deployment"
        contexts = [
            "Cooking recipes for homemade sourdough bread and pasta.",
        ]
        score = context_relevance(query, contexts)
        self.assertLess(score, 0.20)

    def test_faithfulness_grounded_vs_hallucinated(self):
        contexts = [
            "Project P001 requires React, Node.js, and Python FastAPI for building microservices.",
        ]
        grounded_resp = {
            "summary": "We will learn Python FastAPI and React for the microservices project.",
        }
        hallucinated_resp = {
            "summary": "We will write embedded z/OS Cobol and Fortran assembly routines.",
        }

        score_grounded = faithfulness(grounded_resp, contexts)
        score_hallucinated = faithfulness(hallucinated_resp, contexts)

        self.assertGreater(score_grounded, 0.50)
        self.assertLess(score_hallucinated, 0.25)
        self.assertGreater(score_grounded, score_hallucinated)

    def test_answer_relevance_with_target_skills(self):
        query = "Recommend courses to learn React and GenAI"
        resp_good = "Here is a React tutorial and a GenAI LangChain workshop."
        resp_bad = "Let's talk about accounting and budget management."

        score_good = answer_relevance(query, resp_good, target_skills=["React", "GenAI"])
        score_bad = answer_relevance(query, resp_bad, target_skills=["React", "GenAI"])

        self.assertGreater(score_good, 0.70)
        self.assertLess(score_bad, 0.30)

    def test_skill_coverage_score(self):
        generated = [
            {"skill": "React", "title": "React 18 Basics"},
            {"skill": "Python", "title": "FastAPI Masterclass"},
        ]
        target_gaps = ["React", "Python", "Docker"]
        cov = skill_coverage_score(generated, target_gaps)
        self.assertAlmostEqual(cov, 2 / 3, places=2)

        cov_full = skill_coverage_score(generated, ["React", "Python"])
        self.assertEqual(cov_full, 1.0)

    def test_retrieval_metrics_ir(self):
        retrieved = ["E003", "E001", "E002", "E004"]
        ground_truth = ["E003", "E004"]

        metrics = retrieval_metrics(retrieved, ground_truth, k=2)
        self.assertEqual(metrics["precision_at_k"], 0.5)
        self.assertEqual(metrics["recall_at_k"], 0.5)
        self.assertEqual(metrics["hit_rate_at_k"], 1.0)
        self.assertEqual(metrics["mrr"], 1.0)

    def test_schema_adherence_valid_and_invalid(self):
        valid_obj = {
            "project_name": "P001",
            "learning_tiers": [
                {
                    "tier_name": "Tier 1",
                    "skill_name": "Python",
                    "priority": "High",
                    "practical_demo": {"title": "Demo"},
                }
            ],
        }
        invalid_obj = {"wrong_key": 123}

        score_valid = schema_adherence(
            valid_obj,
            required_keys=["project_name", "learning_tiers"],
            required_nested_keys={"learning_tiers": ["tier_name", "skill_name", "priority", "practical_demo"]},
        )
        score_invalid = schema_adherence(
            invalid_obj,
            required_keys=["project_name", "learning_tiers"],
        )

        self.assertEqual(score_valid, 1.0)
        self.assertEqual(score_invalid, 0.0)


class TestRealtimeEvaluator(unittest.TestCase):
    """Verifies live on-the-fly RAG and CAG evaluation metrics."""

    def setUp(self):
        self.project_sample = {
            "project_id": "P001",
            "project_name": "AI Talent Matching Platform",
            "domain": "Artificial Intelligence",
            "required_skills": [
                {"skill_name": "FastAPI", "proficiency_level": "Expert"},
                {"skill_name": "Docker", "proficiency_level": "Intermediate"},
                {"skill_name": "Redis", "proficiency_level": "Advanced"},
                {"skill_name": "PostgreSQL", "proficiency_level": "Intermediate"},
            ],
        }
        self.gap_skills_sample = ["Docker", "Redis"]

        self.courses_sample = [
            {
                "skill": "Docker",
                "course_title": "Docker & Container Mastery for Microservices",
                "url": "https://www.udemy.com/course/docker-mastery",
                "platform": "Udemy",
            },
            {
                "skill": "Redis",
                "course_title": "Redis for High Performance Caching and Pub/Sub",
                "url": "https://university.redis.com",
                "platform": "Redis University",
            },
        ]

        self.learning_path_sample = {
            "api_available": True,
            "project_name": "AI Talent Matching Platform",
            "tutor_summary": "Comprehensive 3-tier roadmap mastering backend caching and containerization.",
            "learning_tiers": [
                {
                    "tier_name": "Tier 1: High Priority (Core Prerequisites)",
                    "priority": "High",
                    "skill_name": "Docker",
                    "required_frameworks": ["Docker Engine", "Docker Compose"],
                    "estimated_duration": "4-6 Hours",
                    "learning_objectives": ["Understand images and containers", "Write Dockerfiles"],
                    "practical_demo": {
                        "title": "Containerize a FastAPI Service",
                        "code_snippet": "FROM python:3.11-slim\nWORKDIR /app\nCOPY . .\nCMD ['uvicorn', 'main:app']",
                        "hands_on_task": "Build and run the Docker image locally.",
                    },
                },
                {
                    "tier_name": "Tier 2: Medium Priority (Caching Layer)",
                    "priority": "Medium",
                    "skill_name": "Redis",
                    "required_frameworks": ["redis-py", "redis-server"],
                    "estimated_duration": "3-5 Hours",
                    "learning_objectives": ["Key-value storage", "TTL configuration"],
                    "practical_demo": {
                        "title": "Redis Cache Integration",
                        "code_snippet": "import redis\nr = redis.Redis(host='localhost', port=6379)\nr.set('key', 'value', ex=3600)",
                        "hands_on_task": "Cache profile queries with 1-hour expiration.",
                    },
                },
            ],
        }

    def test_four_major_ragas_metrics(self):
        """Explicitly tests the 4 Major Metrics: Answer Relevancy, Faithfulness, Context Precision, Context Recall."""
        query = "Recommend courses for missing skill gaps: Docker, Redis for project AI Talent Matching Platform"
        contexts = [
            "Project: AI Talent Matching Platform. Domain: Artificial Intelligence.",
            "Required project skills: FastAPI, Docker, Redis, PostgreSQL.",
            "Target skill gaps to bridge: Docker, Redis.",
        ]
        ground_truth = ["Docker", "Redis"]

        # 1. Answer Relevancy: Matches user's query intent
        ans_rel = answer_relevancy(query, self.courses_sample, ground_truth)
        self.assertGreaterEqual(ans_rel, 0.70)

        # 2. Faithfulness: Stays true to retrieved evidence
        faith = faithfulness(self.courses_sample, contexts)
        self.assertGreaterEqual(faith, 0.70)

        # 3. Context Precision: Assesses relevance of retrieved chunks
        ctx_prec = context_precision(query, contexts, ground_truth)
        self.assertGreaterEqual(ctx_prec, 0.70)

        # 4. Context Recall: Determines whether all necessary information was retrieved
        ctx_rec = context_recall(ground_truth, contexts)
        self.assertEqual(ctx_rec, 1.0)

        ragas = compute_ragas_metrics(query, contexts, self.courses_sample, ground_truth)
        self.assertGreaterEqual(ragas["ragas_score"], 0.70)
        self.assertTrue(ragas["passed"])

    def test_evaluate_course_recommendations_live(self):
        """Tests live evaluation of course recommendations."""
        res = evaluate_course_recommendations_realtime(
            project_data=self.project_sample,
            gap_skills=self.gap_skills_sample,
            courses=self.courses_sample,
            source="llm_generation",
            latency_ms=1250.0,
        )

        self.assertIn("evaluated_at", res)
        self.assertEqual(res["source"], "llm_generation")
        self.assertGreaterEqual(res["composite_score"], 70.0)
        self.assertTrue(res["passed"])

        # Skill coverage
        metrics = res["metrics"]
        self.assertEqual(metrics["skill_coverage"], 100.0)
        self.assertIn("Docker", metrics["covered_skills"])
        self.assertIn("Redis", metrics["covered_skills"])
        self.assertEqual(len(metrics["uncovered_skills"]), 0)
        self.assertFalse(metrics["hallucination_detected"])

        # 4 Major Metrics verification
        self.assertIn("major_metrics", res)
        major = res["major_metrics"]
        self.assertIn("answer_relevancy", major)
        self.assertIn("faithfulness", major)
        self.assertIn("context_precision", major)
        self.assertIn("context_recall", major)

        self.assertGreaterEqual(major["answer_relevancy"]["score"], 70.0)
        self.assertGreaterEqual(major["faithfulness"]["score"], 70.0)
        self.assertGreaterEqual(major["context_precision"]["score"], 70.0)
        self.assertEqual(major["context_recall"]["score"], 100.0)

        # Insights
        self.assertGreaterEqual(len(res["insights"]), 2)

    def test_evaluate_course_recommendations_cag_hit(self):
        """Tests CAG cache hit evaluation (token and cost savings calculation)."""
        res = evaluate_course_recommendations_realtime(
            project_data=self.project_sample,
            gap_skills=self.gap_skills_sample,
            courses=self.courses_sample,
            source="cag_cache_hit",
            latency_ms=1.4,
        )

        self.assertEqual(res["source"], "cag_cache_hit")
        self.assertGreater(res["tokens_saved"], 0)
        self.assertGreater(res["cost_saved_usd"], 0.0)
        self.assertLess(res["latency_ms"], 10.0)
        self.assertTrue(any("CAG Cache HIT" in insight for insight in res["insights"]))

    def test_evaluate_learning_path_live(self):
        """Tests live evaluation of 3-tier learning path."""
        res = evaluate_learning_path_realtime(
            project_data=self.project_sample,
            employee_skills=["Python", "FastAPI"],
            learning_path=self.learning_path_sample,
            source="llm_generation",
            latency_ms=1850.0,
        )

        self.assertIn("evaluated_at", res)
        self.assertGreaterEqual(res["composite_score"], 70.0)
        self.assertTrue(res["passed"])

        # Check practical demos
        metrics = res["metrics"]
        self.assertEqual(metrics["practical_demo_coverage"], 100.0)
        self.assertEqual(metrics["total_tiers"], 2)
        self.assertFalse(metrics["hallucination_detected"])

        # Check insights
        insights_str = " ".join(res["insights"])
        self.assertIn("Hands-On Demos", insights_str)
        self.assertIn("Progression", insights_str)

    def test_evaluate_learning_path_cag_hit(self):
        """Tests CAG cache hit evaluation for learning path."""
        res = evaluate_learning_path_realtime(
            project_data=self.project_sample,
            employee_skills=["Python", "FastAPI"],
            learning_path=self.learning_path_sample,
            source="cag_cache_hit",
            latency_ms=2.1,
        )

        self.assertEqual(res["source"], "cag_cache_hit")
        self.assertGreater(res["tokens_saved"], 500)
        self.assertGreater(res["cost_saved_usd"], 0.0)


class TestRealtimeEvaluatorEndpoints(unittest.TestCase):
    """Verifies that FastAPI endpoints return the evaluation payload in responses."""

    @classmethod
    def setUpClass(cls):
        from fastapi.testclient import TestClient
        from backend.main import app
        from backend.database import init_db

        init_db()
        cls.client = TestClient(app)

        # Generate a valid JWT token directly for testing
        from backend.auth.security import create_access_token
        token = create_access_token({
            "sub": "rahul@aionboarding.com",
            "role": "EMPLOYEE",
            "employee_id": "E001",
        })
        cls.headers = {"Authorization": f"Bearer {token}"}

    def test_recommended_courses_endpoint_has_evaluation(self):
        """Ensures /projects/{project_id}/recommended-courses returns 'evaluation' payload."""
        if not self.headers:
            self.skipTest("Auth login failed")

        with patch("services.course_recommender.get_course_recommendations") as mock_courses:
            mock_courses.return_value = [
                {
                    "skill": "Docker",
                    "course_title": "Docker Complete Guide",
                    "url": "https://docker.com/guide",
                    "platform": "Docker Docs",
                }
            ]

            res = self.client.get(
                "/projects/P001/recommended-courses?missing_skills=Docker",
                headers=self.headers,
            )
            self.assertEqual(res.status_code, 200)
            data = res.json()
            self.assertIn("evaluation", data)
            eval_data = data["evaluation"]
            self.assertIn("composite_score", eval_data)
            self.assertIn("major_metrics", eval_data)
            self.assertIn("insights", eval_data)

    def test_learning_path_endpoint_has_evaluation(self):
        """Ensures /projects/{project_id}/learning-path returns 'evaluation' payload."""
        if not self.headers:
            self.skipTest("Auth login failed")

        with patch("services.learning_path.generate_learning_path") as mock_path:
            mock_path.return_value = {
                "api_available": True,
                "project_name": "AI Talent Matching Platform",
                "tutor_summary": "Tiered mastery roadmap.",
                "learning_tiers": [
                    {
                        "tier_name": "Tier 1: High Priority",
                        "priority": "High",
                        "skill_name": "Docker",
                        "required_frameworks": ["Docker"],
                        "estimated_duration": "4 Hours",
                        "learning_objectives": ["Containers basics"],
                        "practical_demo": {
                            "title": "Run Container",
                            "code_snippet": "docker run -d -p 80:80 nginx",
                            "hands_on_task": "Start a container",
                        },
                    }
                ],
            }

            res = self.client.get(
                "/projects/P001/learning-path",
                headers=self.headers,
            )
            self.assertEqual(res.status_code, 200)
            data = res.json()
            self.assertIn("evaluation", data)
            eval_data = data["evaluation"]
            self.assertIn("composite_score", eval_data)
            self.assertIn("major_metrics", eval_data)
            self.assertIn("insights", eval_data)


if __name__ == "__main__":
    unittest.main()
