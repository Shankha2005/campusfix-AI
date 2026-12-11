import { formatDateTime } from "../../utils/dateUtils.js";

function ComplaintTimeline({ history = [] }) {
  if (!history.length) {
    return <p className="muted-text">No status history yet.</p>;
  }

  return (
    <div className="timeline">
      {history.map((item) => (
        <div className="timeline-item" key={item.id}>
          <div className="timeline-dot" />
          <div>
            <strong>{item.new_status}</strong>
            <p>
              {item.old_status ? `${item.old_status} → ${item.new_status}` : item.new_status}
            </p>
            {item.note && <p className="muted-text">{item.note}</p>}
            <small>{formatDateTime(item.created_at)}</small>
          </div>
        </div>
      ))}
    </div>
  );
}

export default ComplaintTimeline;