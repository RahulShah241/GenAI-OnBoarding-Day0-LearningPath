import React, { useEffect, useRef } from "react";

interface Particle {
  x: number;
  y: number;
  vx: number;
  vy: number;
  radius: number;
  baseRadius: number;
  color: string;
  glowColor: string;
  alpha: number;
  pulseSpeed: number;
  pulseAngle: number;
}

interface PulsePacket {
  fromIndex: number;
  toIndex: number;
  progress: number;
  speed: number;
}

const DOT_PALETTE = [
  { color: "#38bdf8", glow: "rgba(56, 189, 248, 0.8)" },  // Cyan-400
  { color: "#60a5fa", glow: "rgba(96, 165, 250, 0.8)" },  // Blue-400
  { color: "#2563eb", glow: "rgba(37, 99, 235, 0.7)" },   // Blue-600
  { color: "#818cf8", glow: "rgba(129, 140, 248, 0.7)" }, // Indigo-400
  { color: "#00f0ff", glow: "rgba(0, 240, 255, 0.9)" },   // Neon Cyan
];

export default function FuturisticBackground() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animationFrameId: number;
    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = window.innerHeight);

    // Mouse coordinates (with damping)
    const mouse = {
      x: -1000,
      y: -1000,
      active: false,
      radius: 170,
    };

    // Calculate particle count dynamically based on screen resolution
    const calculateCount = () => {
      const area = width * height;
      const count = Math.floor(area / 15000);
      return Math.min(Math.max(count, 45), 110);
    };

    let particles: Particle[] = [];
    let packets: PulsePacket[] = [];

    const initParticles = () => {
      const count = calculateCount();
      particles = [];
      for (let i = 0; i < count; i++) {
        const pChoice = DOT_PALETTE[Math.floor(Math.random() * DOT_PALETTE.length)];
        const baseRadius = Math.random() * 1.6 + 1.2;
        particles.push({
          x: Math.random() * width,
          y: Math.random() * height,
          vx: (Math.random() - 0.5) * 0.45,
          vy: (Math.random() - 0.5) * 0.45,
          radius: baseRadius,
          baseRadius,
          color: pChoice.color,
          glowColor: pChoice.glow,
          alpha: Math.random() * 0.5 + 0.4,
          pulseSpeed: Math.random() * 0.025 + 0.015,
          pulseAngle: Math.random() * Math.PI * 2,
        });
      }
    };

    initParticles();

    // Spawn occasional data pulse packets
    const spawnPacket = () => {
      if (particles.length < 2 || packets.length >= 8) return;
      const i1 = Math.floor(Math.random() * particles.length);
      // Find a near neighbor
      for (let j = 0; j < particles.length; j++) {
        if (i1 === j) continue;
        const dx = particles[i1].x - particles[j].x;
        const dy = particles[i1].y - particles[j].y;
        const dist = Math.hypot(dx, dy);
        if (dist > 30 && dist < 130) {
          packets.push({
            fromIndex: i1,
            toIndex: j,
            progress: 0,
            speed: 0.008 + Math.random() * 0.012,
          });
          break;
        }
      }
    };

    let packetInterval = setInterval(spawnPacket, 600);

    const handleResize = () => {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
      initParticles();
    };

    const handleMouseMove = (e: MouseEvent) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
      mouse.active = true;
    };

    const handleMouseLeave = () => {
      mouse.active = false;
      mouse.x = -1000;
      mouse.y = -1000;
    };

    window.addEventListener("resize", handleResize);
    window.addEventListener("mousemove", handleMouseMove);
    document.addEventListener("mouseleave", handleMouseLeave);

    const maxDist = 135;
    const maxDistSq = maxDist * maxDist;

    // Render loop
    const render = () => {
      ctx.clearRect(0, 0, width, height);

      // 1. Update and draw connecting lines
      for (let i = 0; i < particles.length; i++) {
        const p1 = particles[i];

        for (let j = i + 1; j < particles.length; j++) {
          const p2 = particles[j];
          const dx = p1.x - p2.x;
          const dy = p1.y - p2.y;
          const distSq = dx * dx + dy * dy;

          if (distSq < maxDistSq) {
            const dist = Math.sqrt(distSq);
            const lineAlpha = (1 - dist / maxDist) * 0.32;

            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.strokeStyle = `rgba(56, 189, 248, ${lineAlpha})`;
            ctx.lineWidth = 0.8;
            ctx.stroke();
          }
        }

        // Connect with mouse hub if active
        if (mouse.active) {
          const mdx = p1.x - mouse.x;
          const mdy = p1.y - mouse.y;
          const mDist = Math.hypot(mdx, mdy);
          if (mDist < mouse.radius) {
            const mAlpha = (1 - mDist / mouse.radius) * 0.55;
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(mouse.x, mouse.y);
            ctx.strokeStyle = `rgba(0, 240, 255, ${mAlpha})`;
            ctx.lineWidth = 1.1;
            ctx.stroke();

            // Subtle gentle attraction
            const force = (1 - mDist / mouse.radius) * 0.015;
            p1.vx -= (mdx / mDist) * force;
            p1.vy -= (mdy / mDist) * force;
          }
        }
      }

      // 2. Render and update data pulse packets
      for (let k = packets.length - 1; k >= 0; k--) {
        const pkt = packets[k];
        pkt.progress += pkt.speed;

        if (pkt.progress >= 1 || !particles[pkt.fromIndex] || !particles[pkt.toIndex]) {
          packets.splice(k, 1);
          continue;
        }

        const pA = particles[pkt.fromIndex];
        const pB = particles[pkt.toIndex];
        const currX = pA.x + (pB.x - pA.x) * pkt.progress;
        const currY = pA.y + (pB.y - pA.y) * pkt.progress;

        ctx.save();
        ctx.beginPath();
        ctx.arc(currX, currY, 2.2, 0, Math.PI * 2);
        ctx.fillStyle = "#38bdf8";
        ctx.shadowColor = "#00f0ff";
        ctx.shadowBlur = 8;
        ctx.fill();
        ctx.restore();
      }

      // 3. Update and draw particles (dark-blue / electric cyan glowing dots)
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];

        // Move
        p.x += p.vx;
        p.y += p.vy;

        // Soft bounce at boundaries
        if (p.x < -10) p.x = width + 10;
        else if (p.x > width + 10) p.x = -10;
        if (p.y < -10) p.y = height + 10;
        else if (p.y > height + 10) p.y = -10;

        // Pulsing radius & glow
        p.pulseAngle += p.pulseSpeed;
        const pulse = Math.sin(p.pulseAngle) * 0.4;
        p.radius = Math.max(1.0, p.baseRadius + pulse);

        ctx.save();
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.alpha;
        ctx.shadowColor = p.glowColor;
        ctx.shadowBlur = 10;
        ctx.fill();
        ctx.restore();
      }

      animationFrameId = requestAnimationFrame(render);
    };

    render();

    return () => {
      cancelAnimationFrame(animationFrameId);
      clearInterval(packetInterval);
      window.removeEventListener("resize", handleResize);
      window.removeEventListener("mousemove", handleMouseMove);
      document.removeEventListener("mouseleave", handleMouseLeave);
    };
  }, []);

  return (
    <div
      aria-hidden="true"
      className="fixed inset-0 pointer-events-none z-[-1] overflow-hidden select-none"
    >
      {/* 1. Futuristic Cyber Deep Radial Glow */}
      <div
        className="absolute inset-0 bg-[radial-gradient(ellipse_80%_60%_at_50%_15%,rgba(14,27,59,0.7)_0%,rgba(6,11,25,0.92)_55%,rgba(3,6,15,1)_100%)]"
      />

      {/* 2. Cyber Isometric / Neural Matrix Grid Pattern */}
      <div
        className="absolute inset-0 opacity-[0.07] bg-[linear-gradient(to_right,#38bdf8_1px,transparent_1px),linear-gradient(to_bottom,#38bdf8_1px,transparent_1px)] bg-[size:4rem_4rem] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_35%,#000_70%,transparent_100%)]"
      />

      {/* 3. Ambient Cyber Light Flares */}
      <div className="absolute -top-40 -left-40 w-96 h-96 bg-cyan-500/10 rounded-full blur-[120px] pointer-events-none" />
      <div className="absolute top-1/3 -right-40 w-[30rem] h-[30rem] bg-blue-600/10 rounded-full blur-[140px] pointer-events-none" />
      <div className="absolute -bottom-40 left-1/3 w-96 h-96 bg-indigo-500/10 rounded-full blur-[120px] pointer-events-none" />

      {/* 4. Canvas for Connected Animated Dark-Blue & Cyan Dots */}
      <canvas
        ref={canvasRef}
        className="absolute inset-0 block w-full h-full"
      />
    </div>
  );
}
