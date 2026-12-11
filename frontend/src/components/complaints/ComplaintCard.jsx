import { Link } from "react-router-dom";

import PriorityBadge from "../common/PriorityBadge.jsx";
import StatusBadge from "../common/StatusBadge.jsx";
import { formatDateTime } from "../../utils/dateUtils.js";

function ComplaintCard({ complaint }) {
  return (
    <article className="item-card">
      <div className="item-card-header">
        <div>
          <h3>{complaint.title}</h3>
          <p>{complaint.description}</p>
        </div>

        <div className="badge-row">
          <StatusBadge status={complaint.status} />
          <PriorityBadge priority={complaint.priority} />
        </div>
      </div>

      <div className="item-meta">
        <span>Type: {complaint.issue_type}</span>
        <span>Category: {complaint.category?.name || complaint.predicted_category || "N/A"}</span>
        <span>Department: {complaint.department?.name || "Not routed"}</span>
        <span>Created: {formatDateTime(complaint.created_at)}</span>
      </div>

      <Link to={`/student/complaints/${complaint.id}`} className="btn btn-outline">
        View Details
      </Link>
    </article>
  );
}

export default ComplaintCard;