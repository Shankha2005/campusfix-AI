import { useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import TextAreaInput from "../../components/forms/TextAreaInput.jsx";
import { feedbackApi } from "../../api/feedbackApi.js";

const ratingOptions = [
  { value: "5", label: "5 - Excellent" },
  { value: "4", label: "4 - Good" },
  { value: "3", label: "3 - Average" },
  { value: "2", label: "2 - Poor" },
  { value: "1", label: "1 - Very Poor" }
];

function FeedbackPage() {
  const { complaintId } = useParams();
  const navigate = useNavigate();

  const [form, setForm] = useState({
    rating: "5",
    comment: "",
    issue_resolved: "true",
    worker_behavior_rating: "5"
  });

  const [error, setError] = useState("");

  const handleChange = (event) => {
    setForm((prev) => ({
      ...prev,
      [event.target.name]: event.target.value
    }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");

    try {
      await feedbackApi.submitFeedback({
        complaint_id: complaintId,
        rating: Number(form.rating),
        comment: form.comment,
        issue_resolved: form.issue_resolved === "true",
        worker_behavior_rating: Number(form.worker_behavior_rating)
      });

      navigate(`/student/complaints/${complaintId}`);
    } catch (err) {
      setError(err?.response?.data?.message || "Feedback submission failed");
    }
  };

  return (
    <>
      <PageHeader
        title="Submit Feedback"
        description="Tell us whether the issue was actually solved."
      />

      {error && <p className="form-error">{error}</p>}

      <form className="form-card" onSubmit={handleSubmit}>
        <div className="form-grid">
          <SelectInput
            label="Overall Rating"
            name="rating"
            value={form.rating}
            onChange={handleChange}
            options={ratingOptions}
          />

          <SelectInput
            label="Issue Resolved?"
            name="issue_resolved"
            value={form.issue_resolved}
            onChange={handleChange}
            options={[
              { value: "true", label: "Yes" },
              { value: "false", label: "No" }
            ]}
          />

          <SelectInput
            label="Worker Behavior Rating"
            name="worker_behavior_rating"
            value={form.worker_behavior_rating}
            onChange={handleChange}
            options={ratingOptions}
          />
        </div>

        <TextAreaInput
          label="Comment"
          name="comment"
          value={form.comment}
          onChange={handleChange}
        />

        <div className="form-actions">
          <button className="btn btn-primary" type="submit">
            Submit Feedback
          </button>
        </div>
      </form>
    </>
  );
}

export default FeedbackPage;