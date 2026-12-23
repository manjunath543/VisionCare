import { useEffect, useMemo, useState } from "react";
import api from "../api/client";

const STATUSES = ["Scheduled", "Completed", "Cancelled"];

const emptyForm = {
  patient_id: "",
  doctor_name: "",
  appointment_date: "",
  appointment_time: "",
  reason: "",
  status: "Scheduled",
};

function toLocalParts(iso) {
  if (!iso) return { date: "", time: "" };
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return { date: "", time: "" };
  const pad = (n) => String(n).padStart(2, "0");
  return {
    date: `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`,
    time: `${pad(d.getHours())}:${pad(d.getMinutes())}`,
  };
}

export default function AppointmentsPage() {
  const [rows, setRows] = useState([]);
  const [patients, setPatients] = useState([]);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [filter, setFilter] = useState("All");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function refresh() {
    Promise.all([api.get("/api/appointments"), api.get("/api/patients")])
      .then(([a, p]) => {
        setRows(a.data || []);
        setPatients(p.data || []);
      })
      .catch((e) => setError(e.response?.data?.detail || "Failed to load appointments"));
  }

  useEffect(() => {
    refresh();
  }, []);

  const filtered = useMemo(() => {
    if (filter === "All") return rows;
    return rows.filter((r) => (r.status || "").toLowerCase() === filter.toLowerCase());
  }, [rows, filter]);

  function startEdit(row) {
    const parts = toLocalParts(row.scheduled_at);
    setEditingId(row.id);
    setForm({
      patient_id: String(row.patient_numeric_id || ""),
      doctor_name: row.doctor_name || "",
      appointment_date: row.appointment_date || parts.date,
      appointment_time: row.appointment_time || parts.time,
      reason: row.reason || row.notes || "",
      status: row.status || "Scheduled",
    });
    setError("");
  }

  function resetForm() {
    setEditingId(null);
    setForm(emptyForm);
  }

  async function onSubmit(e) {
    e.preventDefault();
    setBusy(true);
    setError("");
    const payload = {
      doctor_name: form.doctor_name.trim(),
      appointment_date: form.appointment_date,
      appointment_time: form.appointment_time,
      reason: form.reason.trim() || null,
      status: form.status,
    };
    try {
      if (editingId) {
        await api.put(`/api/appointments/${editingId}`, payload);
      } else {
        await api.post("/api/appointments", {
          ...payload,
          patient_id: Number(form.patient_id),
        });
      }
      resetForm();
      refresh();
    } catch (err) {
      setError(err.response?.data?.detail || "Could not save appointment");
    } finally {
      setBusy(false);
    }
  }

  async function markCompleted(id) {
    setError("");
    try {
      await api.put(`/api/appointments/${id}`, { status: "Completed" });
      refresh();
    } catch (err) {
      setError(err.response?.data?.detail || "Could not update status");
    }
  }

  async function cancelAppointment(id) {
    if (!window.confirm("Cancel this appointment?")) return;
    setError("");
    try {
      await api.post(`/api/appointments/${id}/cancel`);
      refresh();
    } catch (err) {
      setError(err.response?.data?.detail || "Could not cancel appointment");
    }
  }

  return (
    <div>
      <div className="row" style={{ justifyContent: "space-between", marginBottom: 12 }}>
        <h2 style={{ margin: 0 }}>Appointments</h2>
        <div className="row" style={{ gap: 8 }}>
          {["All", ...STATUSES].map((s) => (
            <button
              key={s}
              type="button"
              className={`btn secondary${filter === s ? "" : ""}`}
              style={filter === s ? { borderColor: "var(--teal)", color: "var(--navy)" } : undefined}
              onClick={() => setFilter(s)}
            >
              {s}
            </button>
          ))}
        </div>
      </div>

      {error && <div className="alert">{String(error)}</div>}

      <div className="grid two">
        <form className="card" onSubmit={onSubmit}>
          <h3>{editingId ? "Update appointment" : "Create appointment"}</h3>

          <label>Patient</label>
          <select
            required={!editingId}
            disabled={!!editingId}
            value={form.patient_id}
            onChange={(e) => setForm({ ...form, patient_id: e.target.value })}
          >
            <option value="">Select patient</option>
            {patients.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name} ({p.patient_id})
              </option>
            ))}
          </select>

          <div style={{ height: 10 }} />
          <label>Doctor name</label>
          <input
            required
            value={form.doctor_name}
            onChange={(e) => setForm({ ...form, doctor_name: e.target.value })}
            placeholder="Dr. Sharma"
          />

          <div style={{ height: 10 }} />
          <div className="grid two" style={{ gap: 10 }}>
            <div>
              <label>Date</label>
              <input
                required
                type="date"
                value={form.appointment_date}
                onChange={(e) => setForm({ ...form, appointment_date: e.target.value })}
              />
            </div>
            <div>
              <label>Time</label>
              <input
                required
                type="time"
                value={form.appointment_time}
                onChange={(e) => setForm({ ...form, appointment_time: e.target.value })}
              />
            </div>
          </div>

          <div style={{ height: 10 }} />
          <label>Reason</label>
          <textarea
            rows={3}
            value={form.reason}
            onChange={(e) => setForm({ ...form, reason: e.target.value })}
            placeholder="Follow-up retinal screening"
          />

          <div style={{ height: 10 }} />
          <label>Status</label>
          <select
            value={form.status}
            onChange={(e) => setForm({ ...form, status: e.target.value })}
          >
            {STATUSES.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>

          <div style={{ height: 12 }} />
          <div className="row" style={{ gap: 8 }}>
            <button className="btn" type="submit" disabled={busy}>
              {editingId ? "Save changes" : "Create"}
            </button>
            {editingId && (
              <button className="btn secondary" type="button" onClick={resetForm}>
                Cancel edit
              </button>
            )}
          </div>
        </form>

        <div className="card">
          <h3>All appointments ({filtered.length})</h3>
          <table>
            <thead>
              <tr>
                <th>Patient</th>
                <th>Doctor</th>
                <th>Date</th>
                <th>Time</th>
                <th>Reason</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {filtered.length === 0 && (
                <tr>
                  <td colSpan={7} className="muted">
                    No appointments found.
                  </td>
                </tr>
              )}
              {filtered.map((r) => (
                <tr key={r.id}>
                  <td>{r.patient_name}</td>
                  <td>{r.doctor_name || "—"}</td>
                  <td>{r.appointment_date || toLocalParts(r.scheduled_at).date}</td>
                  <td>{r.appointment_time || toLocalParts(r.scheduled_at).time}</td>
                  <td style={{ maxWidth: 180 }}>{r.reason || r.notes || "—"}</td>
                  <td>
                    <span className="badge">{r.status}</span>
                  </td>
                  <td>
                    <div className="row" style={{ gap: 6, flexWrap: "wrap" }}>
                      <button className="btn secondary" type="button" onClick={() => startEdit(r)}>
                        Edit
                      </button>
                      {r.status !== "Completed" && r.status !== "Cancelled" && (
                        <button
                          className="btn secondary"
                          type="button"
                          onClick={() => markCompleted(r.id)}
                        >
                          Complete
                        </button>
                      )}
                      {r.status !== "Cancelled" && (
                        <button
                          className="btn secondary"
                          type="button"
                          onClick={() => cancelAppointment(r.id)}
                        >
                          Cancel
                        </button>
                      )}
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
