import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/client";

function statusBadge(status) {
  if (status === "analyzed") return "badge-ok";
  if (status === "uploaded") return "badge-blue";
  return "";
}

export default function ScansPage() {
  const [rows, setRows] = useState([]);
  const [details, setDetails] = useState({});
  const [q, setQ] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;

    async function load() {
      setLoading(true);
      setError("");
      try {
        const { data: scans } = await api.get("/api/scans");
        const analyzed = scans.filter((s) => s.status === "analyzed");
        const detailMap = {};

        await Promise.all(
          analyzed.map(async (s) => {
            try {
              const { data } = await api.get(`/api/scans/${s.scan_id}`);
              detailMap[s.scan_id] = data;
            } catch {
              /* ignore individual failures */
            }
          })
        );

        if (!cancelled) {
          setRows([...scans].reverse());
          setDetails(detailMap);
        }
      } catch (e) {
        if (!cancelled) {
          setError(e.response?.data?.detail || "Failed to load scans");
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

  const filtered = rows.filter((s) => {
    const detail = details[s.scan_id];
    const hay = [
      s.scan_id,
      s.patient_id,
      s.status,
      detail?.patient_name,
      detail?.prediction?.disease,
    ]
      .filter(Boolean)
      .join(" ")
      .toLowerCase();
    return hay.includes(q.toLowerCase());
  });

  return (
    <div>
      <div className="page-header">
        <div>
          <h2>Retinal Analysis</h2>
          <p className="muted">Manage retinal scans and view RetinaSense AI screening results.</p>
        </div>
        <Link className="btn teal" to="/patients">Select patient to upload</Link>
      </div>

      {error && <div className="alert">{String(error)}</div>}

      <div className="card panel">
        <div className="panel-toolbar">
          <input
            placeholder="Search by scan ID, patient, or condition…"
            value={q}
            onChange={(e) => setQ(e.target.value)}
          />
          <span className="muted">{filtered.length} scan{filtered.length !== 1 ? "s" : ""}</span>
        </div>

        {loading ? (
          <p className="muted panel-loading">Loading scans…</p>
        ) : filtered.length === 0 ? (
          <p className="muted panel-empty">No retinal scans found. Upload an image from a patient profile.</p>
        ) : (
          <div className="table-wrap">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Scan ID</th>
                  <th>Patient</th>
                  <th>Status</th>
                  <th>Prediction</th>
                  <th>Confidence</th>
                  <th></th>
                </tr>
              </thead>
              <tbody>
                {filtered.map((s) => {
                  const detail = details[s.scan_id];
                  const pred = detail?.prediction;
                  return (
                    <tr key={s.scan_id}>
                      <td><strong>#{s.scan_id}</strong></td>
                      <td>
                        {detail?.patient_name || "—"}
                        <div className="cell-sub">{s.patient_id}</div>
                      </td>
                      <td>
                        <span className={`badge ${statusBadge(s.status)}`}>{s.status}</span>
                      </td>
                      <td>{pred ? pred.disease : "—"}</td>
                      <td>{pred ? `${pred.confidence}%` : "—"}</td>
                      <td>
                        <Link className="btn btn-sm secondary" to={`/analysis/${s.scan_id}`}>
                          {s.status === "analyzed" ? "View result" : "Analyze"}
                        </Link>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
