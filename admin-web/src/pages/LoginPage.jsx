import { useState } from "react";
import { Navigate } from "react-router-dom";
import api from "../api/client";
import { useAuth } from "../context/AuthContext";

export default function LoginPage() {
  const { user, login } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [resetMode, setResetMode] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [busy, setBusy] = useState(false);

  if (user) return <Navigate to="/" replace />;

  async function onSubmit(e) {
    e.preventDefault();
    setError("");
    setNotice("");
    setBusy(true);
    try {
      if (resetMode) {
        await api.post("/api/auth/forgot-password", {
          email: email.trim(),
          new_password: newPassword,
        });
        setNotice("Password updated. You can sign in now.");
        setNewPassword("");
        setPassword("");
        setResetMode(false);
      } else {
        await login(email, password);
      }
    } catch (err) {
      setError(err.response?.data?.detail || err.message || "Request failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="login-page">
      <form className="login-card" onSubmit={onSubmit}>
        <div className="brand">
          <div className="mark">VC</div>
          <div>
            <h1>VisionCare</h1>
            <div className="muted">{resetMode ? "Reset password" : "Administrator sign in"}</div>
          </div>
        </div>
        <p className="muted">
          {resetMode
            ? "Enter your registered email and choose a new password."
            : "RetinaSense screening workspace for clinic staff."}
        </p>
        {error && <div className="alert">{String(error)}</div>}
        {notice && (
          <div
            style={{
              background: "#e7f6ee",
              color: "#15633d",
              padding: "10px 12px",
              borderRadius: 8,
              fontSize: 13,
              marginBottom: 12,
            }}
          >
            {notice}
          </div>
        )}
        <label>Email</label>
        <input value={email} onChange={(e) => setEmail(e.target.value)} type="email" required />
        <div style={{ height: 12 }} />
        {resetMode ? (
          <>
            <label>New password (min 8 chars)</label>
            <input
              value={newPassword}
              onChange={(e) => setNewPassword(e.target.value)}
              type="password"
              minLength={8}
              required
            />
          </>
        ) : (
          <>
            <label>Password</label>
            <input value={password} onChange={(e) => setPassword(e.target.value)} type="password" required />
          </>
        )}
        <div style={{ height: 18 }} />
        <button className="btn" disabled={busy} type="submit">
          {busy ? (resetMode ? "Updating…" : "Signing in…") : resetMode ? "Reset password" : "Sign in"}
        </button>
        <div style={{ height: 10, textAlign: "center" }}>
          <button
            type="button"
            onClick={() => {
              setError("");
              setNotice("");
              setResetMode((v) => !v);
            }}
            style={{
              background: "none",
              border: "none",
              color: "#0f3d68",
              cursor: "pointer",
              fontSize: 13,
              textDecoration: "underline",
            }}
          >
            {resetMode ? "Back to sign in" : "Forgot password?"}
          </button>
        </div>
      </form>
    </div>
  );
}
