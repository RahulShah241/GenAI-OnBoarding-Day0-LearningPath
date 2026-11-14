"""
rag_evaluation package
──────────────────────
Comprehensive RAG Evaluation Suite for TalentForge AI based on the 4 Major Metrics:
  • Answer Relevancy
  • Faithfulness
  • Context Precision
  • Context Recall
"""

from .metrics import (
    context_relevance,
    faithfulness,
    answer_relevance,
    answer_relevancy,
    context_precision,
    context_recall,
    skill_coverage_score,
    retrieval_metrics,
    schema_adherence,
    compute_rag_triad,
    compute_ragas_metrics,
)

__all__ = [
    "context_relevance",
    "faithfulness",
    "answer_relevance",
    "answer_relevancy",
    "context_precision",
    "context_recall",
    "skill_coverage_score",
    "retrieval_metrics",
    "schema_adherence",
    "compute_rag_triad",
    "compute_ragas_metrics",
]
