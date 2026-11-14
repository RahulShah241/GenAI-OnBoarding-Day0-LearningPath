import { useState, useEffect } from "react";
import { Data } from "@/store/Data";
import { useNavigate } from "react-router-dom";
import { Lock, AlertCircle, Eye, EyeOff, Shield, Check, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent } from "@/components/ui/card";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const login = Data((state) => state.login);
  const isLoading = Data((state) => state.isLoading);
  const loginError = Data((state) => state.loginError);
  const user = Data((state) => state.user);
  const token = Data((state) => state.token);
  const navigate = useNavigate();

  // Already authenticated → redirect cleanly via useEffect
  useEffect(() => {
    const valid = Data.getState().isSessionValid();
    if (valid && user) {
      if (user.role === "ADMIN") navigate("/admin", { replace: true });
      else if (user.role === "HR") navigate("/hr", { replace: true });
      else navigate("/employee", { replace: true });
    }
  }, [user, navigate]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const ok = await login(email, password);
    if (!ok) return;
    const currentUser = Data.getState().user;
    if (currentUser) {
      if (currentUser.role === "ADMIN") navigate("/admin", { replace: true });
      else if (currentUser.role === "HR") navigate("/hr", { replace: true });
      else navigate("/employee", { replace: true });
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <Card className="w-full max-w-md shadow-[0_0_50px_-10px_rgba(14,165,233,0.25)] border border-cyan-500/30 bg-card/75 backdrop-blur-xl rounded-2xl">
        <CardContent className="p-8">
          <div className="text-center mb-6">
            <div className="mx-auto w-14 h-14 rounded-2xl bg-cyan-500/15 border border-cyan-500/30 flex items-center justify-center mb-4 shadow-[0_0_20px_rgba(56,189,248,0.3)]">
              <Lock className="w-6 h-6 text-cyan-400" />
            </div>
            <h2 className="text-2xl font-black tracking-tight text-foreground">Sign In</h2>
            <p className="text-xs text-muted-foreground mt-1 tracking-wide">
              TalentForge AI · Autonomous Workforce Matching
            </p>
          </div>

          {loginError && (
            <div className="mb-4 p-3 rounded-lg bg-destructive/15 border border-destructive/30 text-rose-300 flex items-center gap-2">
              <AlertCircle className="w-4 h-4 flex-shrink-0" />
              <span className="text-sm">{loginError}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            <Input
              type="email"
              placeholder="Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              disabled={isLoading}
              autoComplete="username"
              className="bg-muted/40 border-border/80 focus:border-cyan-400/60 focus:ring-cyan-500/20"
            />
            <div className="relative">
              <Input
                type={showPassword ? "text" : "password"}
                placeholder="Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                disabled={isLoading}
                autoComplete="current-password"
                className="bg-muted/40 border-border/80 focus:border-cyan-400/60 focus:ring-cyan-500/20"
              />
              <button
                type="button"
                className="absolute right-3 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-cyan-400 transition-colors"
                onClick={() => setShowPassword(!showPassword)}
                tabIndex={-1}
              >
                {showPassword ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
              </button>
            </div>
            <Button
              type="submit"
              className="w-full cursor-pointer bg-gradient-to-r from-cyan-500 via-blue-600 to-indigo-600 hover:from-cyan-400 hover:via-blue-500 hover:to-indigo-500 text-white font-semibold py-2.5 shadow-[0_0_20px_rgba(14,165,233,0.35)] transition-all duration-300"
              disabled={isLoading}
            >
              {isLoading
                ? <><Loader2 className="w-4 h-4 mr-2 animate-spin" />Authenticating…</>
                : "Enter Platform"
              }
            </Button>
          </form>

          <div className="mt-6 p-4 rounded-lg bg-muted border border-border">
            <p className="text-sm font-medium mb-2">Test Accounts</p>
            <div className="space-y-1 text-xs text-muted-foreground">
              <p><strong>Admin:</strong> admin@aionboarding.com / admin123</p>
              <p><strong>HR:</strong> hr@aionboarding.com / hr123</p>
              <p><strong>Employee:</strong> rahul@aionboarding.com / e001123</p>
            </div>
          </div>

          <div className="flex justify-center gap-4 mt-4 text-[11px] text-muted-foreground">
            <span className="flex items-center gap-1"><Shield className="w-3 h-3 text-cyan-400" /> Neural Security</span>
            <span className="flex items-center gap-1"><Check className="w-3 h-3 text-emerald-400" /> RBAC Enforced</span>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
