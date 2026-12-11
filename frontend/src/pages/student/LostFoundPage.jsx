import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import LostFoundCard from "../../components/lostfound/LostFoundCard.jsx";
import { lostFoundApi } from "../../api/lostFoundApi.js";

function LostFoundPage() {
  const [items, setItems] = useState([]);
  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadItems() {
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

    loadItems();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading lost and found..." />;
  }

  return (
    <>
      <PageHeader
        title="Lost and Found"
        description="Submit lost or found items and check possible matches."
        actions={
          <div className="button-row">
            <Link className="btn btn-primary" to="/student/lost-found/lost">
              Submit Lost Item
            </Link>
            <Link className="btn btn-outline" to="/student/lost-found/found">
              Submit Found Item
            </Link>
          </div>
        }
      />

      {matches.length > 0 && (
        <section className="page-shell section-block">
          <h2>Possible Matches</h2>
          <div className="item-list">
            {matches.map((item) => (
              <LostFoundCard key={item.id} item={item} />
            ))}
          </div>
        </section>
      )}

      <section className="section-block">
        <h2>My Lost/Found Reports</h2>

        {items.length ? (
          <div className="item-list">
            {items.map((item) => (
              <LostFoundCard key={item.id} item={item} />
            ))}
          </div>
        ) : (
          <EmptyState
            title="No reports yet"
            message="Submit a lost or found item to start."
          />
        )}
      </section>
    </>
  );
}

export default LostFoundPage;