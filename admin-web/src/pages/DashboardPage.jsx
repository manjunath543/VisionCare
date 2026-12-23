import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/client";
import DiseaseChart from "../components/DiseaseChart";
import StatCard from "../components/StatCard";
import { IconPatients, IconReports, IconScan } from "../components/Icons";

function diseaseBadgeClass(disease) {
  const key = (disease || "").toLowerCase();
  if (key.includes("normal")) return "badge-ok";
  if (key.includes("diabetic")) return "badge-warn";
  if (key.includes("glaucoma")) return "badge-purple";
  if (key.includes("cataract")) return "badge-blue";
  if (key.includes("amd")) return "badge-danger";
  return "";
}

export default function DashboardPage() {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [stats, setStats] = useState({
    patients: 0,
    scans: 0,
    reports: 0,
    analyzed: 0,
  });
  const [recentPatients, setRecentPatients] = useState([]);
  const [recentAnalyses, setRecentAnalyses] = useState([]);
  const [distribution, setDistribution] = useState({});

  useEffect(() => {
    let cancelled = false;

    async function load() {
      setLoading(true);
      setError("");
      try {
        const [patientsRes, scansRes, reportsRes] = await Promise.all([
          api.get("/api/patients"),
          api.get("/api/scans"),
          api.get("/api/reports"),
        ]);

        const patients = patientsRes.data;
        const scans = scansRes.data;
        const reports = reportsRes.data;

        const analyzedScans = scans.filter((s) => s.status === "analyzed");
        const detailResponses = await Promise.all(
          analyzedScans.map((s) => api.get(`/api/scans/${s.scan_id}`).catch(() => null))
        );

        const analyses = detailResponses
          .filter(Boolean)
          .map((r) => r.data)
          .filter((s) => s.prediction);

        const dist = {};
        analyses.forEach((s) => {
          const d = s.prediction.disease;
          dist[d] = (dist[d] || 0) + 1;
        });

        const sortedAnalyses = [...analyses].sort((a, b) => {
          const ta = new Date(a.prediction.timestamp || 0).getTime();
          const tb = new Date(b.prediction.timestamp || 0).getTime();
          return tb - ta;
        });

        const sortedPatients = [...patients].sort((a, b) => b.id - a.id);

        if (!cancelled) {
          setStats({
            patients: patients.length,
            scans: scans.length,
            reports: reports.length,
            analyzed: analyses.length,
          });
          setRecentPatients(sortedPatients.slice(0, 6));
          setRecentAnalyses(sortedAnalyses.slice(0, 8));
          setDistribution(dist);
        }
      } catch (e) {
        if (!cancelled) {
          setError(e.response?.data?.detail || "Could not load dashboard data");
        }
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    load();
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <div className="dashboard">
      <div className="page-header">
        <div>
          <h2>Dashboard</h2>
          <p className="muted">Clinic overview for AI-powered retinal screening operations.</p>
        </div>
        <div className="page-actions">
          <Link className="btn secondary" to="/patients">View patients</Link>
          <Link className="btn teal" to="/scans">Retinal analysis</Link>
        </div>
      </div>

      {error && <div className="alert">{String(error)}</div>}

      <div className="grid stats-grid">
        <StatCard
          label="Total Patients"
          value={loading ? "—" : stats.patients}
          tone="teal"
          hint="Registered in system"
          icon={<IconPatients />}
        />
        <StatCard
          label="Total Retinal Scans"
          value={loading ? "—" : stats.scans}
          tone="blue"
          hint={`${stats.analyzed} analyzed`}
          icon={<IconScan />}
        />
        <StatCard
          label="Total Reports"
          value={loading ? "—" : stats.reports}
          tone="navy"
          hint="PDF screening reports"
          icon={<IconReports />}
        />
        <StatCard
          label="Analyses Completed"
          value={loading ? "—" : stats.analyzed}
          tone="green"
          hint="RetinaSense predictions"
          icon={
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden>
              <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14" />
              <path d="M22 4 12 14.01l-3-3" />
            </svg>
          }
        />
      </div>

      <div className="grid dashboard-main">
        <div className="card panel">
          <div className="panel-header">
            <h3>Recent Analyses</h3>
            <Link className="link-muted" to="/scans">View all</Link>
          </div>
          {loading ? (
            <p className="muted panel-loading">Loading analyses…</p>
          ) : recentAnalyses.length === 0 ? (
            <p className="muted panel-empty">No analyses yet. Upload a retina scan and run RetinaSense.</p>
          ) : (
            <div className="table-wrap">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Patient</th>
                    <th>Condition</th>
                    <th>Confidence</th>
                    <th>Date</th>
                    <th></th>
                  </tr>
                </thead>
                <tbody>
                  {recentAnalyses.map((item) => (
                    <tr key={item.scan_id}>
                      <td>
                        <strong>{item.patient_name || "—"}</strong>
                        <div className="cell-sub">{item.patient_id}</div>
                      </td>
                      <td>
                        <span className={`badge ${diseaseBadgeClass(item.prediction.disease)}`}>
                          {item.prediction.disease}
                        </span>
                      </td>
                      <td>{item.prediction.confidence}%</td>
                      <td className="nowrap">
                        {item.prediction.timestamp
                          ? new Date(item.prediction.timestamp).toLocaleString()
                          : "—"}
                      </td>
                      <td>
                        <Link className="btn btn-sm secondary" to={`/analysis/${item.scan_id}`}>
                          View
                        </Link>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

        <div className="card panel">
          <div className="panel-header">
            <h3>Disease Distribution</h3>
          </div>
          {loading ? (
            <p className="muted panel-loading">Loading chart…</p>
          ) : (
            <DiseaseChart distribution={distribution} />
          )}
        </div>
      </div>

      <div className="card panel" style={{ marginTop: 16 }}>
        <div className="panel-header">
          <h3>Recent Patients</h3>
          <Link className="link-muted" to="/patients">View all</Link>
        </div>
        {loading ? (
          <p className="muted panel-loading">Loading patients…</p>
        ) : recentPatients.length === 0 ? (
          <p className="muted panel-empty">No patients registered yet.</p>
        ) : (
          <div className="patient-grid">
            {recentPatients.map((p) => (
              <Link key={p.id} to={`/patients/${p.id}`} className="patient-tile">
                <div className="patient-avatar">{p.name.charAt(0).toUpperCase()}</div>
                <div className="patient-tile-body">
                  <strong>{p.name}</strong>
                  <span className="muted">{p.patient_id}</span>
                  <span className="patient-meta">
                    {p.age ? `${p.age} yrs` : "—"} · {p.gender || "—"}
                  </span>
                </div>
                <span className="patient-tile-arrow" aria-hidden>→</span>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
