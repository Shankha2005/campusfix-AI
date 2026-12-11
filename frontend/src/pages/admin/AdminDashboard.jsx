import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import StatCard from "../../components/dashboard/StatCard.jsx";
import ComplaintChart from "../../components/dashboard/ComplaintChart.jsx";
import HostelChart from "../../components/dashboard/HostelChart.jsx";
import { dashboardApi } from "../../api/dashboardApi.js";

function AdminDashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await dashboardApi.admin();
        setDashboard(response.data.data);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading admin dashboard..." />;
  }

  return (
    <>
      <PageHeader
        title="Admin Dashboard"
        description="System-wide overview of users, complaints, departments, and feedback."
      />

      <div className="card-grid">
        <StatCard label="Total Users" value={dashboard?.total_users} />
        <StatCard label="Total Complaints" value={dashboard?.total_complaints} />
        <StatCard label="Average Feedback" value={dashboard?.feedback_average || "-"} />
        <StatCard
          label="Average Resolution"
          value={dashboard?.average_resolution_time_hours || "-"}
          note="hours"
        />
      </div>

      <div className="card-grid section-block">
        <ComplaintChart title="Status Wise" data={dashboard?.complaints_by_status || {}} />
        <ComplaintChart title="Category Wise" data={dashboard?.complaints_by_category || {}} />
        <HostelChart data={dashboard?.complaints_by_hostel || {}} />
      </div>
    </>
  );
}

export default AdminDashboard;