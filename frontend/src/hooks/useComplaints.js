import { useCallback, useState } from "react";
import { complaintApi } from "../api/complaintApi.js";

export function useComplaints() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const run = useCallback(async (callback) => {
    setLoading(true);
    setError("");

    try {
      const response = await callback();
      return response.data.data;
    } catch (err) {
      setError(err?.response?.data?.message || "Complaint request failed");
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    loading,
    error,
    getComplaints: () => run(() => complaintApi.getComplaints()),
    getComplaint: (id) => run(() => complaintApi.getComplaint(id)),
    createComplaint: (payload) => run(() => complaintApi.createComplaint(payload)),
    getCategories: () => run(() => complaintApi.getCategories())
  };
}