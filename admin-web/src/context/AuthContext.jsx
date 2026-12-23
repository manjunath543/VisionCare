import { createContext, useContext, useEffect, useMemo, useState } from "react";
import api from "../api/client";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  async function loadMe() {
    const token = localStorage.getItem("vc_token");
    if (!token) {
      setUser(null);
      setLoading(false);
      return;
    }
    try {
      const { data } = await api.get("/api/auth/me");
      if (data.role !== "ADMIN") {
        localStorage.removeItem("vc_token");
        setUser(null);
      } else {
        setUser(data);
      }
    } catch {
      localStorage.removeItem("vc_token");
      setUser(null);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadMe();
  }, []);

  async function login(email, password) {
    const { data } = await api.post("/api/auth/login", { email, password });
    if (data.role !== "ADMIN") {
      throw new Error("Admin account required");
    }
    localStorage.setItem("vc_token", data.access_token);
    await loadMe();
  }

  function logout() {
    localStorage.removeItem("vc_token");
    setUser(null);
  }

  const value = useMemo(
    () => ({ user, loading, login, logout }),
    [user, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  return useContext(AuthContext);
}
