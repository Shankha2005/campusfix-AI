import PriorityBadge from "../common/PriorityBadge.jsx";

function PriorityPreview({ priority }) {
  if (!priority) {
    return null;
  }

  return (
    <div className="alert alert-info">
      <strong>Predicted Priority:</strong>{" "}
      <PriorityBadge priority={priority.priority} />
      <span> Score: {priority.priority_score}</span>
    </div>
  );
}

export default PriorityPreview;