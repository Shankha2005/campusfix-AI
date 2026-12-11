import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import ComplaintTable from "../../components/complaints/ComplaintTable.jsx";
import { complaintApi } from "../../api/complaintApi.js";

function AllComplaints() {
  const [complaints, setComplaints] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadComplaints() {
      try {
        const response = await complaintApi.getComplaints();
        setComplaints(response.data.data || []);
      } finally {
        setLoading(false);
      }
    }

    loadComplaints();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading all complaints..." />;
  }

  return (
    <>
      <PageHeader
        title="All Complaints"
        description="View all complaints and campus issues across the system."
      />

      <ComplaintTable complaints={complaints} />
    </>
  );
}

export default AllComplaints;