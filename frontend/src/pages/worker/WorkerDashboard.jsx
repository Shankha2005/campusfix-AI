import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import StatCard from "../../components/dashboard/StatCard.jsx";
import { dashboardApi } from "../../api/dashboardApi.js";

function WorkerDashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await dashboardApi.worker();
        setDashboard(response.data.data);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading worker dashboard..." />;
  }

  return (
    <>
      <PageHeader
        title="Worker Dashboard"
        description="View your assigned tasks and resolution progress."
      />

      <div className="card-grid">
        <StatCard label="Assigned Tasks" value={dashboard?.assigned_tasks} />
        <StatCard label="In Progress" value={dashboard?.in_progress_tasks} />
        <StatCard label="Resolved Tasks" value={dashboard?.resolved_tasks} />
        <StatCard
          label="Avg Resolution Time"
          value={dashboard?.average_resolution_time_hours || "-"}
          note="hours"
        />
      </div>
    </>
  );
}

export default WorkerDashboard;