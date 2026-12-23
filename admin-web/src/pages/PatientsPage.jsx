import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/client";

export default function PatientsPage() {
  const [rows, setRows] = useState([]);
  const [q, setQ] = useState("");
  const [error, setError] = useState("");
  const [deletingId, setDeletingId] = useState(null);

  useEffect(() => {
    api.get("/api/patients")
      .then((r) => setRows(r.data))
      .catch((e) => setError(e.response?.data?.detail || "Failed to load patients"));
  }, []);

  async function handleDelete(patient) {
    if (!window.confirm(`Delete patient "${patient.name}" (${patient.patient_id}) and all their scans/reports?`)) {
      return;
    }
    setError("");
    setDeletingId(patient.id);
    try {
      await api.delete(`/api/patients/${patient.id}`);
      setRows((prev) => prev.filter((item) => item.id !== patient.id));
    } catch (e) {
      setError(e.response?.data?.detail || "Failed to delete patient");
    } finally {
      setDeletingId(null);
    }
  }

  const filtered = rows.filter((p) =>
    `${p.name} ${p.patient_id} ${p.email}`.toLowerCase().includes(q.toLowerCase())
  );

  return (
    <div>
      <div className="page-header">
        <div>
          <h2>Patients</h2>
          <p className="muted">Select a patient to upload a retina image and run analysis.</p>
        </div>
        <Link className="btn" to="/patients/new">Add patient</Link>
      </div>
      {error && <div className="alert">{String(error)}</div>}
      <div className="card panel">
        <div className="panel-toolbar">
          <input placeholder="Search name, ID or email" value={q} onChange={(e) => setQ(e.target.value)} />
        </div>
        <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>Name</th><th>Patient ID</th><th>Age</th><th>Gender</th><th>Email</th><th></th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((p) => (
              <tr key={p.id}>
                <td>{p.name}</td>
                <td>{p.patient_id}</td>
                <td>{p.age ?? "—"}</td>
                <td>{p.gender ?? "—"}</td>
                <td>{p.email}</td>
                <td>
                  <div className="row" style={{ gap: 8, justifyContent: "flex-end" }}>
                    <Link className="btn btn-sm secondary" to={`/patients/${p.id}`}>Details</Link>
                    <button
                      type="button"
                      className="btn btn-sm danger"
                      disabled={deletingId === p.id}
                      onClick={() => handleDelete(p)}
                    >
                      {deletingId === p.id ? "Deleting…" : "Delete"}
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        </div>
      </div>
    </div>
  );
}
