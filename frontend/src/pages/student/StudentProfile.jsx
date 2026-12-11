import { useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import TextInput from "../../components/forms/TextInput.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import { useAuth } from "../../hooks/useAuth.js";

function StudentProfile() {
  const { user, updateProfile } = useAuth();

  const [form, setForm] = useState({
    name: user?.name || "",
    phone: user?.phone || "",
    gender: user?.gender || "male",
    roll_number: user?.student_profile?.roll_number || "",
    department_name: user?.student_profile?.department_name || "",
    room_number: user?.student_profile?.room_number || "",
    year: user?.student_profile?.year || ""
  });

  const [message, setMessage] = useState("");

  const handleChange = (event) => {
    setForm((prev) => ({
      ...prev,
      [event.target.name]: event.target.value
    }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setMessage("");

    await updateProfile(form);
    setMessage("Profile updated successfully.");
  };

  return (
    <>
      <PageHeader
        title="Student Profile"
        description="Update your personal and student details."
      />

      {message && <p className="alert alert-info">{message}</p>}

      <form className="form-card" onSubmit={handleSubmit}>
        <div className="form-grid">
          <TextInput label="Name" name="name" value={form.name} onChange={handleChange} />
          <TextInput label="Phone" name="phone" value={form.phone} onChange={handleChange} />

          <SelectInput
            label="Gender"
            name="gender"
            value={form.gender}
            onChange={handleChange}
            options={[
              { value: "male", label: "Male" },
              { value: "female", label: "Female" },
              { value: "other", label: "Other" }
            ]}
          />

          <TextInput label="Roll Number" name="roll_number" value={form.roll_number} onChange={handleChange} />
          <TextInput label="Department" name="department_name" value={form.department_name} onChange={handleChange} />
          <TextInput label="Room Number" name="room_number" value={form.room_number} onChange={handleChange} />
          <TextInput label="Year" name="year" value={form.year} onChange={handleChange} />
        </div>

        <div className="form-actions">
          <button className="btn btn-primary" type="submit">
            Update Profile
          </button>
        </div>
      </form>
    </>
  );
}

export default StudentProfile;