import { useEffect, useRef, useState } from "react";
import "./splash.css";

const DURATION_MS = 10000;

function clamp01(v) {
  return Math.max(0, Math.min(1, v));
}

function easeInOutCubic(t) {
  const x = clamp01(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}

function interval(progress, start, end) {
  if (end <= start) return progress >= end ? 1 : 0;
  return easeInOutCubic((progress - start) / (end - start));
}

const PARTICLES = [
  [0.15, 0.22],
  [0.25, 0.68],
  [0.8, 0.16],
  [0.86, 0.62],
  [0.1, 0.45],
  [0.92, 0.38],
  [0.35, 0.14],
  [0.65, 0.82],
  [0.18, 0.84],
  [0.82, 0.88],
  [0.5, 0.1],
  [0.48, 0.9],
  [0.28, 0.38],
  [0.72, 0.42],
  [0.06, 0.72],
  [0.94, 0.74],
];

function drawParticles(ctx, w, h, progress) {
  for (let i = 0; i < PARTICLES.length; i++) {
    const [px, py] = PARTICLES[i];
    const speed = 1 + (i % 3) * 0.5;
    const dy = Math.sin(progress * Math.PI * 3 * speed + i) * 7;
    const dx = Math.cos(progress * Math.PI * 2 * speed + i) * 5;
    const pulse = 0.28 + 0.55 * Math.abs(Math.sin(progress * Math.PI * 4 + i * 0.8));

    ctx.beginPath();
    ctx.arc(w * px + dx, h * py + dy, 1.4 + pulse * 1.6, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(0, 229, 255, ${(pulse * 0.85).toFixed(3)})`;
    ctx.fill();
  }
}

function drawWave(ctx, w, h, amplitude, wavelength, phase, yBase, color, lineWidth) {
  ctx.beginPath();
  for (let x = 0; x <= w; x += 6) {
    const y =
      yBase +
      amplitude * Math.sin((x / wavelength) * Math.PI * 2 + phase) +
      amplitude * 0.3 * Math.cos((x / (wavelength * 0.5)) * Math.PI * 2 + phase);
    if (x === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.strokeStyle = color;
  ctx.lineWidth = lineWidth;
  ctx.stroke();
}

function drawWaves(ctx, w, h, progress, alpha) {
  if (alpha <= 0) return;
  ctx.save();
  ctx.globalAlpha = alpha;
  const baseY = h * 0.62;
  const waveAreaH = h * 0.38;

  drawWave(
    ctx,
    w,
    h,
    24,
    Math.max(w * 0.85, 520),
    progress * Math.PI * 4,
    baseY + waveAreaH * 0.35,
    "rgba(0, 229, 255, 0.32)",
    1.8
  );
  drawWave(
    ctx,
    w,
    h,
    30,
    Math.max(w * 1.1, 680),
    progress * Math.PI * 3 + 1.2,
    baseY + waveAreaH * 0.22,
    "rgba(0, 119, 255, 0.26)",
    1.4
  );
  drawWave(
    ctx,
    w,
    h,
    18,
    Math.max(w * 0.65, 420),
    progress * Math.PI * 5 + 2.4,
    baseY + waveAreaH * 0.52,
    "rgba(0, 245, 212, 0.22)",
    1.1
  );
  ctx.restore();
}

function drawOrbitStreak(ctx, cx, cy, progress, alpha) {
  if (alpha <= 0) return;
  ctx.save();
  ctx.globalAlpha = alpha;
  const rx = 128;
  const ry = 62;
  const angle = progress * Math.PI * 6;

  // Fading trailing arc
  const trailSpan = Math.PI * 1.25;
  const steps = 32;
  for (let i = 0; i < steps; i++) {
    const t0 = angle - trailSpan * (1 - i / steps);
    const t1 = angle - trailSpan * (1 - (i + 1) / steps);
    const segAlpha = Math.pow((i + 1) / steps, 1.8) * 0.9;
    ctx.beginPath();
    ctx.ellipse(cx, cy, rx, ry, 0, t0, t1);
    ctx.strokeStyle = `rgba(0, 229, 255, ${segAlpha.toFixed(3)})`;
    ctx.lineWidth = 2.2;
    ctx.stroke();
  }

  // Bright leading photon bead
  const bx = cx + rx * Math.cos(angle);
  const by = cy + ry * Math.sin(angle);
  const beadGlow = ctx.createRadialGradient(bx, by, 0, bx, by, 14);
  beadGlow.addColorStop(0, "rgba(255, 255, 255, 1)");
  beadGlow.addColorStop(0.3, "rgba(0, 229, 255, 0.85)");
  beadGlow.addColorStop(1, "rgba(0, 229, 255, 0)");
  ctx.fillStyle = beadGlow;
  ctx.beginPath();
  ctx.arc(bx, by, 14, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawVisionCareEye(ctx, cx, cy, progress, formAlpha) {
  if (formAlpha <= 0) return;
  const scale = 0.86 + 0.14 * formAlpha;
  const w = 188;
  const h = 116;
  const left = cx - w / 2;
  const top = cy - h / 2;

  ctx.save();
  ctx.globalAlpha = formAlpha;
  ctx.translate(cx, cy);
  ctx.scale(scale, scale);
  ctx.translate(-cx, -cy);

  // Outer aura
  const auraAlpha = 0.22 + 0.08 * Math.sin(progress * Math.PI * 6);
  const aura = ctx.createRadialGradient(cx, cy, 10, cx, cy, 88);
  aura.addColorStop(0, `rgba(0, 229, 255, ${auraAlpha.toFixed(3)})`);
  aura.addColorStop(0.55, "rgba(0, 102, 255, 0.14)");
  aura.addColorStop(1, "rgba(0, 229, 255, 0)");
  ctx.fillStyle = aura;
  ctx.beginPath();
  ctx.arc(cx, cy, 88, 0, Math.PI * 2);
  ctx.fill();

  // Main cyan eye almond body
  ctx.beginPath();
  ctx.moveTo(left + w * 0.1, top + h * 0.5);
  ctx.quadraticCurveTo(left + w * 0.5, top + h * 0.02, left + w * 0.9, top + h * 0.5);
  ctx.quadraticCurveTo(left + w * 0.5, top + h * 0.98, left + w * 0.1, top + h * 0.5);
  ctx.closePath();

  const cyanGrad = ctx.createLinearGradient(left, top, left + w, top + h);
  cyanGrad.addColorStop(0, "#00F5FF");
  cyanGrad.addColorStop(0.5, "#00B8D4");
  cyanGrad.addColorStop(1, "#007A99");
  ctx.fillStyle = cyanGrad;
  ctx.fill();

  // Left white crescent highlight
  ctx.beginPath();
  ctx.moveTo(left + w * 0.1, top + h * 0.5);
  ctx.quadraticCurveTo(left + w * 0.42, top + h * 0.02, left + w * 0.6, top + h * 0.22);
  ctx.quadraticCurveTo(left + w * 0.35, top + h * 0.32, left + w * 0.28, top + h * 0.5);
  ctx.quadraticCurveTo(left + w * 0.36, top + h * 0.72, left + w * 0.6, top + h * 0.78);
  ctx.quadraticCurveTo(left + w * 0.42, top + h * 0.98, left + w * 0.1, top + h * 0.5);
  ctx.closePath();

  const crescentGrad = ctx.createLinearGradient(left, cy, left + w * 0.62, cy);
  crescentGrad.addColorStop(0, "rgba(255, 255, 255, 1)");
  crescentGrad.addColorStop(0.65, "rgba(255, 255, 255, 0.88)");
  crescentGrad.addColorStop(1, "rgba(255, 255, 255, 0)");
  ctx.fillStyle = crescentGrad;
  ctx.fill();

  // Inner dark socket
  ctx.beginPath();
  ctx.arc(cx, cy, 32, 0, Math.PI * 2);
  ctx.fillStyle = "#020F1D";
  ctx.fill();

  // Central iris
  const irisRadius = 22.5;
  const irisGrad = ctx.createRadialGradient(cx, cy, 2, cx, cy, irisRadius);
  irisGrad.addColorStop(0, "#70FFFF");
  irisGrad.addColorStop(0.65, "#00D2EA");
  irisGrad.addColorStop(1, "#007B94");
  ctx.beginPath();
  ctx.arc(cx, cy, irisRadius, 0, Math.PI * 2);
  ctx.fillStyle = irisGrad;
  ctx.fill();

  // Central pupil & specular reflection
  ctx.beginPath();
  ctx.arc(cx, cy, 9.5, 0, Math.PI * 2);
  ctx.fillStyle = "#01060D";
  ctx.fill();

  ctx.beginPath();
  ctx.arc(cx - 4, cy - 4, 3.0, 0, Math.PI * 2);
  ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
  ctx.fill();

  // Corner flares
  const flareAlpha = 0.6 + 0.35 * Math.sin(progress * Math.PI * 8);
  for (const fx of [left + w * 0.1, left + w * 0.9]) {
    const fg = ctx.createRadialGradient(fx, cy, 0, fx, cy, 9);
    fg.addColorStop(0, `rgba(255, 255, 255, ${flareAlpha.toFixed(3)})`);
    fg.addColorStop(0.35, `rgba(0, 229, 255, ${flareAlpha.toFixed(3)})`);
    fg.addColorStop(1, "rgba(0, 229, 255, 0)");
    ctx.fillStyle = fg;
    ctx.beginPath();
    ctx.arc(fx, cy, 9, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.restore();
}

function drawScanningRings(ctx, cx, cy, progress, alpha) {
  if (alpha <= 0) return;
  ctx.save();
  ctx.globalAlpha = alpha;

  // Outer & mid concentric circles
  ctx.beginPath();
  ctx.arc(cx, cy, 76, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(0, 229, 255, 0.45)";
  ctx.lineWidth = 1.25;
  ctx.stroke();

  ctx.beginPath();
  ctx.arc(cx, cy, 56, 0, Math.PI * 2);
  ctx.strokeStyle = "rgba(0, 176, 255, 0.32)";
  ctx.lineWidth = 1.0;
  ctx.stroke();

  // Rotating 4 curved bracket arcs
  const rotation = progress * Math.PI * 4;
  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(rotation);
  ctx.strokeStyle = "rgba(0, 240, 255, 0.85)";
  ctx.lineWidth = 2.0;
  for (let i = 0; i < 4; i++) {
    const startAngle = i * (Math.PI / 2) + 0.18;
    ctx.beginPath();
    ctx.arc(0, 0, 90, startAngle, startAngle + 0.46);
    ctx.stroke();
  }
  ctx.restore();

  // 4 cardinal glowing crosshair nodes
  const dist = 90;
  const nodes = [
    [cx, cy - dist],
    [cx, cy + dist],
    [cx - dist, cy],
    [cx + dist, cy],
  ];
  for (const [nx, ny] of nodes) {
    const ng = ctx.createRadialGradient(nx, ny, 0, nx, ny, 8);
    ng.addColorStop(0, "rgba(255, 255, 255, 1)");
    ng.addColorStop(0.35, "rgba(0, 229, 255, 0.9)");
    ng.addColorStop(1, "rgba(0, 229, 255, 0)");
    ctx.fillStyle = ng;
    ctx.beginPath();
    ctx.arc(nx, ny, 8, 0, Math.PI * 2);
    ctx.fill();
  }

  // Horizontal subtle scanning beam
  const laserY = cy + Math.sin(progress * Math.PI * 10) * 32;
  const laserGrad = ctx.createLinearGradient(cx - 105, laserY, cx + 105, laserY);
  laserGrad.addColorStop(0, "rgba(0, 229, 255, 0)");
  laserGrad.addColorStop(0.25, "rgba(0, 229, 255, 0.15)");
  laserGrad.addColorStop(0.5, "rgba(0, 245, 255, 0.82)");
  laserGrad.addColorStop(0.75, "rgba(0, 229, 255, 0.15)");
  laserGrad.addColorStop(1, "rgba(0, 229, 255, 0)");
  ctx.fillStyle = laserGrad;
  ctx.fillRect(cx - 105, laserY - 1, 210, 2);

  ctx.restore();
}

/**
 * VisionCare dark cosmic biometric eye-scanning intro (10s, skippable).
 */
export default function SplashIntroPage({ onDone }) {
  const canvasRef = useRef(null);
  const doneCalledRef = useRef(false);
  const [progress, setProgress] = useState(0);
  const [exiting, setExiting] = useState(false);

  const finish = () => {
    if (doneCalledRef.current) return;
    doneCalledRef.current = true;
    setExiting(true);
    setTimeout(() => onDone?.(), 350);
  };

  useEffect(() => {
    let rafId = 0;
    const start = performance.now();

    const renderFrame = (now) => {
      const p = clamp01((now - start) / DURATION_MS);
      setProgress(p);

      const canvas = canvasRef.current;
      if (canvas) {
        const dpr = window.devicePixelRatio || 1;
        const width = window.innerWidth;
        const height = window.innerHeight;
        if (canvas.width !== Math.floor(width * dpr) || canvas.height !== Math.floor(height * dpr)) {
          canvas.width = Math.floor(width * dpr);
          canvas.height = Math.floor(height * dpr);
        }
        const ctx = canvas.getContext("2d");
        if (ctx) {
          ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
          ctx.clearRect(0, 0, width, height);

          // Timeline phases matching mobile splash_screen.dart and video
          const initialGlow = interval(p, 0.0, 0.15);
          const orbitIn = interval(p, 0.0, 0.18);
          const eyeForm = interval(p, 0.05, 0.28);
          const scanRings = interval(p, 0.22, 0.45);
          const bottomWaves = interval(p, 0.35, 0.72);

          // Center eye position sits above brand copy
          const eyeCx = width / 2;
          const eyeCy = height * 0.35;

          drawWaves(ctx, width, height, p, bottomWaves * 0.9);
          drawParticles(ctx, width, height, p);

          // Central soft radial glow
          if (initialGlow > 0) {
            ctx.save();
            ctx.globalAlpha = initialGlow;
            const glow = ctx.createRadialGradient(eyeCx, eyeCy, 8, eyeCx, eyeCy, 145);
            glow.addColorStop(0, "rgba(0, 229, 255, 0.28)");
            glow.addColorStop(0.5, "rgba(0, 102, 255, 0.14)");
            glow.addColorStop(1, "rgba(0, 102, 255, 0)");
            ctx.fillStyle = glow;
            ctx.beginPath();
            ctx.arc(eyeCx, eyeCy, 145, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();
          }

          // Orbit streak prominent at start, fades as scanning rings take over
          const orbitAlpha = orbitIn * clamp01(1 - scanRings * 0.85);
          drawOrbitStreak(ctx, eyeCx, eyeCy, p, orbitAlpha);

          // Biometric eye emblem
          drawVisionCareEye(ctx, eyeCx, eyeCy, p, eyeForm);

          // Concentric scanning rings & crosshairs
          drawScanningRings(ctx, eyeCx, eyeCy, p, scanRings);
        }
      }

      if (p < 1) {
        rafId = requestAnimationFrame(renderFrame);
      } else {
        finish();
      }
    };

    rafId = requestAnimationFrame(renderFrame);
    return () => cancelAnimationFrame(rafId);
  }, []);

  const brandAlpha = interval(progress, 0.38, 0.56);
  const taglineAlpha = interval(progress, 0.48, 0.66);
  const badgesAlpha = interval(progress, 0.64, 0.82);

  return (
    <div className={`vc-splash${exiting ? " exit" : ""}`}>
      <div className="vc-splash-bg" />
      <canvas ref={canvasRef} className="vc-splash-canvas" aria-hidden="true" />

      <button
        type="button"
        className="vc-skip-btn"
        onClick={finish}
        aria-label="Skip intro animation"
      >
        Skip &rarr;
      </button>

      <div className="vc-splash-content">
        <div
          className="vc-brand-title"
          style={{
            opacity: brandAlpha,
            transform: `translateY(${16 * (1 - brandAlpha)}px)`,
          }}
        >
          <span>Vision</span>
          <span className="vc-brand-cyan">Care</span>
        </div>

        <p
          className="vc-tagline"
          style={{
            opacity: taglineAlpha,
            transform: `translateY(${12 * (1 - taglineAlpha)}px)`,
          }}
        >
          Smarter Eye Care,
          <br />
          Healthier Tomorrow
        </p>

        <div
          className="vc-badges-row"
          style={{
            opacity: badgesAlpha,
            transform: `translateY(${14 * (1 - badgesAlpha)}px)`,
          }}
        >
          <div className="vc-badge-item">
            <div className="vc-badge-box">
              <AiBadgeIcon />
            </div>
            <span>AI Powered</span>
          </div>

          <div className="vc-badge-divider" />

          <div className="vc-badge-item">
            <div className="vc-badge-box">
              <SecureBadgeIcon />
            </div>
            <span>Secure</span>
          </div>

          <div className="vc-badge-divider" />

          <div className="vc-badge-item">
            <div className="vc-badge-box">
              <ReliableBadgeIcon />
            </div>
            <span>Reliable</span>
          </div>
        </div>
      </div>

      <div className="vc-progress-track" aria-hidden="true">
        <div
          className="vc-progress-fill"
          style={{ width: `${(progress * 100).toFixed(2)}%` }}
        />
      </div>
    </div>
  );
}

function AiBadgeIcon() {
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <rect x="6" y="7" width="12" height="10" rx="3" stroke="#D896FF" strokeWidth="1.7" />
      <path d="M12 4v3M8 20h8M9.5 11.5h.01M14.5 11.5h.01" stroke="#F0B8FF" strokeWidth="2" strokeLinecap="round" />
      <path d="M9.5 14.5c1 .8 4 .8 5 0" stroke="#D896FF" strokeWidth="1.5" strokeLinecap="round" />
    </svg>
  );
}

function SecureBadgeIcon() {
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path
        d="M12 3L5 6v5.5c0 4.5 3 8.5 7 9.5 4-1 7-5 7-9.5V6l-7-3z"
        fill="rgba(59, 130, 246, 0.25)"
        stroke="#60A5FA"
        strokeWidth="1.7"
      />
      <path d="M9.5 12l1.8 1.8 3.4-3.6" stroke="#93C5FD" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}

function ReliableBadgeIcon() {
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path
        d="M12 20s-6.5-4.2-8.5-8C2 9.2 3.6 6 6.8 5.5c1.9-.3 3.8.6 5.2 2.2 1.4-1.6 3.3-2.5 5.2-2.2C20.4 6 22 9.2 20.5 12c-2 3.8-8.5 8-8.5 8z"
        fill="rgba(250, 204, 21, 0.28)"
        stroke="#FACC15"
        strokeWidth="1.6"
      />
    </svg>
  );
}
