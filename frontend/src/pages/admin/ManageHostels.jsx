import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import TextInput from "../../components/forms/TextInput.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import { hostelApi } from "../../api/hostelApi.js";

function ManageHostels() {
  const [hostels, setHostels] = useState([]);
  const [loading, setLoading] = useState(true);
  const [form, setForm] = useState({
    name: "",
    gender_type: "boys",
    description: ""
  });

  const loadHostels = async () => {
    const response = await hostelApi.getHostels();
    setHostels(response.data.data || []);
  };

  useEffect(() => {
    async function load() {
      try {
        await loadHostels();
      } finally {
        setLoading(false);
      }
    }

    load();
  }, []);

  const handleChange = (event) => {
    setForm((prev) => ({
      ...prev,
      [event.target.name]: event.target.value
    }));
  };

  const createHostel = async (event) => {
    event.preventDefault();

    await hostelApi.createHostel(form);

    setForm({
      name: "",
      gender_type: "boys",
      description: ""
    });

    await loadHostels();
  };

  if (loading) {
    return <LoadingSpinner text="Loading hostels..." />;
  }

  return (
    <>
      <PageHeader
        title="Manage Hostels"
        description="Create and view hostel master data."
      />

      <form className="form-card" onSubmit={createHostel}>
        <div className="form-grid">
          <TextInput label="Hostel Name" name="name" value={form.name} onChange={handleChange} required />

          <SelectInput
            label="Gender Type"
            name="gender_type"
            value={form.gender_type}
            onChange={handleChange}
            options={[
              { value: "boys", label: "Boys" },
              { value: "girls", label: "Girls" },
              { value: "mixed", label: "Mixed" }
            ]}
          />

          <TextInput label="Description" name="description" value={form.description} onChange={handleChange} />
        </div>

        <div className="form-actions">
          <button className="btn btn-primary" type="submit">
            Add Hostel
          </button>
        </div>
      </form>

      <div className="table-card section-block">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Gender Type</th>
              <th>Blocks</th>
              <th>Description</th>
            </tr>
          </thead>

          <tbody>
            {hostels.map((hostel) => (
              <tr key={hostel.id}>
                <td>{hostel.name}</td>
                <td>{hostel.gender_type}</td>
                <td>{hostel.blocks?.length || 0}</td>
                <td>{hostel.description}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

export default ManageHostels;