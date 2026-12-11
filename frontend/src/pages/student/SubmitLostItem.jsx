import { useState } from "react";
import { useNavigate } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import LostFoundForm from "../../components/lostfound/LostFoundForm.jsx";
import MatchSuggestion from "../../components/lostfound/MatchSuggestion.jsx";
import { lostFoundApi } from "../../api/lostFoundApi.js";

function SubmitLostItem() {
  const [loading, setLoading] = useState(false);
  const [match, setMatch] = useState(null);
  const [error, setError] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (payload, image) => {
    setLoading(true);
    setError("");

    try {
      let response;

      if (image) {
        const formData = new FormData();

        Object.entries(payload).forEach(([key, value]) => {
          formData.append(key, value);
        });

        formData.append("image", image);
        response = await lostFoundApi.submitLostWithImage(formData);
      } else {
        response = await lostFoundApi.submitLost(payload);
      }

      const data = response.data.data;
      setMatch(data.match_result?.best_match || null);

      if (!data.match_result?.best_match) {
        navigate("/student/lost-found");
      }
    } catch (err) {
      setError(err?.response?.data?.message || "Lost item submission failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <PageHeader
        title="Submit Lost Item"
        description="Give clear details so the system can find possible matches."
      />

      {error && <p className="form-error">{error}</p>}
      <MatchSuggestion match={match} />

      <LostFoundForm mode="lost" onSubmit={handleSubmit} loading={loading} />
    </>
  );
}

export default SubmitLostItem;