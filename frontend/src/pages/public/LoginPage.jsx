import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";

import TextInput from "../../components/forms/TextInput.jsx";
import { useAuth } from "../../hooks/useAuth.js";
import { getDashboardPathForRole } from "../../utils/roleUtils.js";

function LoginPage() {
  const { login, loading } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const [form, setForm] = useState({
    email: "",
    password: ""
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
      const session = await login(form);
      const fallbackPath = getDashboardPathForRole(session.user.role);
      const redirectTo = location.state?.from?.pathname || fallbackPath;

      navigate(redirectTo, { replace: true });
    } catch (err) {
      setError(err?.response?.data?.message || "Login failed");
    }
  };

  return (
    <div className="auth-page">
      <form className="form-card auth-card" onSubmit={handleSubmit}>
        <h1>Login</h1>
        <p className="muted-text">Continue to your CampusFix AI dashboard.</p>

        {error && <p className="form-error">{error}</p>}

        <TextInput
          label="Email"
          name="email"
          type="email"
          value={form.email}
          onChange={handleChange}
          required
        />

        <TextInput
          label="Password"
          name="password"
          type="password"
          value={form.password}
          onChange={handleChange}
          required
        />

        <button className="btn btn-primary" type="submit" disabled={loading}>
          {loading ? "Logging in..." : "Login"}
        </button>

        <p className="muted-text">
          New here? <Link to="/signup">Create an account</Link>
        </p>
      </form>
    </div>
  );
}

export default LoginPage;