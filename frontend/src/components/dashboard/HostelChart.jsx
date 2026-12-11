function HostelChart({ data = {} }) {
  return (
    <div className="dashboard-card">
      <h3>Hostel Summary</h3>

      <div className="mini-chart">
        {Object.entries(data).map(([hostel, count]) => (
          <div className="mini-chart-row" key={hostel}>
            <span>{hostel}</span>
            <strong>{count}</strong>
          </div>
        ))}
      </div>
    </div>
  );
}

export default HostelChart;