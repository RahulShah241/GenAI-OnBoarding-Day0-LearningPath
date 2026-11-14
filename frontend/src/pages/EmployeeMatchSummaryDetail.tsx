import { useState, useMemo } from "react";
import { useParams, useNavigate } from "react-router-dom";
import {
  ArrowLeft,
  CheckCircle2,
  XCircle,
  Brain,
  GraduationCap,
  Sparkles,
  RefreshCw,
  Clock,
  Layers,
  Award,
  AlertCircle,
  ShieldCheck,
  Code2,
  Briefcase,
  Target,
  Trophy,
  ExternalLink,
  BookOpen,
  Calendar,
  Building2,
  Check,
} from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { Skeleton } from "@/components/ui/skeleton";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";
import { useProjectById, useEmployeeProfile } from "@/api/hooks";
import LearningPathBlock from "@/components/LearningPathBlock";
import RecommendedCoursesBlock from "@/components/RecommendedCoursesBlock";
import { Data } from "@/store/Data";

function computeMatch(skills: string[], requiredSkills: { skill_name: string }[]) {
  const required = requiredSkills.map((s) => s.skill_name.toLowerCase());
  const matched = required.filter((r) =>
    skills.some((us) => us.toLowerCase().includes(r) || r.includes(us.toLowerCase()))
  );
  const unmatched = required.filter((r) => !matched.includes(r));
  const percentage = required.length ? Math.round((matched.length / required.length) * 100) : 0;
  return { percentage, matched, unmatched };
}

export default function EmployeeMatchSummaryDetail() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const user = Data((state) => state.user);
  const [activeTab, setActiveTab] = useState<string>("all");

  const { data: project, isLoading: projectLoading } = useProjectById(projectId!);
  const { data: profile, isLoading: profileLoading } = useEmployeeProfile(user?.employee_id);

  const effectiveSkills: string[] = profile?.merged_skills?.length
    ? profile.merged_skills
    : user?.skills ?? [];

  const matchData = useMemo(() => {
    if (!project) return { percentage: 0, matched: [], unmatched: [] };
    return computeMatch(effectiveSkills, project.required_skills || []);
  }, [effectiveSkills, project]);

  const isLoading = projectLoading || profileLoading;

  if (isLoading) {
    return (
      <div className="p-6 sm:p-8 max-w-6xl mx-auto space-y-6">
        <Skeleton className="h-10 w-48 rounded-lg" />
        <Skeleton className="h-44 w-full rounded-2xl" />
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Skeleton className="h-28 rounded-xl" />
          <Skeleton className="h-28 rounded-xl" />
          <Skeleton className="h-28 rounded-xl" />
        </div>
        <Skeleton className="h-96 w-full rounded-2xl" />
      </div>
    );
  }

  if (!project) {
    return (
      <div className="min-h-[60vh] flex flex-col items-center justify-center p-8 text-center space-y-4">
        <div className="p-3 rounded-full bg-destructive/10 text-destructive">
          <AlertCircle className="w-10 h-10" />
        </div>
        <h2 className="text-xl font-bold text-foreground">Project Not Found</h2>
        <p className="text-sm text-muted-foreground max-w-md">
          The requested project could not be found or has been reassigned.
        </p>
        <Button
          variant="outline"
          onClick={() => navigate("/employee/job-matches")}
          className="cursor-pointer gap-2"
        >
          <ArrowLeft className="w-4 h-4" />
          <span>Back to Project Matches</span>
        </Button>
      </div>
    );
  }

  const { percentage, matched, unmatched } = matchData;
  const minThreshold = project.deployment_readiness_criteria?.minimum_skill_match_percentage ?? 60;
  const meetsThreshold = percentage >= minThreshold;

  // Candidate Snapshot Scores
  const overallScore = profile?.overall_score ?? 4.0;
  const techReadiness =
    profile?.tech_readiness && profile.tech_readiness > 0
      ? profile.tech_readiness
      : percentage > 0
      ? (percentage / 100) * 5.0
      : overallScore;

  const domainKnowledge =
    profile?.domain_knowledge && profile.domain_knowledge > 0
      ? profile.domain_knowledge
      : Math.min(5.0, overallScore * 0.95);

  const matchStatusBadge =
    percentage >= 80
      ? "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/30"
      : percentage >= 50
      ? "bg-blue-500/10 text-blue-700 dark:text-blue-300 border-blue-500/30"
      : "bg-amber-500/10 text-amber-700 dark:text-amber-300 border-amber-500/30";

  return (
    <div className="min-h-screen bg-transparent pb-16">
      {/* ── Top Header & Breadcrumb ────────────────────────────────────────── */}
      <header className="border-b border-border/80 bg-card/75 backdrop-blur-md sticky top-0 z-20">
        <div className="max-w-6xl mx-auto px-4 sm:px-8 py-4 flex items-center justify-between gap-4 flex-wrap">
          <div className="flex items-center gap-3">
            <Button
              variant="ghost"
              size="sm"
              onClick={() => navigate("/employee/job-matches")}
              className="h-9 px-3 gap-1.5 text-xs font-semibold cursor-pointer hover:bg-muted"
            >
              <ArrowLeft className="h-4 w-4" />
              <span>Matches</span>
            </Button>
            <div className="h-4 w-px bg-border" />
            <div>
              <div className="flex items-center gap-2 flex-wrap">
                <h1 className="text-lg sm:text-xl font-bold tracking-tight text-foreground">
                  {project.project_name}
                </h1>
                <Badge variant="outline" className={`text-xs font-bold px-2 py-0.5 border ${matchStatusBadge}`}>
                  {percentage}% Match
                </Badge>
              </div>
              <p className="text-xs text-muted-foreground mt-0.5 flex items-center gap-2">
                <span>{project.domain}</span>
                <span>•</span>
                <span>{project.business_unit}</span>
                <span>•</span>
                <span>{project.project_type}</span>
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 ml-auto">
            <Button
              size="sm"
              className="gap-2 text-xs font-semibold cursor-pointer shadow-sm bg-primary hover:bg-primary/90"
              onClick={() => {
                const el = document.getElementById("ai-learning-section");
                el?.scrollIntoView({ behavior: "smooth" });
              }}
            >
              <GraduationCap className="h-4 w-4" />
              <span>Explore AI Learning Path</span>
            </Button>
          </div>
        </div>
      </header>

      {/* ── Main Container ─────────────────────────────────────────────────── */}
      <main className="max-w-6xl mx-auto px-4 sm:px-8 pt-6 sm:pt-8 space-y-6">

        {/* ── Section 1: Top Hero Match Card & Skill Gap Matrix ──────────────── */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          
          {/* Match Overview Card */}
          <Card className="border border-border/80 bg-card shadow-sm rounded-2xl flex flex-col justify-between">
            <CardHeader className="pb-3">
              <div className="flex items-center justify-between">
                <CardTitle className="text-sm font-bold flex items-center gap-2">
                  <ShieldCheck className="h-4 w-4 text-primary" />
                  <span>Match Compatibility</span>
                </CardTitle>
                <Badge variant="secondary" className="text-[11px] font-semibold">
                  {meetsThreshold ? "Ready to Join" : "Needs Upskilling"}
                </Badge>
              </div>
            </CardHeader>
            <CardContent className="space-y-4 pt-1">
              <div className="text-center p-5 bg-gradient-to-b from-primary/10 via-primary/5 to-transparent rounded-2xl border border-primary/20">
                <div className="text-4xl sm:text-5xl font-black text-primary tracking-tight">
                  {percentage}%
                </div>
                <p className="text-xs text-muted-foreground mt-1.5 font-medium">
                  Candidate Skill Compatibility
                </p>
                <div className="mt-3.5 space-y-1.5">
                  <Progress value={percentage} className="h-2 rounded-full" />
                  <div className="flex justify-between text-[10px] text-muted-foreground font-medium pt-1">
                    <span className={meetsThreshold ? "text-emerald-600 dark:text-emerald-400 font-semibold flex items-center gap-1" : "text-amber-600"}>
                      {meetsThreshold ? (
                        <>
                          <Check className="w-3 h-3 text-emerald-600 dark:text-emerald-400" />
                          <span>Threshold Satisfied</span>
                        </>
                      ) : (
                        "Gap identified"
                      )}
                    </span>
                  </div>
                </div>
              </div>

              <div className="space-y-2.5 text-xs">
                <div className="flex justify-between items-center py-1.5 border-b border-border/50">
                  <span className="text-muted-foreground flex items-center gap-1.5">
                    <Calendar className="w-3.5 h-3.5" />
                    <span>Engagement:</span>
                  </span>
                  <span className="font-semibold text-foreground">
                    {project.project_duration?.engagement_type || "Full-time Dedicated"}
                  </span>
                </div>
                <div className="flex justify-between items-center py-1.5 border-b border-border/50">
                  <span className="text-muted-foreground flex items-center gap-1.5">
                    <Building2 className="w-3.5 h-3.5" />
                    <span>Status:</span>
                  </span>
                  <Badge variant="outline" className="text-[10px] font-semibold bg-muted">
                    {project.status?.current_status || "Active Pipeline"}
                  </Badge>
                </div>
                <div className="flex justify-between items-center py-1">
                  <span className="text-muted-foreground flex items-center gap-1.5">
                    <Target className="w-3.5 h-3.5" />
                    <span>Skill Gaps:</span>
                  </span>
                  <span className="font-bold text-foreground">
                    {unmatched.length} {unmatched.length === 1 ? "skill" : "skills"} to bridge
                  </span>
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Skill Breakdown & Gap Matrix Card */}
          <Card className="border border-border/80 bg-card shadow-sm rounded-2xl lg:col-span-2">
            <CardHeader className="pb-3">
              <div className="flex items-center justify-between flex-wrap gap-2">
                <CardTitle className="text-sm font-bold flex items-center gap-2">
                  <Layers className="h-4 w-4 text-primary" />
                  <span>Skill Alignment Matrix</span>
                </CardTitle>
                <div className="flex items-center gap-2">
                  <span className="text-xs text-muted-foreground">
                    Total Required: <strong>{(project.required_skills || []).length}</strong>
                  </span>
                </div>
              </div>
            </CardHeader>
            <CardContent className="space-y-5 pt-1">
              
              {/* Matched Skills */}
              <div className="p-3.5 rounded-xl border border-emerald-500/20 bg-emerald-500/[0.03] space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-emerald-700 dark:text-emerald-400 flex items-center gap-1.5">
                    <CheckCircle2 className="h-4 w-4 text-emerald-500" />
                    <span>Verified Matched Competencies ({matched.length})</span>
                  </span>
                  <Badge variant="outline" className="text-[10px] bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/20">
                    Ready
                  </Badge>
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {matched.length ? (
                    matched.map((s) => (
                      <Badge
                        key={s}
                        className="bg-emerald-500/10 hover:bg-emerald-500/15 text-emerald-800 dark:text-emerald-200 border border-emerald-500/30 text-xs px-2.5 py-1 gap-1.5 flex items-center transition-all cursor-default"
                      >
                        <Check className="w-3 h-3 text-emerald-600 dark:text-emerald-400" />
                        <span>{s}</span>
                      </Badge>
                    ))
                  ) : (
                    <span className="text-xs text-muted-foreground italic">
                      No direct skill match verified yet. Check the learning path below to acquire competencies.
                    </span>
                  )}
                </div>
              </div>

              {/* Missing Skills Gap */}
              <div className="p-3.5 rounded-xl border border-rose-500/20 bg-rose-500/[0.03] space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-rose-700 dark:text-rose-400 flex items-center gap-1.5">
                    <AlertCircle className="h-4 w-4 text-rose-500" />
                    <span>Identified Skill Gaps ({unmatched.length})</span>
                  </span>
                  <Badge variant="outline" className="text-[10px] bg-rose-500/10 text-rose-700 dark:text-rose-300 border-rose-500/20">
                    Requires Training
                  </Badge>
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {unmatched.length ? (
                    unmatched.map((s) => (
                      <Badge
                        key={s}
                        variant="outline"
                        className="border-rose-500/30 text-rose-700 dark:text-rose-300 text-xs px-2.5 py-1 bg-rose-500/5 hover:bg-rose-500/10 gap-1.5 flex items-center transition-all cursor-default"
                      >
                        <AlertCircle className="w-3 h-3 text-rose-500" />
                        <span>{s}</span>
                      </Badge>
                    ))
                  ) : (
                    <div className="flex items-center gap-2 text-xs font-semibold text-emerald-700 dark:text-emerald-300">
                      <Trophy className="w-4 h-4 text-emerald-500" />
                      <span>100% Skill Match! You possess all required technical skills for this project.</span>
                    </div>
                  )}
                </div>
              </div>

              {/* Roles Required */}
              {project.required_roles?.length > 0 && (
                <div className="pt-2 border-t border-border/50">
                  <span className="text-xs font-semibold text-muted-foreground mb-2 block">
                    Target Project Roles:
                  </span>
                  <div className="flex flex-wrap gap-2">
                    {project.required_roles.map((r) => (
                      <Badge key={r.role_name} variant="outline" className="text-xs py-1 px-2.5 bg-muted/60">
                        <Briefcase className="w-3 h-3 mr-1 text-muted-foreground" />
                        {r.role_name} ({r.role_level})
                      </Badge>
                    ))}
                  </div>
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* ── Section 2: Candidate Profile Snapshot ──────────────────────────── */}
        {profile && (
          <Card className="border border-primary/20 bg-card shadow-sm rounded-2xl overflow-hidden">
            <CardHeader className="pb-3 border-b border-border/50 bg-primary/[0.02]">
              <div className="flex items-center justify-between flex-wrap gap-2">
                <div className="flex items-center gap-2.5">
                  <div className="p-1.5 rounded-lg bg-primary/10 text-primary">
                    <Brain className="h-4 w-4" />
                  </div>
                  <div>
                    <CardTitle className="text-sm font-bold text-foreground">
                      Candidate Profile Snapshot — {user?.name || profile.name}
                    </CardTitle>
                    <CardDescription className="text-xs text-muted-foreground mt-0.5">
                      Evaluated through onboarding chatbot assessments and technical verification.
                    </CardDescription>
                  </div>
                </div>
                <Badge variant="outline" className="text-xs font-bold px-2.5 py-0.5 bg-primary/10 text-primary border-primary/30">
                  {profile.readiness || "High"} Readiness
                </Badge>
              </div>
            </CardHeader>
            <CardContent className="space-y-4 p-5 sm:p-6">
              {/* 3 Metric Score Tiles */}
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5">
                {/* Tile 1: Overall Score */}
                <div className="p-4 rounded-xl border border-border/80 bg-background/60 space-y-2">
                  <div className="flex items-center justify-between text-xs text-muted-foreground">
                    <span className="font-medium">Overall Rating</span>
                    <Award className="w-4 h-4 text-primary" />
                  </div>
                  <div className="flex items-baseline gap-1">
                    <span className="text-2xl font-black text-foreground">
                      {overallScore.toFixed(1)}
                    </span>
                    <span className="text-xs text-muted-foreground">/ 5.0</span>
                  </div>
                  <Progress value={(overallScore / 5) * 100} className="h-1.5" />
                  <p className="text-[10px] text-muted-foreground pt-0.5">Comprehensive readiness score</p>
                </div>

                {/* Tile 2: Tech Readiness */}
                <div className="p-4 rounded-xl border border-border/80 bg-background/60 space-y-2">
                  <div className="flex items-center justify-between text-xs text-muted-foreground">
                    <span className="font-medium">Tech Readiness</span>
                    <Code2 className="w-4 h-4 text-emerald-500" />
                  </div>
                  <div className="flex items-baseline gap-1">
                    <span className="text-2xl font-black text-foreground">
                      {techReadiness.toFixed(1)}
                    </span>
                    <span className="text-xs text-muted-foreground">/ 5.0</span>
                  </div>
                  <Progress value={(techReadiness / 5) * 100} className="h-1.5" />
                  <p className="text-[10px] text-muted-foreground pt-0.5">Core coding & framework mastery</p>
                </div>

                {/* Tile 3: Domain Knowledge */}
                <div className="p-4 rounded-xl border border-border/80 bg-background/60 space-y-2">
                  <div className="flex items-center justify-between text-xs text-muted-foreground">
                    <span className="font-medium">Domain Knowledge</span>
                    <Building2 className="w-4 h-4 text-blue-500" />
                  </div>
                  <div className="flex items-baseline gap-1">
                    <span className="text-2xl font-black text-foreground">
                      {domainKnowledge.toFixed(1)}
                    </span>
                    <span className="text-xs text-muted-foreground">/ 5.0</span>
                  </div>
                  <Progress value={(domainKnowledge / 5) * 100} className="h-1.5" />
                  <p className="text-[10px] text-muted-foreground pt-0.5">Industry & domain architecture</p>
                </div>
              </div>

              {/* Role Summary Note */}
              {profile.current_role_summary && (
                <div className="p-3.5 rounded-xl bg-muted/40 border border-border/60 text-xs text-muted-foreground leading-relaxed">
                  <strong className="text-foreground mr-1.5">Professional Background:</strong>
                  {profile.current_role_summary}
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {/* ── Section 3: AI Learning Path & Recommendations ─────────────────── */}
        <div id="ai-learning-section" className="space-y-4 pt-2">
          <div className="flex items-center justify-between border-b border-border/80 pb-3 flex-wrap gap-2">
            <div className="flex items-center gap-2.5">
              <div className="p-1.5 rounded-lg bg-primary/10 text-primary">
                <Sparkles className="h-4 w-4" />
              </div>
              <div>
                <h2 className="text-base sm:text-lg font-bold text-foreground">
                  AI Professional Tutor & Skill Upskilling Guide
                </h2>
                <p className="text-xs text-muted-foreground">
                  Personalized 3-tier practical learning path and vetted courses evaluated in real-time.
                </p>
              </div>
            </div>

            <Tabs value={activeTab} onValueChange={setActiveTab} className="w-auto">
              <TabsList className="h-8 p-0.5 bg-muted">
                <TabsTrigger value="all" className="text-xs px-2.5 py-1 cursor-pointer">
                  All Resources
                </TabsTrigger>
                <TabsTrigger value="courses" className="text-xs px-2.5 py-1 cursor-pointer">
                  Famous Online Courses (Free/Paid)
                </TabsTrigger>
                <TabsTrigger value="path" className="text-xs px-2.5 py-1 cursor-pointer">
                  AI Tutor Roadmap
                </TabsTrigger>
              </TabsList>
            </Tabs>
          </div>

          {/* Tab: All Resources (Starts with Online Courses & YouTube Playlists, then Task Roadmap) */}
          {activeTab === "all" && (
            <div className="space-y-6">
              <RecommendedCoursesBlock projectId={project.project_id} missingSkills={unmatched} />
              <LearningPathBlock projectId={project.project_id} />
            </div>
          )}

          {/* Tab: Courses First */}
          {activeTab === "courses" && (
            <div>
              <RecommendedCoursesBlock projectId={project.project_id} missingSkills={unmatched} />
            </div>
          )}

          {/* Tab: Learning Path Only */}
          {activeTab === "path" && (
            <div>
              <LearningPathBlock projectId={project.project_id} />
            </div>
          )}
        </div>

      </main>
    </div>
  );
}
