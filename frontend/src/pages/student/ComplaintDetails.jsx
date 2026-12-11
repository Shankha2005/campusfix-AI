import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import StatusBadge from "../../components/common/StatusBadge.jsx";
import PriorityBadge from "../../components/common/PriorityBadge.jsx";
import ComplaintTimeline from "../../components/complaints/ComplaintTimeline.jsx";
import TextAreaInput from "../../components/forms/TextAreaInput.jsx";
import { complaintApi } from "../../api/complaintApi.js";

function ComplaintDetails() {
  const { id } = useParams();

  const [complaint, setComplaint] = useState(null);
  const [loading, setLoading] = useState(true);
  const [comment, setComment] = useState("");
  const [reopenReason, setReopenReason] = useState("");
  const [error, setError] = useState("");

  const loadComplaint = async () => {
    const response = await complaintApi.getComplaint(id);
    setComplaint(response.data.data);
  };

  useEffect(() => {
    async function load() {
      try {
        await loadComplaint();
      } finally {
        setLoading(false);
      }
    }

    load();
  }, [id]);

  const handleAddComment = async (event) => {
    event.preventDefault();

    if (!comment.trim()) {
      return;
    }

    await complaintApi.addComment(id, { comment });
    setComment("");
    await loadComplaint();
  };

  const handleReopen = async (event) => {
    event.preventDefault();
    setError("");

    try {
      await complaintApi.reopen(id, { reason: reopenReason });
      setReopenReason("");
      await loadComplaint();
    } catch (err) {
      setError(err?.response?.data?.message || "Could not reopen complaint");
    }
  };

  if (loading) {
    return <LoadingSpinner text="Loading complaint details..." />;
  }

  if (!complaint) {
    return <p>Complaint not found.</p>;
  }

  return (
    <>
      <PageHeader
        title={complaint.title}
        description={complaint.description}
        actions={<Link to="/student/my-complaints" className="btn btn-outline">Back</Link>}
      />

      {error && <p className="form-error">{error}</p>}

      <div className="details-grid">
        <section className="page-shell">
          <div className="badge-row">
            <StatusBadge status={complaint.status} />
            <PriorityBadge priority={complaint.priority} />
          </div>

          <div className="info-grid">
            <p><strong>Issue Type:</strong> {complaint.issue_type}</p>
            <p><strong>Category:</strong> {complaint.category?.name || "-"}</p>
            <p><strong>Department:</strong> {complaint.department?.name || "-"}</p>
            <p><strong>Hostel:</strong> {complaint.hostel?.name || "-"}</p>
            <p><strong>Block:</strong> {complaint.block?.block_name || "-"}</p>
            <p><strong>Location:</strong> {complaint.location_text || "-"}</p>
            <p><strong>Gender Zone:</strong> {complaint.gender_zone || "-"}</p>
            <p><strong>Priority Score:</strong> {complaint.priority_score}</p>
          </div>

          {complaint.status === "Resolved" && (
            <Link to={`/student/feedback/${complaint.id}`} className="btn btn-primary">
              Give Feedback
            </Link>
          )}
        </section>

        <section className="page-shell">
          <h2>Status Timeline</h2>
          <ComplaintTimeline history={complaint.status_history} />
        </section>
      </div>

      <section className="page-shell section-block">
        <h2>Comments</h2>

        {complaint.comments?.length ? (
          <div className="comment-list">
            {complaint.comments.map((item) => (
              <div className="comment-card" key={item.id}>
                <strong>{item.user?.name}</strong>
                <p>{item.comment}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="muted-text">No comments yet.</p>
        )}

        <form onSubmit={handleAddComment} className="inline-form">
          <TextAreaInput
            label="Add Comment"
            name="comment"
            value={comment}
            onChange={(event) => setComment(event.target.value)}
          />

          <button className="btn btn-primary" type="submit">
            Add Comment
          </button>
        </form>
      </section>

      {complaint.status === "Resolved" && (
        <section className="page-shell section-block">
          <h2>Issue still not fixed?</h2>
          <form onSubmit={handleReopen}>
            <TextAreaInput
              label="Reopen Reason"
              name="reopenReason"
              value={reopenReason}
              onChange={(event) => setReopenReason(event.target.value)}
              required
            />

            <button className="btn btn-danger-soft" type="submit">
              Reopen Complaint
            </button>
          </form>
        </section>
      )}
    </>
  );
}

export default ComplaintDetails;