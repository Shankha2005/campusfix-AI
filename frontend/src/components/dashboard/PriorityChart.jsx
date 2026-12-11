function PriorityChart({ data = {} }) {
  return (
    <div className="dashboard-card">
      <h3>Priority Summary</h3>

      {Object.entries(data).length === 0 ? (
        <p className="muted-text">No priority data.</p>
      ) : (
        <div className="mini-chart">
          {Object.entries(data).map(([priority, count]) => (
            <div className="mini-chart-row" key={priority}>
              <span>{priority}</span>
              <strong>{count}</strong>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default PriorityChart;