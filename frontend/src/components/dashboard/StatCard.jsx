function StatCard({ label, value, note }) {
  return (
    <div className="dashboard-card">
      <h3>{label}</h3>
      <strong>{value ?? 0}</strong>
      {note && <p className="muted-text">{note}</p>}
    </div>
  );
}

export default StatCard;