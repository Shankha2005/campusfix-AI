import { Link } from "react-router-dom";
import StatusBadge from "../common/StatusBadge.jsx";
import { formatDate } from "../../utils/dateUtils.js";

function LostFoundCard({ item }) {
  return (
    <article className="item-card">
      <div className="item-card-header">
        <div>
          <h3>{item.title}</h3>
          <p>{item.description}</p>
        </div>

        <StatusBadge status={item.status} />
      </div>

      <div className="item-meta">
        <span>Type: {item.item_type}</span>
        <span>Report: {item.lost_or_found}</span>
        <span>Color: {item.color || "-"}</span>
        <span>Location: {item.location}</span>
        <span>Date: {formatDate(item.date_lost_or_found)}</span>
      </div>

      {item.matched_item_id && (
        <p className="alert alert-info">
          Possible match found with item #{item.matched_item_id}
        </p>
      )}

      <Link to={`/student/lost-found`} className="btn btn-outline">
        View Lost & Found
      </Link>
    </article>
  );
}

export default LostFoundCard;