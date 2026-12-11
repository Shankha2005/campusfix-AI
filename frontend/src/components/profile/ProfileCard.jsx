import RoleBadge from "../common/RoleBadge.jsx";

function ProfileCard({ user }) {
  if (!user) {
    return null;
  }

  return (
    <div className="page-shell">
      <h2>{user.name}</h2>
      <p className="muted-text">{user.email}</p>

      <div className="badge-row">
        <RoleBadge role={user.role} />
      </div>

      <div className="info-grid">
        <p><strong>Phone:</strong> {user.phone || "-"}</p>
        <p><strong>Gender:</strong> {user.gender || "-"}</p>
        <p><strong>Active:</strong> {user.is_active ? "Yes" : "No"}</p>
      </div>
    </div>
  );
}

export default ProfileCard;