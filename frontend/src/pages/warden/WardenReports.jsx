import PageHeader from "../../components/common/PageHeader.jsx";
import { useReports } from "../../hooks/useReports.js";

function WardenReports() {
  const { loading, downloadReport } = useReports();

  return (
    <>
      <PageHeader
        title="Warden Reports"
        description="Download hostel complaint and worker performance reports."
      />

      <div className="card-grid">
        <div className="dashboard-card">
          <h3>Hostel Summary</h3>
          <p className="muted-text">Block-wise and hostel-wise complaint summary.</p>
          <button
            className="btn btn-primary"
            disabled={loading}
            onClick={() => downloadReport("hostelSummary")}
          >
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>Worker Performance</h3>
          <p className="muted-text">Assigned and resolved task count per worker.</p>
          <button
            className="btn btn-primary"
            disabled={loading}
            onClick={() => downloadReport("workerPerformance")}
          >
            Download CSV
          </button>
        </div>

        <div className="dashboard-card">
          <h3>All Complaints</h3>
          <p className="muted-text">Full complaint report for hostel review.</p>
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

export default WardenReports;