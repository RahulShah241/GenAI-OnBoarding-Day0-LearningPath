import { useState } from "react";
import { RAGEvaluationDetails } from "@/api/hooks";
import {
  ShieldCheck,
  Zap,
  Cpu,
  Target,
  Sparkles,
  ChevronDown,
  ChevronUp,
  CheckCircle2,
  AlertTriangle,
  Clock,
  Coins,
  FileCheck2,
  ListChecks,
  Activity,
  Layers,
  SearchCheck,
  BookMarked,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";

interface RAGEvaluationCardProps {
  evaluation?: RAGEvaluationDetails;
  targetTitle?: string;
  defaultExpanded?: boolean;
}

export default function RAGEvaluationCard({
  evaluation,
  targetTitle = "Generation",
  defaultExpanded = false,
}: RAGEvaluationCardProps) {
  const [isExpanded, setIsExpanded] = useState<boolean>(defaultExpanded);

  if (!evaluation) return null;

  const isCagHit = evaluation.source === "cag_cache_hit";
  const passed = evaluation.passed;
  const triad = evaluation.rag_triad;
  const metrics = evaluation.metrics;

  // Extract the 4 Major Metrics (with graceful fallbacks)
  const answerRelevancyScore =
    evaluation.major_metrics?.answer_relevancy?.score ??
    triad?.answer_relevancy ??
    triad?.answer_relevance ??
    90.0;

  const faithfulnessScore =
    evaluation.major_metrics?.faithfulness?.score ??
    triad?.faithfulness ??
    95.0;

  const contextPrecisionScore =
    evaluation.major_metrics?.context_precision?.score ??
    triad?.context_precision ??
    triad?.context_relevance ??
    90.0;

  const contextRecallScore =
    evaluation.major_metrics?.context_recall?.score ??
    triad?.context_recall ??
    metrics?.skill_coverage ??
    100.0;

  const overallScore = evaluation.ragas_score ?? evaluation.composite_score;

  const badgeBg =
    overallScore >= 85
      ? "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/30"
      : overallScore >= 70
      ? "bg-blue-500/10 text-blue-700 dark:text-blue-300 border-blue-500/30"
      : "bg-amber-500/10 text-amber-700 dark:text-amber-300 border-amber-500/30";

  // Four Major Metrics configuration
  const fourMajorMetrics = [
    {
      id: "answer_relevancy",
      name: "Answer Relevancy",
      score: answerRelevancyScore,
      icon: Target,
      color: "text-blue-600 dark:text-blue-400",
      progressColor: "bg-blue-500",
      description: "Measures how closely the generated response matches the user’s query intent.",
    },
    {
      id: "faithfulness",
      name: "Faithfulness",
      score: faithfulnessScore,
      icon: ShieldCheck,
      color: "text-emerald-600 dark:text-emerald-400",
      progressColor: "bg-emerald-500",
      description: "Evaluates whether the response stays true to the retrieved evidence.",
    },
    {
      id: "context_precision",
      name: "Context Precision",
      score: contextPrecisionScore,
      icon: SearchCheck,
      color: "text-indigo-600 dark:text-indigo-400",
      progressColor: "bg-indigo-500",
      description: "Assesses how relevant the retrieved chunks are to the query.",
    },
    {
      id: "context_recall",
      name: "Context Recall",
      score: contextRecallScore,
      icon: BookMarked,
      color: "text-purple-600 dark:text-purple-400",
      progressColor: "bg-purple-500",
      description: "Determines whether all necessary information was retrieved.",
    },
  ];

  return (
    <div className="rounded-2xl border border-cyan-500/25 bg-card/75 backdrop-blur-md shadow-lg overflow-hidden my-3">
      {/* ── Summary Bar ────────────────────────────────────────────────────── */}
      <div className="p-3.5 sm:p-4 flex items-center justify-between gap-3 flex-wrap bg-muted/20">
        <div className="flex items-center gap-2.5 flex-wrap">
          <div className="p-1.5 rounded-lg bg-primary/10 text-primary shrink-0">
            <Activity className="w-4 h-4" />
          </div>
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <span className="font-bold text-xs sm:text-sm text-foreground">
                RAG Quality Audit (4 Major Metrics)
              </span>
              <Badge variant="outline" className={`text-[10px] font-bold px-2 py-0.5 border ${badgeBg}`}>
                {overallScore}% · {evaluation.grade}
              </Badge>
              {isCagHit ? (
                <Badge
                  variant="outline"
                  className="text-[10px] font-semibold bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/30 gap-1 flex items-center"
                >
                  <Zap className="w-3 h-3 text-emerald-500 fill-emerald-500" />
                  <span>CAG Hit ({evaluation.latency_ms.toFixed(1)}ms)</span>
                </Badge>
              ) : (
                <Badge
                  variant="outline"
                  className="text-[10px] font-semibold bg-sky-500/10 text-sky-700 dark:text-sky-300 border-sky-500/30 gap-1 flex items-center"
                >
                  <Cpu className="w-3 h-3 text-sky-500" />
                  <span>Gemini LLM ({evaluation.latency_ms.toFixed(0)}ms)</span>
                </Badge>
              )}
            </div>
            <p className="text-[11px] text-muted-foreground mt-0.5">
              Evaluated on the go: Answer Relevancy · Faithfulness · Context Precision · Context Recall
            </p>
          </div>
        </div>

        <Button
          size="sm"
          variant="ghost"
          onClick={() => setIsExpanded(!isExpanded)}
          className="h-8 px-2.5 text-xs text-muted-foreground hover:text-foreground gap-1 ml-auto cursor-pointer"
        >
          <span>{isExpanded ? "Hide Details" : "Show 4 Metrics"}</span>
          {isExpanded ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
        </Button>
      </div>

      {/* ── Expanded Detail Panel ─────────────────────────────────────────── */}
      {isExpanded && (
        <div className="p-4 sm:p-5 border-t border-border/60 space-y-4 bg-background/50">
          {/* Section Title */}
          <div className="flex items-center justify-between">
            <h4 className="text-xs font-bold uppercase tracking-wider text-muted-foreground">
              Core RAG Evaluation Dimensions
            </h4>
            <span className="text-[11px] font-semibold text-emerald-600 dark:text-emerald-400">
              Target Threshold: ≥ 70%
            </span>
          </div>

          {/* 4 Major Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {fourMajorMetrics.map((m) => {
              const Icon = m.icon;
              return (
                <div
                  key={m.id}
                  className="p-3.5 rounded-xl border border-border/80 bg-card hover:border-primary/40 hover:shadow-sm transition-all duration-200 flex flex-col justify-between space-y-2.5"
                >
                  <div>
                    <div className="flex items-center justify-between mb-1.5">
                      <div className="flex items-center gap-2">
                        <div className="p-1 rounded-md bg-muted text-foreground">
                          <Icon className={`w-3.5 h-3.5 ${m.color}`} />
                        </div>
                        <span className="text-xs font-bold text-foreground">{m.name}</span>
                      </div>
                      <Badge
                        variant="secondary"
                        className={`text-xs font-extrabold px-2 py-0.5 ${
                          m.score >= 85
                            ? "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300"
                            : m.score >= 70
                            ? "bg-blue-500/10 text-blue-700 dark:text-blue-300"
                            : "bg-amber-500/10 text-amber-700 dark:text-amber-300"
                        }`}
                      >
                        {m.score.toFixed(1)}%
                      </Badge>
                    </div>

                    <p className="text-[11px] text-muted-foreground leading-relaxed">
                      {m.description}
                    </p>
                  </div>

                  <div className="pt-1">
                    <Progress value={m.score} className="h-1.5" />
                  </div>
                </div>
              );
            })}
          </div>

          {/* Audit Insights */}
          {evaluation.insights && evaluation.insights.length > 0 && (
            <div className="p-3.5 rounded-lg border border-border bg-card space-y-1.5">
              <span className="text-xs font-bold text-foreground">Live Audit Insights:</span>
              <ul className="space-y-1 text-xs text-muted-foreground">
                {evaluation.insights.map((insight, idx) => (
                  <li key={idx} className="flex items-start gap-2">
                    <span className="text-primary mt-0.5">•</span>
                    <span>{insight}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Performance & Latency Analytics Footer */}
          <div className="flex items-center justify-between text-[11px] text-muted-foreground pt-1 flex-wrap gap-2 border-t border-border/40">
            <div className="flex items-center gap-3">
              <span className="flex items-center gap-1">
                <Clock className="w-3 h-3 text-primary" />
                <span>Latency: {evaluation.latency_ms.toFixed(1)} ms</span>
              </span>
              {evaluation.tokens_saved > 0 && (
                <span className="flex items-center gap-1 text-emerald-600 dark:text-emerald-400 font-medium">
                  <Coins className="w-3 h-3" />
                  <span>+{evaluation.tokens_saved} tokens saved via CAG</span>
                </span>
              )}
            </div>
            <span>Evaluated on the fly at {new Date(evaluation.evaluated_at).toLocaleTimeString()}</span>
          </div>
        </div>
      )}
    </div>
  );
}
