import { useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import api from "../api/client";

export default function UploadPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function onFile(e) {
    const f = e.target.files?.[0];
    setFile(f || null);
    setPreview(f ? URL.createObjectURL(f) : "");
  }

  async function onSubmit(e) {
    e.preventDefault();
    if (!file) return;
    setBusy(true);
    setError("");
    try {
      const form = new FormData();
      form.append("patient_id", id);
      form.append("file", file);
      const { data } = await api.post("/api/scans/upload", form);
      const analyzed = await api.post(`/api/scans/${data.scan_id}/analyze`);
      navigate(`/analysis/${data.scan_id}`, { state: { upload: data, analysis: analyzed.data } });
    } catch (err) {
      setError(err.response?.data?.detail || "Upload or analysis failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <h2>Upload retina image</h2>
      <p className="muted">The image is stored first, then RetinaSense analysis runs.</p>
      {error && <div className="alert">{String(error)}</div>}
      <form className="card" onSubmit={onSubmit}>
        <label>Fundus photograph (JPEG or PNG)</label>
        <input type="file" accept="image/*" onChange={onFile} required />
        {preview && <img className="preview" src={preview} alt="Preview" style={{ marginTop: 12 }} />}
        <div style={{ height: 16 }} />
        <button className="btn teal" disabled={busy} type="submit">
          {busy ? "Uploading and analyzing…" : "Upload and analyze"}
        </button>
      </form>
    </div>
  );
}
