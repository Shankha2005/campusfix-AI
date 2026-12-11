import { useState } from "react";
import { useNavigate } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import LostFoundForm from "../../components/lostfound/LostFoundForm.jsx";
import MatchSuggestion from "../../components/lostfound/MatchSuggestion.jsx";
import { lostFoundApi } from "../../api/lostFoundApi.js";

function SubmitFoundItem() {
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
        response = await lostFoundApi.submitFoundWithImage(formData);
      } else {
        response = await lostFoundApi.submitFound(payload);
      }

      const data = response.data.data;
      setMatch(data.match_result?.best_match || null);

      if (!data.match_result?.best_match) {
        navigate("/student/lost-found");
      }
    } catch (err) {
      setError(err?.response?.data?.message || "Found item submission failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <PageHeader
        title="Submit Found Item"
        description="Submit details of the item you found so the owner can claim it."
      />

      {error && <p className="form-error">{error}</p>}
      <MatchSuggestion match={match} />

      <LostFoundForm mode="found" onSubmit={handleSubmit} loading={loading} />
    </>
  );
}

export default SubmitFoundItem;