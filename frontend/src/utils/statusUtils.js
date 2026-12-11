export function getStatusClass(status) {
  const normalized = String(status || "").toLowerCase();

  if (normalized.includes("resolved") || normalized.includes("confirmed")) {
    return "badge-success";
  }

  if (normalized.includes("progress") || normalized.includes("assigned")) {
    return "badge-info";
  }

  if (normalized.includes("reopened") || normalized.includes("escalated")) {
    return "badge-warning";
  }

  if (normalized.includes("rejected")) {
    return "badge-danger";
  }

  return "badge-neutral";
}