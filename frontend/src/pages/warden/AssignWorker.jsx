import { useEffect, useMemo, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import TextAreaInput from "../../components/forms/TextAreaInput.jsx";
import { assignmentApi } from "../../api/assignmentApi.js";
import { complaintApi } from "../../api/complaintApi.js";
import { userApi } from "../../api/userApi.js";

function AssignWorker() {
  const [complaints, setComplaints] = useState([]);
  const [workers, setWorkers] = useState([]);
  const [form, setForm] = useState({
    complaint_id: "",
    assigned_to: "",
    assignment_note: ""
  });

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      const [complaintResponse, workerResponse] = await Promise.all([
        complaintApi.getComplaints(),
        userApi.getWorkers()
      ]);

      setComplaints(complaintResponse.data.data || []);
      setWorkers(workerResponse.data.data || []);
    }

    loadData();
  }, []);

  // Filter workers by compatible gender_zone for the selected complaint
  const eligibleWorkers = useMemo(() => {
    const selectedComplaint = complaints.find((c) => c.id === Number(form.complaint_id));
    if (!selectedComplaint || !selectedComplaint.gender_zone) {
      return workers;
    }

    const complaintZone = selectedComplaint.gender_zone;
    return workers.filter((worker) => {
      const access = worker.staff_profile?.allowed_hostel_gender;
      if (!access) return false;

      // Girls hostel complaint: allow girls_hostel, all_access, mixed, all, girls
      if (complaintZone === "girls") {
        return ["girls_hostel", "all_access", "mixed", "all", "girls"].includes(access);
      }
      // Boys hostel complaint: allow boys_hostel, all_access, mixed, all, boys
      if (complaintZone === "boys") {
        return ["boys_hostel", "all_access", "mixed", "all", "boys"].includes(access);
      }
      // Mixed zone: allow any
      return true;
    });
  }, [complaints, workers, form.complaint_id]);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setForm((prev) => ({
      ...prev,
      [name]: value
    }));
    // Clear worker selection when complaint changes
    if (name === "complaint_id") {
      setForm((prev) => ({ ...prev, assigned_to: "" }));
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setMessage("");
    setError("");

    try {
      await assignmentApi.createAssignment(form);
      setMessage("Complaint assigned successfully.");
      setForm({
        complaint_id: "",
        assigned_to: "",
        assignment_note: ""
      });
    } catch (err) {
      setError(err?.response?.data?.message || "Assignment failed");
    }
  };

  return (
    <>
      <PageHeader
        title="Assign Worker"
        description="Assign hostel maintenance complaints to eligible workers."
      />

      {message && <p className="alert alert-info">{message}</p>}
      {error && <p className="form-error">{error}</p>}

      <form className="form-card" onSubmit={handleSubmit}>
        <div className="form-grid">
          <SelectInput
            label="Complaint"
            name="complaint_id"
            value={form.complaint_id}
            onChange={handleChange}
            required
            options={[
              { value: "", label: "Select complaint" },
              ...complaints.map((complaint) => ({
                value: complaint.id,
                label: `#${complaint.id} - ${complaint.title} (${complaint.gender_zone || "no zone"})`
              }))
            ]}
          />

          <SelectInput
            label="Worker"
            name="assigned_to"
            value={form.assigned_to}
            onChange={handleChange}
            required
            options={[
              { value: "", label: "Select worker" },
              ...eligibleWorkers.map((worker) => ({
                value: worker.id,
                label: `${worker.name} - ${worker.staff_profile?.allowed_hostel_gender || "not configured"}`
              }))
            ]}
          />
        </div>

        <TextAreaInput
          label="Assignment Note"
          name="assignment_note"
          value={form.assignment_note}
          onChange={handleChange}
        />

        <div className="form-actions">
          <button className="btn btn-primary" type="submit">
            Assign Worker
          </button>
        </div>
      </form>
    </>
  );
}

export default AssignWorker;