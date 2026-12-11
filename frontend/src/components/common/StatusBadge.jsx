import { getStatusClass } from "../../utils/statusUtils.js";

function StatusBadge({ status }) {
  return <span className={`badge ${getStatusClass(status)}`}>{status || "Unknown"}</span>;
}

export default StatusBadge;