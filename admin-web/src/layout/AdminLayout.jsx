import { useState } from "react";
import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import {
  IconBell,
  IconCalendar,
  IconDashboard,
  IconLogout,
  IconMenu,
  IconPatients,
  IconReports,
  IconScan,
  IconUser,
} from "../components/Icons";

const navLinks = [
  { to: "/", label: "Dashboard", icon: IconDashboard, end: true },
  { to: "/patients", label: "Patients", icon: IconPatients },
  { to: "/scans", label: "Retinal Analysis", icon: IconScan },
  { to: "/reports", label: "Reports", icon: IconReports },
  { to: "/appointments", label: "Appointments", icon: IconCalendar },
  { to: "/notifications", label: "Notifications", icon: IconBell },
  { to: "/profile", label: "Profile", icon: IconUser },
];

export default function AdminLayout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [sidebarOpen, setSidebarOpen] = useState(false);

  function handleLogout() {
    logout();
    navigate("/login");
  }

  return (
    <div className={`layout ${sidebarOpen ? "sidebar-open" : ""}`}>
      <aside className="sidebar">
        <div className="sidebar-header">
          <div className="brand">
            <div className="mark">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden>
                <circle cx="12" cy="12" r="9" />
                <circle cx="12" cy="12" r="3" />
              </svg>
            </div>
            <div>
              <strong className="brand-title">VisionCare</strong>
              <div className="brand-sub">RetinaSense Admin</div>
            </div>
          </div>
        </div>

        <nav className="sidebar-nav">
          {navLinks.map(({ to, label, icon: Icon, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) => `nav-item${isActive ? " active" : ""}`}
              onClick={() => setSidebarOpen(false)}
            >
              <Icon />
              <span>{label}</span>
            </NavLink>
          ))}
        </nav>

        <div className="sidebar-footer">
          <button type="button" className="nav-item logout-btn" onClick={handleLogout}>
            <IconLogout />
            <span>Logout</span>
          </button>
        </div>
      </aside>

      {sidebarOpen && (
        <button
          type="button"
          className="sidebar-backdrop"
          aria-label="Close menu"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <main className="content">
        <header className="topbar">
          <div className="topbar-left">
            <button
              type="button"
              className="menu-toggle"
              aria-label="Open menu"
              onClick={() => setSidebarOpen(true)}
            >
              <IconMenu />
            </button>
            <div>
              <div className="topbar-greeting">Welcome back</div>
              <strong className="topbar-user">{user?.full_name || user?.email}</strong>
            </div>
          </div>
          <div className="topbar-right">
            <span className="role-badge">Administrator</span>
          </div>
        </header>
        <div className="page-content">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
