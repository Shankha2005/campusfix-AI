export function getPriorityClass(priority) {
  const normalized = String(priority || "").toLowerCase();

  if (normalized === "critical") {
    return "badge-danger";
  }

  if (normalized === "high") {
    return "badge-warning";
  }

  if (normalized === "medium") {
    return "badge-info";
  }

  if (normalized === "low") {
    return "badge-success";
  }

  return "badge-neutral";
}