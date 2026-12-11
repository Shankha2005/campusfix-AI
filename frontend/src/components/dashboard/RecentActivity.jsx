import { formatDateTime } from "../../utils/dateUtils.js";
import StatusBadge from "../common/StatusBadge.jsx";

function RecentActivity({ items = [], title = "Recent Activity" }) {
  return (
    <section className="page-shell section-block">
      <h2>{title}</h2>

      {items.length === 0 ? (
        <p className="muted-text">No recent activity.</p>
      ) : (
        <div className="item-list">
          {items.map((item) => (
            <div className="activity-row" key={item.id}>
              <div>
                <strong>{item.title}</strong>
                <p>{item.issue_type || item.notification_type || "Activity"}</p>
                <small>{formatDateTime(item.created_at)}</small>
              </div>

              {item.status && <StatusBadge status={item.status} />}
            </div>
          ))}
        </div>
      )}
    </section>
  );
}

export default RecentActivity;