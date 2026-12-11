function ComplaintChart({ data = {}, title = "Complaint Summary" }) {
  const entries = Object.entries(data);

  return (
    <div className="dashboard-card">
      <h3>{title}</h3>

      {entries.length === 0 ? (
        <p className="muted-text">No data available.</p>
      ) : (
        <div className="mini-chart">
          {entries.map(([label, value]) => (
            <div className="mini-chart-row" key={label}>
              <span>{label}</span>
              <strong>{value}</strong>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default ComplaintChart;