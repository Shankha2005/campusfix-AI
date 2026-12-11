function DepartmentChart({ data = {} }) {
  return (
    <div className="dashboard-card">
      <h3>Department Summary</h3>

      <div className="mini-chart">
        {Object.entries(data).map(([department, count]) => (
          <div className="mini-chart-row" key={department}>
            <span>{department}</span>
            <strong>{count}</strong>
          </div>
        ))}
      </div>
    </div>
  );
}

export default DepartmentChart;