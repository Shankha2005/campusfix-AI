import { useState } from "react";
import TextInput from "../forms/TextInput.jsx";
import SelectInput from "../forms/SelectInput.jsx";

function ProfileForm({ user, onSubmit }) {
  const [form, setForm] = useState({
    name: user?.name || "",
    phone: user?.phone || "",
    gender: user?.gender || "male"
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
      </div>

      <div className="form-actions">
        <button className="btn btn-primary" type="submit">
          Update Profile
        </button>
      </div>
    </form>
  );
}

export default ProfileForm;