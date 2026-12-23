export default function StatCard({ label, value, icon, tone = "navy", hint }) {
  return (
    <div className={`stat-card tone-${tone}`}>
      <div className="stat-card-icon" aria-hidden>{icon}</div>
      <div className="stat-card-body">
        <span className="stat-card-label">{label}</span>
        <strong className="stat-card-value">{value}</strong>
        {hint && <span className="stat-card-hint">{hint}</span>}
      </div>
    </div>
  );
}
