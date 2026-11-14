import { LucideIcon } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { cn } from "@/lib/utils";

interface DashboardCardProps {
  title: string;
  description: string;
  icon: LucideIcon;
  onClick?: () => void;
}

export function DashboardCard({ title, description, icon: Icon, onClick }: DashboardCardProps) {
  return (
    <Card
      className={cn(
        "group cursor-pointer h-full",
        "bg-card/75 backdrop-blur-md border border-cyan-500/20",
        "shadow-[0_4px_25px_-5px_rgba(14,165,233,0.12)] hover:shadow-[0_0_35px_-5px_rgba(56,189,248,0.3)]",
        "transition-all duration-300 ease-out",
        "hover:scale-[1.02] hover:border-cyan-400/50",
        "hover:bg-card/90"
      )}
      onClick={onClick}
    >
      <CardContent className="flex flex-col items-center justify-center h-full p-8 gap-6">
        <div
          className={cn(
            "w-20 h-20 rounded-2xl flex items-center justify-center",
            "bg-cyan-500/10 border border-cyan-400/30",
            "shadow-[0_0_20px_rgba(56,189,248,0.2)]",
            "transition-all duration-300 ease-out",
            "group-hover:scale-110 group-hover:rotate-3 group-hover:border-cyan-400/60 group-hover:shadow-[0_0_30px_rgba(56,189,248,0.4)]"
          )}
        >
          <Icon className="w-10 h-10 text-cyan-400 transition-colors duration-300" />
        </div>

        <div className="text-center space-y-2">
          <h3 className="text-xl font-bold text-foreground tracking-tight group-hover:text-cyan-300 transition-colors">
            {title}
          </h3>
          <p className="text-sm text-muted-foreground">{description}</p>
        </div>
      </CardContent>
    </Card>
  );
}
