import { useEffect, useState } from "react";
import api from "../api/client";

export default function ReportsPage() {
  const [rows, setRows] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/api/reports")
      .then((r) => setRows(r.data))
      .catch((e) => setError(e.response?.data?.detail || "Failed to load reports"));
  }, []);

  async function download(id) {
    const res = await api.get(`/api/reports/${id}/download`, { responseType: "blob" });
    const url = URL.createObjectURL(res.data);
    const a = document.createElement("a");
    a.href = url;
    a.download = `visioncare_report_${id}.pdf`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div>
      <div className="page-header">
        <div>
          <h2>Reports</h2>
          <p className="muted">View and download AI screening PDFs.</p>
        </div>
      </div>
      {error && <div className="alert">{String(error)}</div>}
      <div className="card panel">
        <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>ID</th><th>Patient</th><th>Prediction</th><th>Confidence</th><th>Date</th><th></th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.report_id}>
                <td>{r.report_id}</td>
                <td>{r.patient_name} · {r.patient_id}</td>
                <td>{r.prediction}</td>
                <td>{r.confidence}%</td>
                <td>{new Date(r.date).toLocaleString()}</td>
                <td><button className="btn btn-sm secondary" onClick={() => download(r.report_id)}>Download PDF</button></td>
              </tr>
            ))}
          </tbody>
        </table>
        </div>
      </div>
    </div>
  );
}
