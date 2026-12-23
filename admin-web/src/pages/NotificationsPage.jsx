import { useEffect, useState } from "react";
import api from "../api/client";

export default function NotificationsPage() {
  const [rows, setRows] = useState([]);
  const [patients, setPatients] = useState([]);
  const [form, setForm] = useState({ patient_id: "", title: "", message: "" });
  const [error, setError] = useState("");

  function refresh() {
    Promise.all([api.get("/api/notifications"), api.get("/api/patients")])
      .then(([n, p]) => {
        setRows(n.data);
        setPatients(p.data);
      })
      .catch((e) => setError(e.response?.data?.detail || "Failed to load notifications"));
  }

  useEffect(() => { refresh(); }, []);

  async function send(e) {
    e.preventDefault();
    try {
      await api.post("/api/notifications", {
        patient_id: Number(form.patient_id),
        title: form.title,
        message: form.message,
      });
      setForm({ patient_id: "", title: "", message: "" });
      refresh();
    } catch (err) {
      setError(err.response?.data?.detail || "Could not send");
    }
  }

  async function markRead(id) {
    await api.put(`/api/notifications/${id}/read`);
    refresh();
  }

  return (
    <div>
      <h2>Notifications</h2>
      {error && <div className="alert">{String(error)}</div>}
      <div className="grid two">
        <form className="card" onSubmit={send}>
          <h3>Send to patient</h3>
          <label>Patient</label>
          <select required value={form.patient_id} onChange={(e) => setForm({ ...form, patient_id: e.target.value })}>
            <option value="">Select</option>
            {patients.map((p) => <option key={p.id} value={p.id}>{p.name}</option>)}
          </select>
          <div style={{ height: 10 }} />
          <label>Title</label>
          <input required value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} />
          <div style={{ height: 10 }} />
          <label>Message</label>
          <textarea required rows={4} value={form.message} onChange={(e) => setForm({ ...form, message: e.target.value })} />
          <div style={{ height: 12 }} />
          <button className="btn" type="submit">Send</button>
        </form>
        <div className="card">
          <h3>Inbox</h3>
          {rows.map((n) => (
            <div key={n.id} className="row" style={{ justifyContent: "space-between", padding: "10px 0", borderBottom: "1px solid var(--line)" }}>
              <div>
                <strong>{n.title}</strong>
                <div className="muted">{n.patient_name} · {n.message}</div>
              </div>
              {n.is_read ? <span className="badge">Read</span> : <button className="btn secondary" onClick={() => markRead(n.id)}>Mark read</button>}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
