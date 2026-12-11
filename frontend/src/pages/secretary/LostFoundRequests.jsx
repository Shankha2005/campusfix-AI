import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import LostFoundCard from "../../components/lostfound/LostFoundCard.jsx";
import { lostFoundApi } from "../../api/lostFoundApi.js";

function LostFoundRequests() {
  const [items, setItems] = useState([]);
  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      try {
        const [itemsResponse, matchesResponse] = await Promise.all([
          lostFoundApi.getItems(),
          lostFoundApi.getMatches()
        ]);

        setItems(itemsResponse.data.data || []);
        setMatches(matchesResponse.data.data || []);
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  const handleClaimReview = async (claimId, action) => {
    setMessage("");
    setError("");

    try {
      await lostFoundApi.reviewClaim(claimId, { action, note: "" });
      setMessage(`Claim ${action.toLowerCase()}d successfully.`);
      // Refresh data
      const itemsResponse = await lostFoundApi.getItems();
      setItems(itemsResponse.data.data || []);
    } catch (err) {
      setError(err?.response?.data?.message || `Failed to ${action} claim`);
    }
  };

  if (loading) {
    return <LoadingSpinner text="Loading lost/found requests..." />;
  }

  return (
    <>
      <PageHeader
        title="Lost and Found Requests"
        description="SWB Secretary can review lost/found reports, possible matches, and claim requests."
      />

      {message && <p className="alert alert-success">{message}</p>}
      {error && <p className="form-error">{error}</p>}

      <section className="section-block">
        <h2>Pending Claims</h2>

        {items.length ? (
          <div className="item-list">
            {items
              .flatMap((item) =>
                (item.claims || []).map((claim) => ({
                  ...claim,
                  item_title: item.title,
                  item_id: item.id,
                  item_lost_or_found: item.lost_or_found,
                }))
              )
              .filter((claim) => claim.status === "Pending")
              .map((claim) => (
                <article className="item-card" key={claim.id}>
                  <div className="item-card-header">
                    <div>
                      <h3>Claim for: {claim.item_title}</h3>
                      <p>
                        <strong>Claimant:</strong> {claim.claimant_name || `User #${claim.claimant_id}`}
                        <br />
                        <strong>Note:</strong> {claim.claim_note}
                      </p>
                    </div>
                    <span className="status-badge status-pending">Pending</span>
                  </div>
                  <div className="button-row">
                    <button
                      className="btn btn-primary"
                      onClick={() => handleClaimReview(claim.id, "approve")}
                    >
                      Approve
                    </button>
                    <button
                      className="btn btn-danger"
                      onClick={() => handleClaimReview(claim.id, "reject")}
                    >
                      Reject
                    </button>
                  </div>
                </article>
              ))}
          </div>
        ) : (
          <EmptyState title="No pending claims" message="No claim requests awaiting review." />
        )}
      </section>

      <section className="section-block">
        <h2>Possible Matches</h2>

        {matches.length ? (
          <div className="item-list">
            {matches.map((item) => (
              <LostFoundCard key={item.id} item={item} />
            ))}
          </div>
        ) : (
          <EmptyState title="No matches" message="Possible matches will appear here." />
        )}
      </section>

      <section className="section-block">
        <h2>All Lost/Found Reports</h2>

        {items.length ? (
          <div className="item-list">
            {items.map((item) => (
              <LostFoundCard key={item.id} item={item} />
            ))}
          </div>
        ) : (
          <EmptyState title="No reports" message="No lost/found report submitted yet." />
        )}
      </section>
    </>
  );
}

export default LostFoundRequests;