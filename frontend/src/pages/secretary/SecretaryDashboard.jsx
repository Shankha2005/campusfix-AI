import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import StatCard from "../../components/dashboard/StatCard.jsx";
import ComplaintChart from "../../components/dashboard/ComplaintChart.jsx";
import { dashboardApi } from "../../api/dashboardApi.js";

function SecretaryDashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await dashboardApi.secretary();
        setDashboard(response.data.data);
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading secretary dashboard..." />;
  }

  return (
    <>
      <PageHeader
        title="Secretary Dashboard"
        description="Track sports, SWB, mess, transport, network, and other department issues."
      />

      <div className="card-grid">
        <StatCard label="Department Complaints" value={dashboard?.department_complaints} />
        <StatCard label="Pending Complaints" value={dashboard?.pending_complaints} />
      </div>

      <div className="card-grid section-block">
        <ComplaintChart title="Category Wise" data={dashboard?.category_wise_counts || {}} />
        <ComplaintChart title="Issue Type Wise" data={dashboard?.issue_type_counts || {}} />
      </div>
    </>
  );
}

export default SecretaryDashboard;