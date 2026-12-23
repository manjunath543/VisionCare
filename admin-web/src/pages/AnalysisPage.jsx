import { useEffect, useState } from "react";
import { Link, useLocation, useNavigate, useParams } from "react-router-dom";
import api from "../api/client";
import { mediaUrl } from "../api/mediaUrl";

const LABELS = [
  ["normal", "Normal"],
  ["diabetic_retinopathy", "Diabetic Retinopathy"],
  ["glaucoma", "Glaucoma"],
  ["cataract", "Cataract"],
  ["amd", "AMD"],
];

export default function AnalysisPage() {
  const { scanId } = useParams();
  const location = useLocation();
  const navigate = useNavigate();
  const [scan, setScan] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const analysis = location.state?.analysis;

  useEffect(() => {
    api.get(`/api/scans/${scanId}`)
      .then((r) => setScan(r.data))
      .catch((e) => setError(e.response?.data?.detail || "Scan not found"));
  }, [scanId]);

  const pred = analysis || scan?.prediction;
  const image = scan?.image_url;

  async function generate() {
    if (!pred?.prediction_id) return;
    setBusy(true);
    setError("");
    try {
      const { data } = await api.post("/api/reports/generate", { prediction_id: pred.prediction_id });
      navigate("/reports", { state: { created: data.id } });
    } catch (e) {
      setError(e.response?.data?.detail || "Could not generate report");
    } finally {
      setBusy(false);
    }
  }

  async function analyzeNow() {
    setBusy(true);
    try {
      const { data } = await api.post(`/api/scans/${scanId}/analyze`);
      const refreshed = await api.get(`/api/scans/${scanId}`);
      setScan({ ...refreshed.data, prediction: {
        prediction_id: data.prediction_id,
        disease: data.disease,
        confidence: data.confidence,
        normal: data.normal,
        diabetic_retinopathy: data.diabetic_retinopathy,
        glaucoma: data.glaucoma,
        cataract: data.cataract,
        amd: data.amd,
      }});
    } catch (e) {
      setError(e.response?.data?.detail || "Analysis failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <h2>Analysis result</h2>
      <p className="muted">Scan {scanId} {scan?.patient_name ? `· ${scan.patient_name}` : ""}</p>
      {error && <div className="alert">{String(error)}</div>}
      <div className="grid two">
        <div className="card">
          {image && <img className="preview" src={mediaUrl(image)} alt="Retina" />}
        </div>
        <div className="card">
          {!pred && (
            <>
              <p className="muted">This scan has not been analyzed yet.</p>
              <button className="btn teal" onClick={analyzeNow} disabled={busy}>Run analysis</button>
            </>
          )}
          {pred && (
            <>
              <div className="badge high">{pred.disease}</div>
              <h3 style={{ marginTop: 10 }}>{pred.confidence}% confidence</h3>
              <div className="bars" style={{ marginTop: 16 }}>
                {LABELS.map(([key, label]) => (
                  <div className="bar-row" key={key}>
                    <span>{label}</span>
                    <div className="bar"><span style={{ width: `${pred[key] || 0}%` }} /></div>
                    <b>{pred[key] ?? 0}</b>
                  </div>
                ))}
              </div>
              <div className="row" style={{ marginTop: 18 }}>
                <button className="btn" onClick={generate} disabled={busy}>Generate PDF report</button>
                {scan?.patient_numeric_id && (
                  <Link className="btn secondary" to={`/patients/${scan.patient_numeric_id}`}>Back to patient</Link>
                )}
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
