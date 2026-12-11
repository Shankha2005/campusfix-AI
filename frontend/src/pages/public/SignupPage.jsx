import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import TextInput from "../../components/forms/TextInput.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import { useAuth } from "../../hooks/useAuth.js";
import { ROLES } from "../../utils/constants.js";
import { getDashboardPathForRole } from "../../utils/roleUtils.js";

const roleOptions = [
  { value: ROLES.STUDENT, label: "Student" }
];

function SignupPage() {
  const { signup, loading } = useAuth();
  const navigate = useNavigate();

  const [form, setForm] = useState({
    name: "",
    email: "",
    password: "",
    role: ROLES.STUDENT,
    gender: "male",
    phone: "",
    roll_number: "",
    department_name: "",
    allowed_hostel_gender: ""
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
      const payload = { ...form };

      if (payload.role !== ROLES.WORKER) {
        delete payload.allowed_hostel_gender;
      }

      const session = await signup(payload);
      navigate(getDashboardPathForRole(session.user.role), { replace: true });
    } catch (err) {
      setError(err?.response?.data?.message || "Signup failed");
    }
  };

  return (
    <div className="auth-page">
      <form className="form-card auth-card" onSubmit={handleSubmit}>
        <h1>Signup</h1>
        <p className="muted-text">Create your CampusFix AI account.</p>

        {error && <p className="form-error">{error}</p>}

        <div className="form-grid">
          <TextInput label="Name" name="name" value={form.name} onChange={handleChange} required />
          <TextInput label="Email" name="email" type="email" value={form.email} onChange={handleChange} required />
          <TextInput label="Password" name="password" type="password" value={form.password} onChange={handleChange} required />

          <SelectInput
            label="Role"
            name="role"
            value={form.role}
            onChange={handleChange}
            options={roleOptions}
          />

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

          <TextInput label="Phone" name="phone" value={form.phone} onChange={handleChange} />

          {form.role === ROLES.STUDENT && (
            <>
              <TextInput label="Roll Number" name="roll_number" value={form.roll_number} onChange={handleChange} />
              <TextInput label="Department" name="department_name" value={form.department_name} onChange={handleChange} />
            </>
          )}

          {form.role === ROLES.WORKER && (
            <SelectInput
              label="Hostel Access"
              name="allowed_hostel_gender"
              value={form.allowed_hostel_gender}
              onChange={handleChange}
              options={[
                { value: "", label: "Select access type" },
                { value: "boys_hostel", label: "Boys Hostel" },
                { value: "girls_hostel", label: "Girls Hostel" },
                { value: "all", label: "All" }
              ]}
            />
          )}
        </div>

        <div className="form-actions">
          <button className="btn btn-primary" type="submit" disabled={loading}>
            {loading ? "Creating..." : "Create Account"}
          </button>
        </div>

        <p className="muted-text">
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </form>
    </div>
  );
}

export default SignupPage;