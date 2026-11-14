import { useState, useMemo } from "react";
import {
  Search,
  CheckCircle2,
  XCircle,
  Check,
  Star,
  MessageSquare,
  Brain,
  TrendingUp,
  AlertCircle,
  ChevronRight,
  ChevronDown,
  ChevronUp,
  Sparkles,
  GraduationCap,
  Layers,
  Filter,
  X,
  ExternalLink,
  BookOpen,
  Calendar,
  Building2,
  Briefcase,
} from "lucide-react";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { Skeleton } from "@/components/ui/skeleton";
import { useProjectsFull, useEmployeeProfile } from "@/api/hooks";
import RecommendedCoursesBlock from "@/components/RecommendedCoursesBlock";
import LearningPathBlock from "@/components/LearningPathBlock";
import { Data } from "@/store/Data";
import { useNavigate } from "react-router-dom";
import type { ProjectDescription } from "@/types/Project";
import type { EmployeeProfile } from "@/api/api";

// ── Matching logic ────────────────────────────────────────────────────────────
function computeMatch(skills: string[], project: ProjectDescription) {
  const required = (project.required_skills || []).map((s) => s.skill_name.toLowerCase());
  const matched = required.filter((r) =>
    skills.some((us) => us.toLowerCase().includes(r) || r.includes(us.toLowerCase()))
  );
  return {
    percentage: required.length ? Math.round((matched.length / required.length) * 100) : 0,
    matched,
    unmatched: required.filter((r) => !matched.includes(r)),
  };
}

// ── Full-Width Active AI Response Hero Panel ──────────────────────────────────
function ActiveAiResponseHeroPanel({
  project,
  skills,
  onClose,
}: {
  project: ProjectDescription;
  skills: string[];
  onClose: () => void;
}) {
  const navigate = useNavigate();
  const { percentage, matched, unmatched } = computeMatch(skills, project);
  const isHighMatch = percentage >= 80;
  const isMedMatch = percentage >= 50;

  return (
    <Card
      id="active-ai-panel"
      className="rounded-2xl border border-cyan-500/40 bg-card/90 backdrop-blur-md shadow-[0_0_35px_-5px_rgba(0,240,255,0.25)] overflow-hidden animate-in fade-in-50 duration-300 w-full mb-6"
    >
      {/* Header Bar */}
      <CardHeader className="p-5 sm:p-6 border-b border-border/80 bg-gradient-to-r from-primary/10 via-cyan-500/5 to-transparent">
        <div className="flex items-start justify-between gap-4 flex-wrap">
          <div className="space-y-1.5 max-w-2xl">
            <div className="flex items-center gap-2 flex-wrap">
              <Badge className="bg-primary/20 text-primary border-primary/30 text-xs font-bold gap-1 px-2.5 py-0.5">
                <Sparkles className="w-3.5 h-3.5 fill-primary text-primary" />
                Active AI Response & Learning Blueprint
              </Badge>
              <Badge
                variant="outline"
                className={`text-xs font-bold px-2.5 py-0.5 border ${
                  isHighMatch
                    ? "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/30"
                    : isMedMatch
                    ? "bg-blue-500/10 text-blue-700 dark:text-blue-300 border-blue-500/30"
                    : "bg-amber-500/10 text-amber-700 dark:text-amber-300 border-amber-500/30"
                }`}
              >
                {percentage}% Skill Compatibility
              </Badge>
            </div>
            <h2 className="text-xl sm:text-2xl font-black text-foreground tracking-tight">
              {project.project_name}
            </h2>
            <p className="text-xs text-muted-foreground flex items-center gap-2 flex-wrap">
              <span className="font-medium text-foreground/90">{project.domain}</span>
              <span>•</span>
              <span>{project.business_unit}</span>
              <span>•</span>
              <span className="capitalize">{project.project_type}</span>
              <span>•</span>
              <span>{project.project_duration?.engagement_type || "Full-time"}</span>
            </p>
          </div>

          <div className="flex items-center gap-2 ml-auto">
            <Button
              size="sm"
              variant="outline"
              onClick={() => navigate(`/employee/job-matches/${project.project_id}`)}
              className="text-xs font-semibold gap-1.5 cursor-pointer h-8 border-cyan-500/30 hover:border-cyan-500/60"
            >
              <span>Full Details</span>
              <ExternalLink className="w-3.5 h-3.5" />
            </Button>
            <Button
              size="sm"
              variant="ghost"
              onClick={onClose}
              className="text-xs text-muted-foreground hover:text-foreground hover:bg-muted gap-1 cursor-pointer h-8 px-2.5"
            >
              <X className="w-4 h-4" />
              <span className="hidden sm:inline">Close</span>
            </Button>
          </div>
        </div>
      </CardHeader>

      <CardContent className="p-5 sm:p-6 space-y-6">
        {/* Followed Project Description Section */}
        <div className="rounded-xl border border-border/80 bg-muted/20 p-4 sm:p-5 space-y-4">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-primary">
              <Layers className="w-4 h-4" />
              <span>Followed Project Description & Objectives</span>
            </div>
            <span className="text-[11px] text-muted-foreground">
              Deployment Stage: <strong>{project.status?.deployment_stage || "Active Planning"}</strong>
            </span>
          </div>

          {project.project_overview?.objective && (
            <div>
              <span className="text-xs font-semibold text-foreground block mb-0.5">Project Objective:</span>
              <p className="text-xs text-muted-foreground leading-relaxed">
                {project.project_overview.objective}
              </p>
            </div>
          )}

          {project.project_overview?.problem_statement && (
            <div>
              <span className="text-xs font-semibold text-foreground block mb-0.5">Problem Statement:</span>
              <p className="text-xs text-muted-foreground leading-relaxed">
                {project.project_overview.problem_statement}
              </p>
            </div>
          )}

          {project.project_overview?.expected_outcomes && project.project_overview.expected_outcomes.length > 0 && (
            <div>
              <span className="text-xs font-semibold text-foreground block mb-1">Expected Deliverables & Outcomes:</span>
              <ul className="grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-xs text-muted-foreground">
                {project.project_overview.expected_outcomes.map((out, i) => (
                  <li key={i} className="flex items-start gap-1.5 bg-background/50 p-2 rounded-lg border border-border/40">
                    <CheckCircle2 className="w-3.5 h-3.5 text-primary shrink-0 mt-0.5" />
                    <span>{out}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Roles Breakdown */}
          {project.required_roles && project.required_roles.length > 0 && (
            <div className="pt-2 border-t border-border/40">
              <span className="text-xs font-semibold text-muted-foreground block mb-1.5">Target Roles:</span>
              <div className="flex flex-wrap gap-1.5">
                {project.required_roles.map((r, i) => (
                  <Badge key={i} variant="outline" className="text-xs py-0.5 px-2 bg-background/70">
                    <Briefcase className="w-3 h-3 mr-1 text-muted-foreground" />
                    {r.role_name} ({r.role_level})
                  </Badge>
                ))}
              </div>
            </div>
          )}

          {/* Skill Alignment Tags */}
          <div className="pt-2 border-t border-border/50 grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            <div>
              <span className="font-semibold text-emerald-700 dark:text-emerald-400 block mb-1.5 flex items-center gap-1">
                <Check className="w-3.5 h-3.5 text-emerald-500" />
                Verified Matched Competencies ({matched.length})
              </span>
              <div className="flex flex-wrap gap-1">
                {matched.length ? (
                  matched.map((s) => (
                    <Badge
                      key={s}
                      className="bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border border-emerald-500/30 text-[11px] px-2 py-0.5"
                    >
                      {s}
                    </Badge>
                  ))
                ) : (
                  <span className="text-xs text-muted-foreground italic">No direct skill match verified yet</span>
                )}
              </div>
            </div>

            <div>
              <span className="font-semibold text-rose-600 dark:text-rose-400 block mb-1.5 flex items-center gap-1">
                <AlertCircle className="w-3.5 h-3.5 text-rose-500" />
                Identified Skill Gaps to Bridge ({unmatched.length})
              </span>
              <div className="flex flex-wrap gap-1">
                {unmatched.length ? (
                  unmatched.map((s) => (
                    <Badge
                      key={s}
                      variant="outline"
                      className="bg-rose-500/10 text-rose-700 dark:text-rose-300 border border-rose-500/30 text-[11px] px-2 py-0.5"
                    >
                      {s}
                    </Badge>
                  ))
                ) : (
                  <span className="text-xs text-emerald-600 font-semibold flex items-center gap-1">
                    <Sparkles className="w-3 h-3 text-emerald-500" />
                    100% Skill Match! You possess all required technical skills.
                  </span>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* ── AI Response Part 1: Start with famous online courses & YouTube playlists (Paid/Free) ── */}
        <div>
          <RecommendedCoursesBlock projectId={project.project_id} missingSkills={unmatched} />
        </div>

        {/* ── AI Response Part 2: Followed by AI Tutor Learning Path & Actionable Tasks ── */}
        <div>
          <LearningPathBlock projectId={project.project_id} defaultExpanded={true} />
        </div>
      </CardContent>
    </Card>
  );
}

// ── Match Card ────────────────────────────────────────────────────────────────
function MatchCard({
  project,
  skills,
  isTopMatch = false,
  isActiveAi = false,
  onCheckAiResponse,
}: {
  project: ProjectDescription;
  skills: string[];
  isTopMatch?: boolean;
  isActiveAi?: boolean;
  onCheckAiResponse?: () => void;
}) {
  const navigate = useNavigate();
  const { percentage, matched, unmatched } = computeMatch(skills, project);

  const isHighMatch = percentage >= 80;
  const isMedMatch = percentage >= 50;

  return (
    <Card
      className={`rounded-2xl border transition-all duration-300 bg-card/75 backdrop-blur-md flex flex-col justify-between hover:shadow-[0_0_30px_-5px_rgba(56,189,248,0.25)] ${
        isActiveAi
          ? "border-primary shadow-[0_0_25px_rgba(0,240,255,0.25)] ring-1 ring-primary/50"
          : isHighMatch
          ? "border-emerald-500/40 hover:border-emerald-400"
          : "border-cyan-500/25 hover:border-cyan-400/50"
      }`}
    >
      <div>
        {/* Header */}
        <CardHeader className="pb-3.5">
          <div className="flex items-start justify-between gap-3">
            <div className="space-y-1">
              <div className="flex items-center gap-2 flex-wrap">
                <CardTitle className="text-base font-bold text-foreground">
                  {project.project_name}
                </CardTitle>
                {isTopMatch && (
                  <Badge className="bg-primary/10 text-primary border-primary/20 text-[10px] font-semibold gap-1">
                    <Star className="w-3 h-3 fill-primary text-primary" />
                    Top Match
                  </Badge>
                )}
              </div>
              <p className="text-xs text-muted-foreground font-medium">
                {project.domain} · {project.business_unit}
              </p>
            </div>

            {/* Match Score Badge */}
            <div
              className={`px-2.5 py-1 rounded-full text-xs font-bold border flex items-center gap-1 shrink-0 ${
                isHighMatch
                  ? "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/30"
                  : isMedMatch
                  ? "bg-blue-500/10 text-blue-700 dark:text-blue-300 border-blue-500/30"
                  : "bg-muted text-muted-foreground border-border"
              }`}
            >
              <Sparkles className="w-3 h-3" />
              <span>{percentage}% Match</span>
            </div>
          </div>
        </CardHeader>

        <CardContent className="space-y-4 pt-0">
          {/* Progress Bar */}
          <div className="space-y-1">
            <Progress value={percentage} className="h-1.5" />
          </div>

          {/* Project Details Row */}
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5 text-xs p-3 rounded-lg bg-muted/40 border border-border/40">
            <div>
              <span className="text-muted-foreground block text-[11px]">Engagement</span>
              <span className="font-semibold text-foreground capitalize">
                {project.project_duration?.engagement_type || "Full-Time"}
              </span>
            </div>
            <div>
              <span className="text-muted-foreground block text-[11px]">Status</span>
              <Badge variant="outline" className="text-[10px] font-semibold py-0 capitalize bg-background">
                {project.status?.current_status || "Open"}
              </Badge>
            </div>
            <div className="col-span-2 sm:col-span-1">
              <span className="text-muted-foreground block text-[11px]">Roles</span>
              <span className="font-medium text-foreground truncate block">
                {project.required_roles?.map((r) => r.role_name).join(", ") || "Engineering"}
              </span>
            </div>
          </div>

          {/* Skills Breakdown */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
            {/* Matched */}
            <div className="space-y-1.5">
              <p className="text-xs font-semibold flex items-center gap-1.5 text-emerald-700 dark:text-emerald-400">
                <CheckCircle2 className="h-3.5 w-3.5" />
                <span>Matched ({matched.length})</span>
              </p>
              <div className="flex flex-wrap gap-1">
                {matched.length ? (
                  matched.map((s) => (
                    <Badge
                      key={s}
                      className="bg-emerald-50 text-emerald-700 border border-emerald-200 dark:bg-emerald-950/40 dark:text-emerald-300 dark:border-emerald-900 text-xs py-0.5 px-2 font-medium flex items-center gap-1"
                    >
                      <Check className="w-3 h-3 text-emerald-600 shrink-0" />
                      <span>{s}</span>
                    </Badge>
                  ))
                ) : (
                  <span className="text-xs text-muted-foreground italic">None directly matched</span>
                )}
              </div>
            </div>

            {/* Missing */}
            <div className="space-y-1.5">
              <p className="text-xs font-semibold flex items-center gap-1.5 text-rose-600 dark:text-rose-400">
                <XCircle className="h-3.5 w-3.5" />
                <span>Skill Gap ({unmatched.length})</span>
              </p>
              <div className="flex flex-wrap gap-1">
                {unmatched.length ? (
                  unmatched.map((s) => (
                    <Badge
                      key={s}
                      variant="outline"
                      className="bg-rose-50 text-rose-700 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900 text-xs py-0.5 px-2 font-medium flex items-center gap-1"
                    >
                      <AlertCircle className="w-3 h-3 text-rose-500 shrink-0" />
                      <span>{s}</span>
                    </Badge>
                  ))
                ) : (
                  <span className="text-xs text-emerald-600 dark:text-emerald-400 font-semibold flex items-center gap-1">
                    <Sparkles className="w-3.5 h-3.5 text-emerald-500 shrink-0" />
                    <span>100% Match! Ready</span>
                  </span>
                )}
              </div>
            </div>
          </div>
        </CardContent>
      </div>

      {/* Footer & Action Bar */}
      <CardContent className="pt-2 border-t border-border/40 mt-auto">
        <div className="flex items-center justify-between gap-2 flex-wrap">
          <Button
            size="sm"
            variant={isActiveAi ? "default" : "outline"}
            onClick={onCheckAiResponse}
            className={`h-8 text-xs font-semibold gap-1.5 cursor-pointer ${
              isActiveAi
                ? "bg-primary text-primary-foreground shadow-md hover:bg-primary/90"
                : "border-cyan-500/30 hover:border-cyan-500/60 hover:bg-primary/10"
            }`}
          >
            <Sparkles className="w-3.5 h-3.5 text-cyan-400" />
            <span>{isActiveAi ? "Close AI View" : "Check AI Response"}</span>
            {isActiveAi ? (
              <ChevronUp className="w-3.5 h-3.5 ml-0.5" />
            ) : (
              <ChevronDown className="w-3.5 h-3.5 ml-0.5" />
            )}
          </Button>

          <Button
            size="sm"
            className="h-8 text-xs font-semibold gap-1.5 ml-auto cursor-pointer"
            onClick={() => navigate(`/employee/job-matches/${project.project_id}`)}
          >
            <span>View Full Details</span>
            <ChevronRight className="w-3.5 h-3.5" />
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}

// ── Profile Summary Panel ─────────────────────────────────────────────────────
function ProfilePanel({ profile }: { profile: EmployeeProfile }) {
  const [showAllSkills, setShowAllSkills] = useState(false);
  const [showFullRole, setShowFullRole] = useState(false);

  const softEntries = Object.entries(profile.soft_skills).filter(
    ([, v]) => v !== null && v !== undefined
  );

  const skillsList = profile.merged_skills || [];
  const displayedSkills = showAllSkills ? skillsList : skillsList.slice(0, 8);

  const readinessVariant =
    profile.readiness === "High"
      ? "bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950/40 dark:text-emerald-300"
      : profile.readiness === "Moderate"
      ? "bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950/40 dark:text-amber-300"
      : "bg-muted text-muted-foreground";

  return (
    <Card className="border border-cyan-500/25 bg-card/75 backdrop-blur-md shadow-xl rounded-2xl overflow-hidden">
      {/* Header with Avatar & Readiness */}
      <CardHeader className="pb-3 border-b border-border/40 bg-gradient-to-br from-primary/5 via-transparent to-transparent">
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-full bg-primary text-primary-foreground font-bold flex items-center justify-center text-sm shadow-sm">
              {profile.name ? profile.name.slice(0, 2).toUpperCase() : "EP"}
            </div>
            <div>
              <CardTitle className="text-sm font-bold text-foreground">
                {profile.name || "Candidate Profile"}
              </CardTitle>
              <p className="text-[11px] text-muted-foreground">ID: {profile.employee_id}</p>
            </div>
          </div>
          <Badge
            variant="outline"
            className={`text-[11px] font-semibold px-2 py-0.5 border ${readinessVariant}`}
          >
            {profile.readiness || "Evaluated"} Readiness
          </Badge>
        </div>
      </CardHeader>

      <CardContent className="space-y-4 pt-3.5 text-xs">
        {/* Core Readiness Scores */}
        <div className="space-y-2 p-3 rounded-xl bg-background/60 border border-border/50">
          <div className="flex items-center justify-between">
            <span className="font-semibold text-foreground flex items-center gap-1.5">
              <Brain className="w-3.5 h-3.5 text-primary" />
              <span>Overall Score</span>
            </span>
            <div className="flex items-baseline gap-1">
              <span className="text-base font-black text-primary">
                {profile.overall_score?.toFixed(1) || "4.0"}
              </span>
              <span className="text-[10px] text-muted-foreground">/ 5.0</span>
            </div>
          </div>
          <Progress
            value={((profile.overall_score || 4) / 5) * 100}
            className="h-1.5 rounded-full"
          />

          <div className="grid grid-cols-2 gap-2 pt-1 border-t border-border/40 text-[11px]">
            <div>
              <span className="text-muted-foreground block text-[10px]">Tech Readiness</span>
              <span className="font-bold text-foreground">
                {profile.tech_readiness?.toFixed(1) || "4.1"}/5.0
              </span>
            </div>
            <div>
              <span className="text-muted-foreground block text-[10px]">Domain Knowledge</span>
              <span className="font-bold text-foreground">
                {profile.domain_knowledge?.toFixed(1) || "3.9"}/5.0
              </span>
            </div>
          </div>
        </div>

        {/* Technical Competencies */}
        <div className="space-y-1.5">
          <div className="flex items-center justify-between">
            <span className="font-semibold text-foreground flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 text-primary" />
              <span>Skills ({skillsList.length})</span>
            </span>
            {skillsList.length > 8 && (
              <button
                type="button"
                onClick={() => setShowAllSkills(!showAllSkills)}
                className="text-[11px] text-primary hover:underline cursor-pointer font-medium"
              >
                {showAllSkills ? "Show Less" : `+${skillsList.length - 8} more`}
              </button>
            )}
          </div>
          <div className="flex flex-wrap gap-1">
            {displayedSkills.length > 0 ? (
              displayedSkills.map((s) => (
                <Badge
                  key={s}
                  variant="secondary"
                  className="text-[11px] font-medium px-2 py-0.5 bg-muted/70 text-foreground"
                >
                  {s}
                </Badge>
              ))
            ) : (
              <span className="text-[11px] text-muted-foreground italic">No skills recorded</span>
            )}
          </div>
        </div>

        {/* Soft Skills */}
        {softEntries.length > 0 && (
          <div className="space-y-1.5 pt-2 border-t border-border/40">
            <span className="font-semibold text-foreground flex items-center gap-1.5">
              <TrendingUp className="w-3.5 h-3.5 text-primary" />
              <span>Interpersonal Strengths</span>
            </span>
            <div className="flex flex-wrap gap-1">
              {softEntries.map(([skill]) => (
                <Badge
                  key={skill}
                  variant="outline"
                  className="text-[10px] px-1.5 py-0 capitalize bg-background border-border"
                >
                  {skill.replace(/_/g, " ")}
                </Badge>
              ))}
            </div>
          </div>
        )}

        {/* Role Summary */}
        {profile.current_role_summary && (
          <div className="pt-2 border-t border-border/40 space-y-1">
            <span className="font-semibold text-foreground block">Professional Background</span>
            <p
              className={`text-[11px] text-muted-foreground leading-relaxed ${
                !showFullRole ? "line-clamp-3" : ""
              }`}
            >
              {profile.current_role_summary}
            </p>
            {profile.current_role_summary.length > 130 && (
              <button
                type="button"
                onClick={() => setShowFullRole(!showFullRole)}
                className="text-[11px] text-primary hover:underline cursor-pointer font-medium"
              >
                {showFullRole ? "Read Less" : "Read More"}
              </button>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

// ── Main Page ─────────────────────────────────────────────────────────────────
export default function EmployeeJobMatches() {
  const navigate = useNavigate();
  const user = Data((state) => state.user);

  const [search, setSearch] = useState("");
  const [filterType, setFilterType] = useState<"all" | "high" | "gap">("all");
  const [activeAiProjectId, setActiveAiProjectId] = useState<string | null>(null);

  // Queries
  const { data: projects = [], isLoading: projectsLoading } = useProjectsFull();
  const { data: profile, isLoading: profileLoading } = useEmployeeProfile(user?.employee_id);

  const effectiveSkills: string[] = profile?.merged_skills?.length
    ? profile.merged_skills
    : user?.skills ?? [];

  // Ranked Projects
  const recommended = useMemo(() => {
    return projects
      .map((p) => {
        const { percentage } = computeMatch(effectiveSkills, p);
        return { p, percentage };
      })
      .sort((a, b) => b.percentage - a.percentage);
  }, [projects, effectiveSkills]);

  // Filtered list
  const displayedProjects = useMemo(() => {
    return recommended.filter(({ p, percentage }) => {
      const matchSearch =
        !search.trim() ||
        p.project_name.toLowerCase().includes(search.toLowerCase()) ||
        p.domain.toLowerCase().includes(search.toLowerCase()) ||
        (p.required_skills || []).some((s) =>
          s.skill_name.toLowerCase().includes(search.toLowerCase())
        ) ||
        (p.required_roles || []).some((r) =>
          r.role_name.toLowerCase().includes(search.toLowerCase())
        );

      if (!matchSearch) return false;
      if (filterType === "high") return percentage >= 80;
      if (filterType === "gap") return percentage < 80;
      return true;
    });
  }, [recommended, search, filterType]);

  const activeProject = useMemo(() => {
    if (!activeAiProjectId) return null;
    return projects.find((p) => p.project_id === activeAiProjectId) || null;
  }, [projects, activeAiProjectId]);

  const otherProjects = useMemo(() => {
    if (!activeAiProjectId) return displayedProjects;
    return displayedProjects.filter(({ p }) => p.project_id !== activeAiProjectId);
  }, [displayedProjects, activeAiProjectId]);

  const handleToggleAi = (projectId: string) => {
    if (activeAiProjectId === projectId) {
      setActiveAiProjectId(null);
    } else {
      setActiveAiProjectId(projectId);
      setTimeout(() => {
        document.getElementById("active-ai-panel")?.scrollIntoView({ behavior: "smooth" });
      }, 100);
    }
  };

  const isLoading = projectsLoading || profileLoading;

  return (
    <div className="min-h-screen bg-transparent flex flex-col">
      {/* ── Top Header ──────────────────────────────────────────────────────── */}
      <header className="border-b border-border/80 bg-card/75 backdrop-blur-md sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between gap-4 flex-wrap">
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <h1 className="text-xl sm:text-2xl font-bold tracking-tight text-foreground">
                AI Project Placement Engine
              </h1>
              <Badge variant="outline" className="text-xs font-semibold px-2.5 py-0.5 border-primary/30 text-primary">
                {displayedProjects.length} Opportunities
              </Badge>
            </div>
            <p className="text-xs sm:text-sm text-muted-foreground mt-0.5">
              {effectiveSkills.length
                ? `Ranked for your ${effectiveSkills.length} verified technical skills.`
                : "Complete your onboarding assessment to unlock high-precision project matches."}
            </p>
          </div>
          <Button
            variant="outline"
            className="gap-2 shrink-0 font-semibold text-xs cursor-pointer border-cyan-500/30 hover:border-cyan-500/60"
            onClick={() => navigate("/employee")}
          >
            <MessageSquare className="h-4 w-4 text-primary" />
            <span>Retake AI Chatbot</span>
          </Button>
        </div>
      </header>

      {/* ── Main Layout ─────────────────────────────────────────────────────── */}
      <main className="flex-1 p-6 sm:p-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 xl:grid-cols-[340px_1fr] gap-8 items-start">
            
            {/* ── Left Column: Profile Summary Panel ────────────────────────── */}
            <aside className="space-y-4 xl:sticky xl:top-20">
              {profileLoading ? (
                <Skeleton className="h-96 rounded-xl" />
              ) : profile ? (
                <ProfilePanel profile={profile} />
              ) : (
                <Card className="border-2 border-dashed border-border rounded-xl">
                  <CardContent className="py-8 text-center text-sm text-muted-foreground space-y-2">
                    <AlertCircle className="h-8 w-8 mx-auto text-muted-foreground/50" />
                    <p className="font-semibold text-foreground">No Profile Available Yet</p>
                    <p className="text-xs">
                      Complete the AI onboarding chatbot interview to generate your profile.
                    </p>
                    <Button
                      size="sm"
                      onClick={() => navigate("/employee")}
                      className="mt-3 font-semibold"
                    >
                      Start Assessment
                    </Button>
                  </CardContent>
                </Card>
              )}
            </aside>

            {/* ── Right Column: AI Response & Recommended Projects ──────────── */}
            <div className="space-y-6">
              {/* Filter & Search Bar */}
              <div className="flex items-center justify-between gap-3 flex-wrap bg-card/75 backdrop-blur-md p-3 rounded-xl border border-cyan-500/20 shadow-xs">
                {/* Search */}
                <div className="relative flex-1 min-w-[240px]">
                  <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                  <Input
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                    placeholder="Search by project, domain, role or skill..."
                    className="pl-9 h-9 text-xs bg-muted/40 border-border"
                  />
                </div>

                {/* Filter Pills */}
                <div className="flex items-center gap-1.5 overflow-x-auto pb-0.5">
                  <button
                    type="button"
                    onClick={() => setFilterType("all")}
                    className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all cursor-pointer ${
                      filterType === "all"
                        ? "bg-primary text-primary-foreground shadow-xs"
                        : "bg-muted text-muted-foreground hover:bg-muted/80 hover:text-foreground"
                    }`}
                  >
                    All ({recommended.length})
                  </button>
                  <button
                    type="button"
                    onClick={() => setFilterType("high")}
                    className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer ${
                      filterType === "high"
                        ? "bg-emerald-600 text-white shadow-xs"
                        : "bg-muted text-muted-foreground hover:bg-muted/80 hover:text-foreground"
                    }`}
                  >
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                    <span>High Match (80%+)</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setFilterType("gap")}
                    className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 cursor-pointer ${
                      filterType === "gap"
                        ? "bg-rose-600 text-white shadow-xs"
                        : "bg-muted text-muted-foreground hover:bg-muted/80 hover:text-foreground"
                    }`}
                  >
                    <span className="w-1.5 h-1.5 rounded-full bg-rose-400" />
                    <span>With Skill Gap</span>
                  </button>
                </div>
              </div>

              {/* ── Active AI Response Hero Panel (Covers Full Right Side) ── */}
              {activeProject && (
                <ActiveAiResponseHeroPanel
                  project={activeProject}
                  skills={effectiveSkills}
                  onClose={() => setActiveAiProjectId(null)}
                />
              )}

              {/* ── Followed By Other Project Cards ───────────────────────── */}
              {isLoading ? (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
                  {[1, 2, 3, 4].map((i) => (
                    <Skeleton key={i} className="h-64 rounded-xl" />
                  ))}
                </div>
              ) : displayedProjects.length > 0 ? (
                <div className="space-y-4">
                  {activeProject && (
                    <div className="flex items-center justify-between pt-2 pb-1 border-t border-border/60">
                      <h3 className="text-sm font-bold text-foreground flex items-center gap-2">
                        <Layers className="w-4 h-4 text-primary" />
                        <span>Other Available Matches ({otherProjects.length})</span>
                      </h3>
                      <span className="text-xs text-muted-foreground">
                        Click "Check AI Response" on any card below to swap active blueprint
                      </span>
                    </div>
                  )}

                  <div className="grid grid-cols-1 lg:grid-cols-2 gap-5 items-start">
                    {(activeProject ? otherProjects : displayedProjects).map(({ p }, index) => (
                      <MatchCard
                        key={p.project_id}
                        project={p}
                        skills={effectiveSkills}
                        isTopMatch={index === 0 && filterType === "all" && !search.trim()}
                        isActiveAi={p.project_id === activeAiProjectId}
                        onCheckAiResponse={() => handleToggleAi(p.project_id)}
                      />
                    ))}
                  </div>
                </div>
              ) : (
                <Card className="border border-border/80 bg-card rounded-xl p-10 text-center">
                  <div className="max-w-sm mx-auto space-y-3">
                    <Search className="w-10 h-10 text-muted-foreground/40 mx-auto" />
                    <h3 className="font-bold text-base text-foreground">No matching projects found</h3>
                    <p className="text-xs text-muted-foreground leading-relaxed">
                      Try clearing your search query or switching filter tabs to see all projects.
                    </p>
                    <Button
                      size="sm"
                      variant="outline"
                      onClick={() => {
                        setSearch("");
                        setFilterType("all");
                      }}
                      className="mt-2 text-xs"
                    >
                      Reset Filters
                    </Button>
                  </div>
                </Card>
              )}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
