import { useState } from "react";
import { useProjectRecommendedCourses, type RecommendedCourse } from "@/api/hooks";
import {
  BookOpen,
  ExternalLink,
  Sparkles,
  PlayCircle,
  Video,
  Award,
  DollarSign,
  Gift,
  CheckCircle2,
  Filter,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import RAGEvaluationCard from "@/components/RAGEvaluationCard";

interface RecommendedCoursesBlockProps {
  projectId: string;
  missingSkills?: string[];
  defaultExpanded?: boolean;
}

export default function RecommendedCoursesBlock({
  projectId,
  missingSkills,
  defaultExpanded = true,
}: RecommendedCoursesBlockProps) {
  const { data, isLoading } = useProjectRecommendedCourses(projectId, missingSkills);
  const [filterType, setFilterType] = useState<"all" | "free" | "paid">("all");

  if (isLoading) return null;

  const courses: RecommendedCourse[] = data?.recommended_courses ?? [];

  if (!courses || courses.length === 0) {
    return null;
  }

  const filteredCourses = courses.filter((c) => {
    const isFree =
      (c.pricing && (c.pricing.toLowerCase().includes("free") || c.pricing.toLowerCase().includes("freemium"))) ||
      (c.platform && (c.platform.toLowerCase().includes("youtube") || c.platform.toLowerCase().includes("freecodecamp")));
    if (filterType === "free") return isFree;
    if (filterType === "paid") return !isFree;
    return true;
  });

  const freeCount = courses.filter((c) =>
    (c.pricing && (c.pricing.toLowerCase().includes("free") || c.pricing.toLowerCase().includes("freemium"))) ||
    (c.platform && (c.platform.toLowerCase().includes("youtube") || c.platform.toLowerCase().includes("freecodecamp")))
  ).length;
  const paidCount = courses.length - freeCount;

  return (
    <div className="rounded-2xl border border-cyan-500/25 bg-card/85 backdrop-blur-md p-4 sm:p-5 my-4 space-y-4 shadow-xl">
      {/* ── Header ────────────────────────────────────────────────────────── */}
      <div className="flex items-center justify-between gap-3 flex-wrap border-b border-border/60 pb-3.5">
        <div className="space-y-1">
          <div className="flex items-center gap-2 text-primary font-bold text-sm sm:text-base">
            <div className="p-1.5 rounded-lg bg-primary/10 text-primary">
              <BookOpen className="w-4 h-4 text-primary" />
            </div>
            <span>Curated Online Courses & YouTube Playlists</span>
            <Badge
              variant="outline"
              className="text-[10px] font-semibold bg-primary/10 text-primary border-primary/30 uppercase tracking-wider gap-1"
            >
              <Sparkles className="w-3 h-3" />
              <span>{courses.length} Resources</span>
            </Badge>
          </div>
          <p className="text-xs text-muted-foreground">
            Famous online courses and popular YouTube playlists with Free/Paid options to bridge required project skills.
          </p>
        </div>

        {/* Filter Pills */}
        <div className="flex items-center gap-1.5 bg-muted/60 p-1 rounded-xl border border-border/50 text-xs">
          <button
            type="button"
            onClick={() => setFilterType("all")}
            className={`px-2.5 py-1 rounded-lg font-semibold transition-all cursor-pointer ${
              filterType === "all"
                ? "bg-primary text-primary-foreground shadow-xs"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            All ({courses.length})
          </button>
          <button
            type="button"
            onClick={() => setFilterType("free")}
            className={`px-2.5 py-1 rounded-lg font-semibold transition-all flex items-center gap-1 cursor-pointer ${
              filterType === "free"
                ? "bg-emerald-600 text-white shadow-xs"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
            <span>Free & YouTube ({freeCount})</span>
          </button>
          <button
            type="button"
            onClick={() => setFilterType("paid")}
            className={`px-2.5 py-1 rounded-lg font-semibold transition-all flex items-center gap-1 cursor-pointer ${
              filterType === "paid"
                ? "bg-amber-600 text-white shadow-xs"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            <span className="w-1.5 h-1.5 rounded-full bg-amber-400" />
            <span>Paid ({paidCount})</span>
          </button>
        </div>
      </div>

      {/* Live RAG & CAG Evaluation Audit Card */}
      {data?.evaluation && (
        <RAGEvaluationCard
          evaluation={data.evaluation}
          targetTitle="Online Courses & YouTube Playlists"
          defaultExpanded={false}
        />
      )}

      {/* Courses Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5">
        {filteredCourses.map((c, idx) => {
          const isYouTube =
            c.platform?.toLowerCase().includes("youtube") ||
            c.type?.toLowerCase().includes("youtube") ||
            c.url.includes("youtube.com") ||
            c.url.includes("youtu.be");

          const isFree =
            (c.pricing && (c.pricing.toLowerCase().includes("free") || c.pricing.toLowerCase().includes("freemium"))) ||
            isYouTube ||
            c.platform?.toLowerCase().includes("freecodecamp");

          const platformName = c.platform || (isYouTube ? "YouTube" : "Online Resource");
          const pricingText = c.pricing || (isFree ? "Free" : "Paid");

          return (
            <div
              key={idx}
              className={`p-4 rounded-xl border transition-all duration-200 bg-card/90 flex flex-col justify-between space-y-3 shadow-sm hover:shadow-md ${
                isYouTube
                  ? "border-red-500/25 hover:border-red-500/50"
                  : isFree
                  ? "border-emerald-500/25 hover:border-emerald-500/50"
                  : "border-cyan-500/25 hover:border-cyan-500/50"
              }`}
            >
              <div className="space-y-2">
                {/* Top Badges */}
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <div className="flex items-center gap-1.5 flex-wrap">
                    <Badge
                      variant="secondary"
                      className="font-semibold text-xs bg-primary/10 text-primary border border-primary/25"
                    >
                      {c.skill}
                    </Badge>

                    {/* Platform Badge */}
                    <span
                      className={`text-[10px] font-bold px-2 py-0.5 rounded-md flex items-center gap-1 border ${
                        isYouTube
                          ? "bg-red-500/10 text-red-600 dark:text-red-400 border-red-500/30"
                          : "bg-muted text-foreground border-border/60"
                      }`}
                    >
                      {isYouTube ? (
                        <PlayCircle className="w-3 h-3 text-red-500" />
                      ) : (
                        <Video className="w-3 h-3 text-muted-foreground" />
                      )}
                      <span>{platformName}</span>
                    </span>
                  </div>

                  {/* Free vs Paid Pricing Badge */}
                  <Badge
                    variant="outline"
                    className={`text-[11px] font-bold px-2.5 py-0.5 rounded-full flex items-center gap-1 border ${
                      isFree
                        ? "bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border-emerald-500/30"
                        : "bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/30"
                    }`}
                  >
                    {isFree ? (
                      <Gift className="w-3 h-3 text-emerald-500" />
                    ) : (
                      <DollarSign className="w-3 h-3 text-amber-500" />
                    )}
                    <span>{pricingText}</span>
                  </Badge>
                </div>

                {/* Course Title */}
                <h4 className="text-sm font-bold text-foreground leading-snug line-clamp-2">
                  {c.course_title}
                </h4>

                {/* Course Type tag */}
                {c.type && (
                  <span className="inline-block text-[10px] text-muted-foreground uppercase font-semibold tracking-wider">
                    • {c.type}
                  </span>
                )}

                {/* Description */}
                {c.description && (
                  <p className="text-xs text-muted-foreground line-clamp-2 leading-relaxed pt-0.5">
                    {c.description}
                  </p>
                )}
              </div>

              {/* Action Button */}
              <a
                href={c.url}
                target="_blank"
                rel="noopener noreferrer"
                className={`inline-flex items-center justify-between w-full pt-2.5 border-t border-border/50 text-xs font-semibold transition-all cursor-pointer group ${
                  isYouTube
                    ? "text-red-500 hover:text-red-600 dark:hover:text-red-400"
                    : isFree
                    ? "text-emerald-500 hover:text-emerald-600 dark:hover:text-emerald-400"
                    : "text-primary hover:text-primary/80"
                }`}
              >
                <span className="flex items-center gap-1.5">
                  {isYouTube ? (
                    <>
                      <PlayCircle className="w-3.5 h-3.5" />
                      <span>Watch YouTube Playlist</span>
                    </>
                  ) : (
                    <>
                      <ExternalLink className="w-3.5 h-3.5" />
                      <span>{isFree ? "Start Free Course" : "Enroll Online"}</span>
                    </>
                  )}
                </span>
                <ExternalLink className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition-transform" />
              </a>
            </div>
          );
        })}
      </div>
    </div>
  );
}
