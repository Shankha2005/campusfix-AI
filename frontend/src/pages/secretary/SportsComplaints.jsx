import { useEffect, useMemo, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import ComplaintCard from "../../components/complaints/ComplaintCard.jsx";
import ComplaintFilters from "../../components/complaints/ComplaintFilters.jsx";
import { complaintApi } from "../../api/complaintApi.js";

function SportsComplaints() {
  const [complaints, setComplaints] = useState([]);
  const [loading, setLoading] = useState(true);

  const [filters, setFilters] = useState({
    search: "",
    status: "",
    priority: ""
  });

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

  const filtered = useMemo(() => {
    return complaints
      .filter((complaint) => complaint.issue_type === "sports")
      .filter((complaint) => {
        const text = `${complaint.title} ${complaint.description}`.toLowerCase();

        return (
          text.includes(filters.search.toLowerCase()) &&
          (filters.status ? complaint.status === filters.status : true) &&
          (filters.priority ? complaint.priority === filters.priority : true)
        );
      });
  }, [complaints, filters]);

  if (loading) {
    return <LoadingSpinner text="Loading sports complaints..." />;
  }

  return (
    <>
      <PageHeader
        title="Sports & Gymkhana Issues"
        description="Review gym, ground, court, equipment, and sports facility complaints."
      />

      <ComplaintFilters filters={filters} onFilterChange={setFilters} />

      {filtered.length ? (
        <div className="item-list">
          {filtered.map((complaint) => (
            <ComplaintCard key={complaint.id} complaint={complaint} />
          ))}
        </div>
      ) : (
        <EmptyState title="No sports issues" message="No sports/gymkhana issue found." />
      )}
    </>
  );
}

export default SportsComplaints;