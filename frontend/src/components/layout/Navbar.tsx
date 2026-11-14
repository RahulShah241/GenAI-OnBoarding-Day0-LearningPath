import { Shield } from "lucide-react";
import LogoutButton from "./LogoutButton";

const Navbar = () => (
  <header className="bg-card/75 backdrop-blur-md border-b border-border/80 shadow-[0_4px_25px_-5px_rgba(14,165,233,0.15)] sticky top-0 z-50">
    <div className="px-6 py-3.5 flex items-center justify-between">
      <div className="flex items-center gap-3">
        <div className="w-10 h-10 rounded-xl border border-cyan-400/30 bg-gradient-to-br from-cyan-500/20 via-blue-600/30 to-indigo-600/20 flex items-center justify-center text-cyan-300 shadow-[0_0_15px_rgba(56,189,248,0.25)]">
          <Shield className="w-5 h-5 text-cyan-400" />
        </div>
        <div className="flex items-center gap-2.5">
          <h1 className="text-lg font-bold text-foreground tracking-tight">TalentForge</h1>
          <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full border border-cyan-500/30 bg-cyan-500/10 text-cyan-300 tracking-wider">
            AI PLATFORM
          </span>
        </div>
      </div>
      <LogoutButton />
    </div>
  </header>
);

export default Navbar;
