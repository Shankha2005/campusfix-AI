import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import TextInput from "../../components/forms/TextInput.jsx";
import { departmentApi } from "../../api/departmentApi.js";

function ManageDepartments() {
  const [departments, setDepartments] = useState([]);
  const [loading, setLoading] = useState(true);

  const [form, setForm] = useState({
    name: "",
    department_type: "",
    description: ""
  });

  const loadDepartments = async () => {
    const response = await departmentApi.getDepartments();
    setDepartments(response.data.data || []);
  };

  useEffect(() => {
    async function load() {
      try {
        await loadDepartments();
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

  const createDepartment = async (event) => {
    event.preventDefault();

    await departmentApi.createDepartment(form);

    setForm({
      name: "",
      department_type: "",
      description: ""
    });

    await loadDepartments();
  };

  if (loading) {
    return <LoadingSpinner text="Loading departments..." />;
  }

  return (
    <>
      <PageHeader
        title="Manage Departments"
        description="Create and view departments used for issue routing."
      />

      <form className="form-card" onSubmit={createDepartment}>
        <div className="form-grid">
          <TextInput label="Department Name" name="name" value={form.name} onChange={handleChange} required />
          <TextInput label="Department Type" name="department_type" value={form.department_type} onChange={handleChange} required />
          <TextInput label="Description" name="description" value={form.description} onChange={handleChange} />
        </div>

        <div className="form-actions">
          <button className="btn btn-primary" type="submit">
            Add Department
          </button>
        </div>
      </form>

      <div className="table-card section-block">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Type</th>
              <th>Active</th>
              <th>Description</th>
            </tr>
          </thead>

          <tbody>
            {departments.map((department) => (
              <tr key={department.id}>
                <td>{department.name}</td>
                <td>{department.department_type}</td>
                <td>{department.is_active ? "Yes" : "No"}</td>
                <td>{department.description}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

export default ManageDepartments;