function RoleBadge({ role }) {
  return <span className="badge badge-neutral">{role || "user"}</span>;
}

export default RoleBadge;