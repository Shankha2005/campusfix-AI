import { useState } from "react";
import SelectInput from "../forms/SelectInput.jsx";
import TextAreaInput from "../forms/TextAreaInput.jsx";

function StatusUpdateForm({ onSubmit, loading = false }) {
  const [form, setForm] = useState({
    status: "In Progress",
    note: ""
  });

  const handleChange = (event) => {
    setForm((prev) => ({
      ...prev,
      [event.target.name]: event.target.value
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onSubmit(form);
  };

  return (
    <form className="form-card" onSubmit={handleSubmit}>
      <SelectInput
        label="Status"
        name="status"
        value={form.status}
        onChange={handleChange}
        options={[
          { value: "In Progress", label: "In Progress" },
          { value: "Waiting for Material", label: "Waiting for Material" },
          { value: "Waiting for Approval", label: "Waiting for Approval" },
          { value: "Resolved", label: "Resolved" }
        ]}
      />

      <TextAreaInput
        label="Note"
        name="note"
        value={form.note}
        onChange={handleChange}
      />

      <button className="btn btn-primary" type="submit" disabled={loading}>
        Update Status
      </button>
    </form>
  );
}

export default StatusUpdateForm;