import { useEffect, useMemo, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import ComplaintCard from "../../components/complaints/ComplaintCard.jsx";
import ComplaintFilters from "../../components/complaints/ComplaintFilters.jsx";
import { complaintApi } from "../../api/complaintApi.js";
import { useAuth } from "../../hooks/useAuth.js";

function HostelComplaints() {
  const [complaints, setComplaints] = useState([]);
  const [loading, setLoading] = useState(true);
  const { user } = useAuth();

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

  // Filter complaints by warden's assigned hostel/gender zone
  const scopedComplaints = useMemo(() => {
    if (!user?.staff_profile) return complaints;

    const { assigned_hostel_id, allowed_hostel_gender } = user.staff_profile;

    return complaints.filter((complaint) => {
      if (complaint.issue_type !== "hostel") return true;

      // If warden has assigned hostel, filter by hostel_id
      if (assigned_hostel_id && complaint.hostel_id) {
        return complaint.hostel_id === assigned_hostel_id;
      }

      // If warden has allowed hostel gender, filter by gender_zone
      if (allowed_hostel_gender && complaint.gender_zone) {
        const access = allowed_hostel_gender;
        const zone = complaint.gender_zone;

        if (zone === "girls") {
          return ["girls_hostel", "all_access", "mixed", "all", "girls"].includes(access);
        }
        if (zone === "boys") {
          return ["boys_hostel", "all_access", "mixed", "all", "boys"].includes(access);
        }
      }

      return true;
    });
  }, [complaints, user]);

  const filtered = useMemo(() => {
    return scopedComplaints.filter((complaint) => {
      const text = `${complaint.title} ${complaint.description}`.toLowerCase();

      return (
        text.includes(filters.search.toLowerCase()) &&
        (filters.status ? complaint.status === filters.status : true) &&
        (filters.priority ? complaint.priority === filters.priority : true)
      );
    });
  }, [scopedComplaints, filters]);

  if (loading) {
    return <LoadingSpinner text="Loading hostel complaints..." />;
  }

  return (
    <>
      <PageHeader
        title="Hostel Complaints"
        description="Review hostel maintenance complaints and official hostel requests."
      />

      <ComplaintFilters filters={filters} onFilterChange={setFilters} />

      {filtered.length ? (
        <div className="item-list">
          {filtered.map((complaint) => (
            <ComplaintCard key={complaint.id} complaint={complaint} />
          ))}
        </div>
      ) : (
        <EmptyState title="No hostel complaints" message="No complaint found for selected filters." />
      )}
    </>
  );
}

export default HostelComplaints;