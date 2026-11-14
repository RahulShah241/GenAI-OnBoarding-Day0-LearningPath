import { FolderPlus, FolderOpen, Users, UserCheck, Brain } from "lucide-react";
import { DashboardCard } from "@/components/DashboardCard";
import { toast } from "sonner";
import { useNavigate } from "react-router-dom";
import { useProjects, useEmployees, useAllProfiles } from "@/api/hooks";
import { Card, CardContent } from "@/components/ui/card";

const actions = [
  { title: "Add Project", description: "Create a new project and assign team members", icon: FolderPlus, route: "/hr/add-project" },
  { title: "View Projects", description: "Browse and manage all active projects", icon: FolderOpen, route: "/hr/projects" },
  { title: "View Employees", description: "Access employee directory and details", icon: Users, route: "/hr/employees" },
  { title: "Employee Profiles", description: "View AI-assessed profiles and readiness scores", icon: Brain, route: "/hr/profiles" },
];

export default function HRDashboard() {
  const navigate = useNavigate();
  const { data: projects = [] } = useProjects();
  const { data: employees = [] } = useEmployees();
  const { data: profiles = [] } = useAllProfiles();

  const highReadiness = profiles.filter((p) => p.readiness === "High").length;
  const avgScore = profiles.length
    ? (profiles.reduce((s, p) => s + p.overall_score, 0) / profiles.length).toFixed(1)
    : "—";

  const stats = [
    { label: "Total Projects", value: projects.length },
    { label: "Open Projects", value: projects.filter((p) => p.current_status?.toLowerCase() === "open").length },
    { label: "Total Employees", value: employees.length },
    { label: "On Bench", value: employees.filter((e) => e.status === "Bench").length },
    { label: "Profiles Generated", value: profiles.length },
    { label: "High Readiness", value: highReadiness },
    { label: "Avg Assessment Score", value: avgScore },
    { label: "Allocated", value: employees.filter((e) => e.status === "Allocated").length },
  ];

  return (
    <div className="flex flex-col h-full bg-transparent">
      <header className="px-8 py-6 bg-card/75 backdrop-blur-md border-b border-border/80 shadow-sm">
        <div className="max-w-7xl mx-auto">
          <h1 className="text-2xl font-black tracking-tight text-foreground flex items-center gap-2">
            <span>HR Operations Control</span>
            <span className="text-xs px-2 py-0.5 rounded-full border border-cyan-500/40 bg-cyan-500/10 text-cyan-300 font-semibold tracking-wider">
              REAL-TIME
            </span>
          </h1>
          <p className="text-muted-foreground text-sm mt-1">
            Manage projects, employee allocations, and AI deployment readiness
          </p>
        </div>
      </header>

      <main className="flex-1 p-8 space-y-8">
        <div className="max-w-7xl mx-auto space-y-8">

          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {stats.map((s) => (
              <Card
                key={s.label}
                className="border border-cyan-500/20 bg-card/75 backdrop-blur-md shadow-sm hover:border-cyan-400/40 hover:shadow-[0_0_25px_-5px_rgba(14,165,233,0.2)] transition-all duration-300"
              >
                <CardContent className="p-4 text-center">
                  <p className="text-2xl font-black text-cyan-400">{s.value}</p>
                  <p className="text-xs text-muted-foreground mt-1 font-medium">{s.label}</p>
                </CardContent>
              </Card>
            ))}
          </div>

          {/* Actions */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            {actions.map((item) => (
              <DashboardCard
                key={item.route}
                title={item.title}
                description={item.description}
                icon={item.icon}
                onClick={() => { toast.success(`Navigating to ${item.title}`); navigate(item.route); }}
              />
            ))}
          </div>
        </div>
      </main>

      <footer className="px-8 py-4 border-t border-border/80 bg-card/75 backdrop-blur-md">
        <p className="text-xs text-muted-foreground text-center">© 2026 TalentForge AI · Neural Workforce Management</p>
      </footer>
    </div>
  );
}
