import PageHeader from "../../components/common/PageHeader.jsx";
import { useReports } from "../../hooks/useReports.js";

function AdminReports() {
  const { loading, downloadReport } = useReports();

  return (
    <>
      <PageHeader
        title="Admin Reports"
        description="Download complete reports for complaints, departments, hostels, and workers."
      />

      <div className="card-grid">
        <div className="dashboard-card">
          <h3>All Complaints</h3>
          <p className="muted-text">Complete issue and complaint export.</p>
          <button className="btn btn-primary" disabled={loading} onClick={() => downloadReport("complaints")}>
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>Department Summary</h3>
          <p className="muted-text">Department-wise complaint summary.</p>
          <button className="btn btn-primary" disabled={loading} onClick={() => downloadReport("departmentSummary")}>
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>Hostel Summary</h3>
          <p className="muted-text">Hostel and block-wise complaint summary.</p>
          <button className="btn btn-primary" disabled={loading} onClick={() => downloadReport("hostelSummary")}>
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>Worker Performance</h3>
          <p className="muted-text">Worker assignment and resolution performance.</p>
          <button className="btn btn-primary" disabled={loading} onClick={() => downloadReport("workerPerformance")}>
            Download CSV
          </button>
        </div>
      </div>
    </>
  );
}

export default AdminReports;