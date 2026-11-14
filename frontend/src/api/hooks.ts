import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import type { ProjectDescription, ProjectSummary } from "@/types/Project";
import type { Employee } from "@/types/Employee";
import type { EmployeeResponse } from "@/types/ChatData";
import type { EmployeeProfile } from "@/api/api";
import { Data } from "@/store/Data";

const BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:8000";

// ─── Central authenticated fetch ─────────────────────────────────────────────
async function authFetch(url: string, init: RequestInit = {}): Promise<Response> {
  const headers = Data.getState().getAuthHeaders();
  const merged = { ...init, headers: { ...headers, ...(init.headers ?? {}) } };
  const res = await fetch(url, merged);
  if (res.status === 401) {
    Data.getState().logout();
  }
  return res;
}

async function checked<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    throw new Error(body?.detail ?? `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

// ─── Projects ─────────────────────────────────────────────────────────────────

export function useProjects() {
  return useQuery<ProjectSummary[]>({
    queryKey: ["projects", "summary"],
    queryFn: () => authFetch(`${BASE}/projects`).then((r) => checked<ProjectSummary[]>(r)),
    retry: 1,
    staleTime: 30_000,
  });
}

export function useProjectsFull() {
  return useQuery<ProjectDescription[]>({
    queryKey: ["projects", "full"],
    queryFn: () => authFetch(`${BASE}/projectsDescrition`).then((r) => checked<ProjectDescription[]>(r)),
    retry: 1,
    staleTime: 30_000,
  });
}

export function useProjectById(id: string) {
  return useQuery<ProjectDescription>({
    queryKey: ["project", id],
    queryFn: () => authFetch(`${BASE}/projects/${id}`).then((r) => checked<ProjectDescription>(r)),
    enabled: !!id,
    retry: 1,
  });
}

export function useCreateProject() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (payload: Omit<ProjectDescription, "project_id">) =>
      authFetch(`${BASE}/project`, { method: "POST", body: JSON.stringify(payload) }).then((r) =>
        checked<{ message: string; project_id: string }>(r)
      ),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["projects"] }),
  });
}

// ─── Employees ────────────────────────────────────────────────────────────────

export function useEmployees() {
  return useQuery<Employee[]>({
    queryKey: ["employees"],
    queryFn: () => authFetch(`${BASE}/employees`).then((r) => checked<Employee[]>(r)),
    retry: 1,
    staleTime: 30_000,
  });
}

export function useEmployee(id: string | undefined) {
  return useQuery<Employee>({
    queryKey: ["employee", id],
    queryFn: () => authFetch(`${BASE}/employees/${id}`).then((r) => checked<Employee>(r)),
    enabled: !!id,
    retry: 1,
    staleTime: 30_000,
  });
}

export function useEmployeeChatData(id: string | undefined) {
  return useQuery<EmployeeResponse>({
    queryKey: ["employee-chat", id],
    queryFn: () => authFetch(`${BASE}/employees/chatdata/${id}`).then((r) => checked<EmployeeResponse>(r)),
    enabled: !!id,
    retry: 1,
    staleTime: 30_000,
  });
}

// ─── Profiles ─────────────────────────────────────────────────────────────────

export function useEmployeeProfile(employeeId: string | undefined) {
  return useQuery<EmployeeProfile>({
    queryKey: ["employee-profile", employeeId],
    queryFn: () =>
      authFetch(`${BASE}/employee/profile/${employeeId}`).then((r) =>
        checked<EmployeeProfile>(r)
      ),
    enabled: !!employeeId,
    retry: 1,
    staleTime: 60_000,
  });
}

export function useAllProfiles() {
  return useQuery<EmployeeProfile[]>({
    queryKey: ["hr-profiles"],
    queryFn: () =>
      authFetch(`${BASE}/hr/employee-profiles`).then((r) =>
        checked<EmployeeProfile[]>(r)
      ),
    retry: 1,
    staleTime: 30_000,
  });
}

// ─── Suggested employees per project ─────────────────────────────────────────

export interface SuggestedEmployee extends Employee {
  match_percentage: number;
  matched_skills: string[];
  missing_skills: string[];
}

export function useSuggestedEmployeesById(projectId: string) {
  return useQuery<SuggestedEmployee[]>({
    queryKey: ["suggestedEmployees", projectId],
    queryFn: () =>
      authFetch(`${BASE}/projects/${projectId}/suggested-employees`).then((r) =>
        checked<SuggestedEmployee[]>(r)
      ),
    enabled: !!projectId,
  });
}

// ─── Auth — register (ADMIN only) ────────────────────────────────────────────

export interface RegisterPayload {
  employee_id: string;
  name: string;
  email: string;
  password: string;
  role: "EMPLOYEE" | "HR" | "ADMIN";
  skills: string[];
  experience: number;
  status: string;
  designation?: string;
  department?: string;
}

export function useRegisterUser() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (payload: RegisterPayload) =>
      authFetch(`${BASE}/auth/register`, { method: "POST", body: JSON.stringify(payload) }).then((r) =>
        checked<Employee>(r)
      ),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["employees"] }),
  });
}

// ─── Auth — change password ───────────────────────────────────────────────────

export function useChangePassword() {
  return useMutation({
    mutationFn: (payload: { current_password: string; new_password: string }) =>
      authFetch(`${BASE}/auth/change-password`, { method: "POST", body: JSON.stringify(payload) }).then((r) =>
        checked<{ message: string }>(r)
      ),
  });
}

// ─── Auth — update user (ADMIN only) ──────────────────────────────────────────

export interface UpdateUserPayload {
  employee_id: string;
  name?: string;
  email?: string;
  password?: string;
  role?: "EMPLOYEE" | "HR" | "ADMIN";
  skills?: string[];
  experience?: number;
  status?: string;
  designation?: string;
  department?: string;
}

export function useUpdateUser() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ employee_id, ...payload }: UpdateUserPayload) =>
      authFetch(`${BASE}/employees/${employee_id}`, { method: "PUT", body: JSON.stringify(payload) }).then((r) =>
        checked<Employee>(r)
      ),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["employees"] }),
  });
}

// ─── Real-Time RAG & CAG Evaluation Types ─────────────────────────────────────

export interface MajorMetricItem {
  name: string;
  score: number;
  description: string;
}

export interface MajorRAGASMetrics {
  answer_relevancy: MajorMetricItem;
  faithfulness: MajorMetricItem;
  context_precision: MajorMetricItem;
  context_recall: MajorMetricItem;
}

export interface RAGTriadScores {
  context_relevance: number;
  faithfulness: number;
  answer_relevance: number;
  triad_composite: number;
  context_precision?: number;
  context_recall?: number;
  answer_relevancy?: number;
}

export interface RAGEvaluationMetrics {
  skill_coverage: number;
  schema_adherence: number;
  total_gap_skills?: number;
  covered_skills?: string[];
  uncovered_skills?: string[];
  practical_demo_coverage?: number;
  total_tiers?: number;
  hallucination_detected?: boolean;
}

export interface RAGEvaluationDetails {
  evaluated_at: string;
  source: "cag_cache_hit" | "llm_generation" | string;
  latency_ms: number;
  tokens_saved: number;
  cost_saved_usd: number;
  composite_score: number;
  ragas_score?: number;
  grade: "Excellent" | "Good" | "Needs Improvement" | string;
  passed: boolean;
  major_metrics?: MajorRAGASMetrics;
  rag_triad: RAGTriadScores;
  metrics: RAGEvaluationMetrics;
  insights: string[];
}

// ─── Project Recommended Courses (LLM) ────────────────────────────────────────

export interface RecommendedCourse {
  skill: string;
  course_title: string;
  url: string;
  platform: string;
  pricing?: "Free" | "Paid" | "Free / Freemium" | string;
  type?: "YouTube Playlist" | "Full Video Course" | "Specialization" | "Interactive Tutorial" | string;
  description?: string;
}

export interface RecommendedCoursesResponse {
  project_id: string;
  gap_skills: string[];
  recommended_courses: RecommendedCourse[];
  evaluation?: RAGEvaluationDetails;
}

export function useProjectRecommendedCourses(
  projectId: string | undefined,
  missingSkills?: string[]
) {
  const queryStr =
    missingSkills && missingSkills.length > 0
      ? `?missing_skills=${encodeURIComponent(missingSkills.join(","))}`
      : "";

  return useQuery<RecommendedCoursesResponse>({
    queryKey: ["project-courses", projectId, missingSkills?.join(",")],
    queryFn: () =>
      authFetch(`${BASE}/projects/${projectId}/recommended-courses${queryStr}`).then((r) =>
        checked<RecommendedCoursesResponse>(r)
      ),
    enabled: !!projectId && (missingSkills === undefined || missingSkills.length > 0),
    staleTime: 5 * 60 * 1000,
  });
}

// ─── AI Professional Tutor Learning Path ──────────────────────────────────────

export interface PracticalDemo {
  title: string;
  code_snippet: string;
  hands_on_task: string;
}

export interface LearningTier {
  tier_name: string;
  priority: "High" | "Medium" | "Low" | string;
  skill_name: string;
  required_frameworks: string[];
  estimated_duration: string;
  learning_objectives: string[];
  practical_demo: PracticalDemo;
}

export interface LearningPathResponse {
  api_available: boolean;
  warning_message?: string;
  project_id?: string;
  project_name?: string;
  tutor_summary?: string;
  learning_tiers?: LearningTier[];
  evaluation?: RAGEvaluationDetails;
  cag_cached?: boolean;
}

export function useProjectLearningPath(projectId: string | undefined) {
  return useQuery<LearningPathResponse>({
    queryKey: ["project-learning-path", projectId],
    queryFn: () =>
      authFetch(`${BASE}/projects/${projectId}/learning-path`).then((r) =>
        checked<LearningPathResponse>(r)
      ),
    enabled: !!projectId,
    staleTime: 5 * 60 * 1000,
  });
}
