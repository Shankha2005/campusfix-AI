import PageHeader from "../../components/common/PageHeader.jsx";
import { useReports } from "../../hooks/useReports.js";

function DepartmentReports() {
  const { loading, downloadReport } = useReports();

  return (
    <>
      <PageHeader
        title="Department Reports"
        description="Download department-level complaint and summary reports."
      />

      <div className="card-grid">
        <div className="dashboard-card">
          <h3>Department Summary</h3>
          <p className="muted-text">Summary by department and feedback rating.</p>
          <button
            className="btn btn-primary"
            disabled={loading}
            onClick={() => downloadReport("departmentSummary")}
          >
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>All Complaints</h3>
          <p className="muted-text">Complete issue list across departments.</p>
          <button
            className="btn btn-primary"
            disabled={loading}
            onClick={() => downloadReport("complaints")}
          >
            Download CSV
          </button>
        </div>
      </div>
    </>
  );
}

export default DepartmentReports;