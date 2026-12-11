import { useEffect, useMemo, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import ComplaintCard from "../../components/complaints/ComplaintCard.jsx";
import ComplaintFilters from "../../components/complaints/ComplaintFilters.jsx";
import { complaintApi } from "../../api/complaintApi.js";

function MyComplaints() {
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

  const filteredComplaints = useMemo(() => {
    return complaints.filter((complaint) => {
      const searchText = `${complaint.title} ${complaint.description}`.toLowerCase();

      const matchesSearch = searchText.includes(filters.search.toLowerCase());
      const matchesStatus = filters.status ? complaint.status === filters.status : true;
      const matchesPriority = filters.priority ? complaint.priority === filters.priority : true;

      return matchesSearch && matchesStatus && matchesPriority;
    });
  }, [complaints, filters]);

  if (loading) {
    return <LoadingSpinner text="Loading complaints..." />;
  }

  return (
    <>
      <PageHeader
        title="My Complaints"
        description="View and filter your submitted campus issues."
      />

      <ComplaintFilters filters={filters} onFilterChange={setFilters} />

      {filteredComplaints.length ? (
        <div className="item-list">
          {filteredComplaints.map((complaint) => (
            <ComplaintCard key={complaint.id} complaint={complaint} />
          ))}
        </div>
      ) : (
        <EmptyState title="No complaints found" message="Try changing your filters." />
      )}
    </>
  );
}

export default MyComplaints;