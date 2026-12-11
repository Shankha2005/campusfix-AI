import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import StatCard from "../../components/dashboard/StatCard.jsx";
import ComplaintCard from "../../components/complaints/ComplaintCard.jsx";
import { dashboardApi } from "../../api/dashboardApi.js";

function StudentDashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await dashboardApi.student();
        setDashboard(response.data.data);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading student dashboard..." />;
  }

  return (
    <>
      <PageHeader
        title="Student Dashboard"
        description="Track your campus issues, complaint status, and lost/found reports."
        actions={
          <Link to="/student/submit-complaint" className="btn btn-primary">
            Submit Issue
          </Link>
        }
      />

      <div className="card-grid">
        <StatCard label="Total Complaints" value={dashboard?.total_complaints} />
        <StatCard label="Pending" value={dashboard?.pending_complaints} />
        <StatCard label="Resolved" value={dashboard?.resolved_complaints} />
        <StatCard label="Lost/Found Reports" value={dashboard?.lost_found_reports} />
      </div>

      <section className="section-block">
        <h2>Recent Complaints</h2>

        {dashboard?.recent_complaints?.length ? (
          <div className="item-list">
            {dashboard.recent_complaints.map((complaint) => (
              <ComplaintCard key={complaint.id} complaint={complaint} />
            ))}
          </div>
        ) : (
          <EmptyState
            title="No complaints yet"
            message="Submit your first issue to start tracking it."
          />
        )}
      </section>
    </>
  );
}

export default StudentDashboard;