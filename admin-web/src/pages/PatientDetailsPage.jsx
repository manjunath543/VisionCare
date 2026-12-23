import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import api from "../api/client";

export default function PatientDetailsPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [patient, setPatient] = useState(null);
  const [scans, setScans] = useState([]);
  const [error, setError] = useState("");
  const [deleting, setDeleting] = useState(false);

  useEffect(() => {
    Promise.all([api.get(`/api/patients/${id}`), api.get("/api/scans")])
      .then(([p, s]) => {
        setPatient(p.data);
        setScans(
          s.data.filter(
            (x) =>
              String(x.patient_numeric_id) === String(p.data.id) ||
              String(x.patient_id) === String(p.data.patient_id)
          )
        );
      })
      .catch((e) => setError(e.response?.data?.detail || "Failed to load patient"));
  }, [id]);

  async function handleDelete() {
    if (!patient) return;
    if (!window.confirm(`Delete patient "${patient.name}" (${patient.patient_id}) and all their scans/reports?`)) {
      return;
    }
    setDeleting(true);
    try {
      await api.delete(`/api/patients/${patient.id}`);
      navigate("/patients", { replace: true });
    } catch (e) {
      setError(e.response?.data?.detail || "Failed to delete patient");
      setDeleting(false);
    }
  }

  if (error) return <div className="alert">{String(error)}</div>;
  if (!patient) return <p className="muted">Loading…</p>;

  return (
    <div>
      <h2>{patient.name}</h2>
      <p className="muted">{patient.patient_id} · {patient.age} years · {patient.gender}</p>
      <div className="row" style={{ margin: "12px 0 18px" }}>
        <Link className="btn teal" to={`/patients/${patient.id}/upload`}>Upload retina image</Link>
        <Link className="btn secondary" to="/appointments">Book appointment</Link>
        <button type="button" className="btn danger" disabled={deleting} onClick={handleDelete}>
          {deleting ? "Deleting…" : "Delete patient"}
        </button>
      </div>
      <div className="grid two">
        <div className="card">
          <h3>Demographics</h3>
          <p>Email: {patient.email}</p>
          <p>Phone: {patient.phone}</p>
          <p>User ID: {patient.user_id}</p>
        </div>
        <div className="card">
          <h3>Retina scans</h3>
          {scans.length === 0 && <p className="muted">No scans yet.</p>}
          {scans.map((s) => (
            <div key={s.scan_id} className="row" style={{ justifyContent: "space-between", padding: "8px 0" }}>
              <span>Scan {s.scan_id} · {s.status}</span>
              <Link className="btn secondary" to={`/analysis/${s.scan_id}`}>Open</Link>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
