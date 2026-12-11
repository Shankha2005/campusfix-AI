import { useEffect, useState } from "react";

import SelectInput from "../forms/SelectInput.jsx";
import TextAreaInput from "../forms/TextAreaInput.jsx";
import TextInput from "../forms/TextInput.jsx";
import ImageUpload from "../forms/ImageUpload.jsx";
import { hostelApi } from "../../api/hostelApi.js";
import { complaintApi } from "../../api/complaintApi.js";
import { ISSUE_TYPES } from "../../utils/constants.js";

const issueTypeOptions = [
  { value: ISSUE_TYPES.HOSTEL, label: "Hostel Complaint / Request" },
  { value: ISSUE_TYPES.SPORTS, label: "Sports / Gymkhana Issue" },
  { value: ISSUE_TYPES.LOST_FOUND, label: "Lost and Found Related Issue" },
  { value: ISSUE_TYPES.MESS, label: "Mess / Food Issue" },
  { value: ISSUE_TYPES.TRANSPORT, label: "Bus / Transport Issue" },
  { value: ISSUE_TYPES.NETWORK, label: "Internet / Network Issue" },
  { value: ISSUE_TYPES.SECURITY, label: "Safety / Security Issue" },
  { value: ISSUE_TYPES.GENERAL, label: "Other Campus Issue" }
];

function ComplaintForm({ onSubmit, loading = false }) {
  const [form, setForm] = useState({
    title: "",
    description: "",
    issue_type: ISSUE_TYPES.HOSTEL,
    category_id: "",
    hostel_id: "",
    block_id: "",
    room_number: "",
    floor: "",
    location_text: "",
    affected_students_count: 1
  });

  const [categories, setCategories] = useState([]);
  const [hostels, setHostels] = useState([]);
  const [blocks, setBlocks] = useState([]);
  const [image, setImage] = useState(null);

  useEffect(() => {
    async function loadInitialData() {
      const [categoryResponse, hostelResponse] = await Promise.all([
        complaintApi.getCategories(),
        hostelApi.getHostels()
      ]);

      setCategories(categoryResponse.data.data || []);
      setHostels(hostelResponse.data.data || []);
    }

    loadInitialData();
  }, []);

  useEffect(() => {
    async function loadBlocks() {
      if (!form.hostel_id) {
        setBlocks([]);
        return;
      }

      const response = await hostelApi.getBlocks(form.hostel_id);
      setBlocks(response.data.data || []);
    }

    loadBlocks();
  }, [form.hostel_id]);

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
          label="Title"
          name="title"
          value={form.title}
          onChange={handleChange}
          required
        />

        <SelectInput
          label="Issue Type"
          name="issue_type"
          value={form.issue_type}
          onChange={handleChange}
          options={issueTypeOptions}
        />

        <SelectInput
          label="Category"
          name="category_id"
          value={form.category_id}
          onChange={handleChange}
          required
          options={[
            { value: "", label: "Select category" },
            ...categories.map((category) => ({
              value: category.id,
              label: category.name
            }))
          ]}
        />

        <TextInput
          label="Affected Students"
          name="affected_students_count"
          type="number"
          value={form.affected_students_count}
          onChange={handleChange}
        />

        {form.issue_type === ISSUE_TYPES.HOSTEL && (
          <>
            <SelectInput
              label="Hostel"
              name="hostel_id"
              value={form.hostel_id}
              onChange={handleChange}
              required
              options={[
                { value: "", label: "Select hostel" },
                ...hostels.map((hostel) => ({
                  value: hostel.id,
                  label: hostel.name
                }))
              ]}
            />

            <SelectInput
              label="Block"
              name="block_id"
              value={form.block_id}
              onChange={handleChange}
              options={[
                { value: "", label: "No block / not applicable" },
                ...blocks.map((block) => ({
                  value: block.id,
                  label: block.block_name
                }))
              ]}
            />

            <TextInput
              label="Room Number"
              name="room_number"
              value={form.room_number}
              onChange={handleChange}
            />

            <TextInput
              label="Floor"
              name="floor"
              type="number"
              value={form.floor}
              onChange={handleChange}
            />
          </>
        )}

        <TextInput
          label="Location"
          name="location_text"
          value={form.location_text}
          onChange={handleChange}
          placeholder="Example: Gymkhana, Library, Hostel corridor"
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
        rows={5}
      />

      <div className="form-actions">
        <button className="btn btn-primary" type="submit" disabled={loading}>
          {loading ? "Submitting..." : "Submit Issue"}
        </button>
      </div>
    </form>
  );
}

export default ComplaintForm;