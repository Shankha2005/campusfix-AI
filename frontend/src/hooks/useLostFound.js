import { useCallback, useState } from "react";
import { lostFoundApi } from "../api/lostFoundApi.js";

export function useLostFound() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const run = useCallback(async (callback) => {
    setLoading(true);
    setError("");

    try {
      const response = await callback();
      return response.data.data;
    } catch (err) {
      setError(err?.response?.data?.message || "Lost/found request failed");
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    loading,
    error,
    getItems: () => run(() => lostFoundApi.getItems()),
    getMatches: () => run(() => lostFoundApi.getMatches()),
    submitLost: (payload) => run(() => lostFoundApi.submitLost(payload)),
    submitFound: (payload) => run(() => lostFoundApi.submitFound(payload))
  };
}