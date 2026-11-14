import { Data } from "@/store/Data";
import { LogOut, User } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useNavigate } from "react-router-dom";
import { Badge } from "@/components/ui/badge";

const ROLE_COLORS: Record<string, string> = {
  ADMIN: "bg-destructive/20 text-rose-300 border border-destructive/40 shadow-[0_0_10px_rgba(244,63,94,0.2)]",
  HR: "bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-[0_0_10px_rgba(6,182,212,0.2)]",
  EMPLOYEE: "bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 shadow-[0_0_10px_rgba(16,185,129,0.2)]",
};

export default function LogoutButton() {
  const user = Data((state) => state.user);
  const logout = Data((state) => state.logout);
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <div className="flex items-center gap-4">
      {user && (
        <div className="hidden md:flex items-center gap-3 bg-muted/60 backdrop-blur-sm border border-border/80 py-1.5 px-3.5 rounded-xl shadow-inner">
          <div className="w-8 h-8 rounded-full bg-primary/20 border border-primary/40 flex items-center justify-center text-primary shadow-[0_0_10px_rgba(14,165,233,0.3)]">
            <User className="w-4 h-4" />
          </div>
          <div className="flex flex-col">
            <span className="text-sm font-semibold text-foreground tracking-tight">{user.name}</span>
            <span className="text-[11px] text-muted-foreground">{user.email}</span>
          </div>
          <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wider ${ROLE_COLORS[user.role] ?? "bg-muted text-muted-foreground"}`}>
            {user.role}
          </span>
        </div>
      )}
      <Button
        onClick={handleLogout}
        variant="destructive"
        className="flex items-center gap-2 cursor-pointer transition-all duration-200 hover:shadow-[0_0_15px_rgba(239,68,68,0.3)]"
      >
        <LogOut className="w-4 h-4" />
        <span className="hidden md:inline font-medium">Logout</span>
      </Button>
    </div>
  );
}
