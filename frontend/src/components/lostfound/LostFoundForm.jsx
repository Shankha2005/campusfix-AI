import { useState } from "react";

import DateInput from "../forms/DateInput.jsx";
import ImageUpload from "../forms/ImageUpload.jsx";
import TextAreaInput from "../forms/TextAreaInput.jsx";
import TextInput from "../forms/TextInput.jsx";

function LostFoundForm({ mode = "lost", onSubmit, loading = false }) {
  const [form, setForm] = useState({
    item_type: "",
    title: "",
    description: "",
    color: "",
    location: "",
    date_lost_or_found: ""
  });

  const [image, setImage] = useState(null);

  const handleChange = (event) => {
    setForm((prev) => ({
      ...prev,
      [event.target.name]: event.target.value
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onSubmit(form, image);
  };

  return (
    <form className="form-card" onSubmit={handleSubmit}>
      <div className="form-grid">
        <TextInput
          label="Item Type"
          name="item_type"
          value={form.item_type}
          onChange={handleChange}
          placeholder="Example: ID card, wallet, phone"
          required
        />

        <TextInput
          label="Title"
          name="title"
          value={form.title}
          onChange={handleChange}
          placeholder={mode === "lost" ? "Lost blue ID card" : "Found black phone"}
          required
        />

        <TextInput
          label="Color"
          name="color"
          value={form.color}
          onChange={handleChange}
        />

        <TextInput
          label="Location"
          name="location"
          value={form.location}
          onChange={handleChange}
          required
        />

        <DateInput
          label={mode === "lost" ? "Date Lost" : "Date Found"}
          name="date_lost_or_found"
          value={form.date_lost_or_found}
          onChange={handleChange}
        />

        <ImageUpload
          label="Optional Image"
          onChange={(event) => setImage(event.target.files?.[0] || null)}
        />
      </div>

      <TextAreaInput
        label="Description"
        name="description"
        value={form.description}
        onChange={handleChange}
        required
      />

      <div className="form-actions">
        <button className="btn btn-primary" type="submit" disabled={loading}>
          {loading ? "Submitting..." : mode === "lost" ? "Submit Lost Item" : "Submit Found Item"}
        </button>
      </div>
    </form>
  );
}

export default LostFoundForm;