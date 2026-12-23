const DISEASE_COLORS = {
  Normal: "#067647",
  "Diabetic Retinopathy": "#b54708",
  Glaucoma: "#6941c6",
  Cataract: "#1570ef",
  AMD: "#b42318",
};

const FALLBACK_COLORS = ["#1a7a6d", "#0f3d68", "#1570ef", "#b54708", "#6941c6"];

function colorFor(disease, index) {
  return DISEASE_COLORS[disease] || FALLBACK_COLORS[index % FALLBACK_COLORS.length];
}

export default function DiseaseChart({ distribution }) {
  const entries = Object.entries(distribution).sort((a, b) => b[1] - a[1]);
  const total = entries.reduce((sum, [, count]) => sum + count, 0);

  if (total === 0) {
    return (
      <div className="chart-empty">
        <p className="muted">No analyzed scans yet.</p>
        <p className="muted chart-empty-sub">Upload and analyze retinal images to see disease distribution.</p>
      </div>
    );
  }

  let offset = 0;
  const segments = entries.map(([disease, count], i) => {
    const pct = (count / total) * 100;
    const start = offset;
    offset += pct;
    return { disease, count, pct, start, color: colorFor(disease, i) };
  });

  const gradient = segments
    .map((s) => `${s.color} ${s.start}% ${s.start + s.pct}%`)
    .join(", ");

  return (
    <div className="disease-chart">
      <div className="donut-wrap">
        <div className="donut" style={{ background: `conic-gradient(${gradient})` }}>
          <div className="donut-hole">
            <strong>{total}</strong>
            <span>Analyses</span>
          </div>
        </div>
      </div>
      <div className="disease-legend">
        {segments.map((s) => (
          <div className="legend-row" key={s.disease}>
            <span className="legend-swatch" style={{ background: s.color }} />
            <span className="legend-label">{s.disease}</span>
            <span className="legend-count">{s.count}</span>
            <span className="legend-pct">{s.pct.toFixed(0)}%</span>
          </div>
        ))}
      </div>
    </div>
  );
}
