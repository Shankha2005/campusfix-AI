import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import StatCard from "../../components/dashboard/StatCard.jsx";
import ComplaintChart from "../../components/dashboard/ComplaintChart.jsx";
import HostelChart from "../../components/dashboard/HostelChart.jsx";
import { dashboardApi } from "../../api/dashboardApi.js";

function WardenDashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await dashboardApi.warden();
        setDashboard(response.data.data);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading warden dashboard..." />;
  }

  return (
    <>
      <PageHeader
        title="Warden Dashboard"
        description="Monitor hostel complaints, pending assignments, and worker progress."
      />

      <div className="card-grid">
        <StatCard label="Hostel Complaints" value={dashboard?.hostel_complaints} />
        <StatCard label="Pending Assignments" value={dashboard?.pending_assignments} />
        <StatCard label="Critical Complaints" value={dashboard?.critical_complaints} />
      </div>

      <div className="card-grid section-block">
        <HostelChart title="Hostel Wise" data={dashboard?.hostel_wise_counts || {}} />
        <ComplaintChart title="Block Wise" data={dashboard?.block_wise_counts || {}} />
        <ComplaintChart
          title="Worker Performance"
          data={Object.fromEntries(
            Object.entries(dashboard?.worker_performance_summary || {}).map(
              ([name, value]) => [name, `${value.resolved}/${value.assigned}`]
            )
          )}
        />
      </div>
    </>
  );
}

export default WardenDashboard;