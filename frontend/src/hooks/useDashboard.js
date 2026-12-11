import { useCallback, useState } from "react";
import { dashboardApi } from "../api/dashboardApi.js";

export function useDashboard() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const loadDashboard = useCallback(async (role) => {
    setLoading(true);
    setError("");

    try {
      const apiCall = dashboardApi[role];

      if (!apiCall) {
        throw new Error("Invalid dashboard role");
      }

      const response = await apiCall();
      return response.data.data;
    } catch (err) {
      setError(err?.response?.data?.message || err.message || "Failed to load dashboard");
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    loading,
    error,
    loadDashboard
  };
}