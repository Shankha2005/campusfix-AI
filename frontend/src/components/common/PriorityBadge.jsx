import { getPriorityClass } from "../../utils/priorityUtils.js";

function PriorityBadge({ priority }) {
  return (
    <span className={`badge ${getPriorityClass(priority)}`}>
      {priority || "Medium"}
    </span>
  );
}

export default PriorityBadge;