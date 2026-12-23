import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/client";

export default function AddPatientPage() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name: "", age: "", gender: "Female", phone: "", email: "", password: "",
  });
  const [error, setError] = useState("");
  const [temp, setTemp] = useState("");

  function set(k, v) {
    setForm((f) => ({ ...f, [k]: v }));
  }

  async function onSubmit(e) {
    e.preventDefault();
    setError("");
    try {
      const payload = {
        ...form,
        age: Number(form.age),
        password: form.password || undefined,
      };
      const { data } = await api.post("/api/patients", payload);
      setTemp(data.temporary_password || "");
      setTimeout(() => navigate(`/patients/${data.id}`), data.temporary_password ? 2500 : 400);
    } catch (err) {
      setError(err.response?.data?.detail || "Could not create patient");
    }
  }

  return (
    <div>
      <h2>Add Patient</h2>
      <p className="muted">Creates a patient record and a PATIENT login account.</p>
      {error && <div className="alert">{String(error)}</div>}
      {temp && <div className="alert ok">Temporary password: {temp}</div>}
      <form className="card form-grid" onSubmit={onSubmit}>
        <div><label>Name</label><input required value={form.name} onChange={(e) => set("name", e.target.value)} /></div>
        <div><label>Age</label><input required type="number" value={form.age} onChange={(e) => set("age", e.target.value)} /></div>
        <div>
          <label>Gender</label>
          <select value={form.gender} onChange={(e) => set("gender", e.target.value)}>
            <option>Female</option><option>Male</option><option>Other</option>
          </select>
        </div>
        <div><label>Phone</label><input required value={form.phone} onChange={(e) => set("phone", e.target.value)} /></div>
        <div className="span-2"><label>Email</label><input required type="email" value={form.email} onChange={(e) => set("email", e.target.value)} /></div>
        <div className="span-2"><label>Password (optional)</label><input type="password" value={form.password} onChange={(e) => set("password", e.target.value)} /></div>
        <div className="span-2"><button className="btn" type="submit">Save patient</button></div>
      </form>
    </div>
  );
}
