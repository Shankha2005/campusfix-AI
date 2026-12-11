import { useState } from "react";
import { useNavigate } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import ComplaintForm from "../../components/complaints/ComplaintForm.jsx";
import { complaintApi } from "../../api/complaintApi.js";

function SubmitComplaint() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (payload, image) => {
    setLoading(true);
    setError("");

    try {
      const response = await complaintApi.createComplaint(payload);
      const complaint = response.data.data;

      if (image) {
        const formData = new FormData();
        formData.append("image", image);
        formData.append("image_type", "complaint");
        await complaintApi.uploadImage(complaint.id, formData);
      }

      navigate(`/student/complaints/${complaint.id}`);
    } catch (err) {
      setError(err?.response?.data?.message || "Complaint submission failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <PageHeader
        title="Submit Issue"
        description="Choose hostel, sports, lost/found, mess, transport, network, safety, or other campus issue."
      />

      {error && <p className="form-error">{error}</p>}

      <ComplaintForm onSubmit={handleSubmit} loading={loading} />
    </>
  );
}

export default SubmitComplaint;