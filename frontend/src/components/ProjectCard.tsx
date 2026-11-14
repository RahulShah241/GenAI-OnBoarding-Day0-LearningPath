import { ProjectDescription, ProjectSummary } from "@/types/Project";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface Props {
  project: ProjectSummary;
  onClick: () => void;
}

export function ProjectCard({ project, onClick }: Props) {
  return (
    <Card
      onClick={onClick}
      className="cursor-pointer border border-cyan-500/20 bg-card/75 backdrop-blur-md hover:border-cyan-400/50 hover:shadow-[0_0_25px_-5px_rgba(14,165,233,0.25)] transition-all duration-300 rounded-2xl"
    >
      <CardContent className="p-5">
        <h3 className="text-lg font-semibold text-foreground">
          {project.project_name}
        </h3>
        <p className="text-sm text-muted-foreground mt-1">{project.domain}</p>

        <Badge variant="secondary" className="mt-3">
          {project.current_status}
        </Badge>
      </CardContent>
    </Card>
  );
}
