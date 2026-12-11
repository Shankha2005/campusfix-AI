import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import RoleBadge from "../../components/common/RoleBadge.jsx";
import { userApi } from "../../api/userApi.js";

function ManageUsers() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");

  const loadUsers = async () => {
    const response = await userApi.getUsers();
    setUsers(response.data.data || []);
  };

  useEffect(() => {
    async function load() {
      try {
        await loadUsers();
      } finally {
        setLoading(false);
      }
    }

    load();
  }, []);

  const toggleUserActive = async (user) => {
    await userApi.updateUser(user.id, {
      is_active: !user.is_active
    });

    setMessage("User status updated.");
    await loadUsers();
  };

  const deleteUser = async (id) => {
    await userApi.deleteUser(id);
    setMessage("User deleted.");
    await loadUsers();
  };

  if (loading) {
    return <LoadingSpinner text="Loading users..." />;
  }

  return (
    <>
      <PageHeader
        title="Manage Users"
        description="View, deactivate, activate, and delete system users."
      />

      {message && <p className="alert alert-info">{message}</p>}

      <div className="table-card">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Email</th>
              <th>Role</th>
              <th>Active</th>
              <th>Actions</th>
            </tr>
          </thead>

          <tbody>
            {users.map((user) => (
              <tr key={user.id}>
                <td>{user.name}</td>
                <td>{user.email}</td>
                <td><RoleBadge role={user.role} /></td>
                <td>{user.is_active ? "Yes" : "No"}</td>
                <td>
                  <div className="button-row">
                    <button className="btn btn-outline" onClick={() => toggleUserActive(user)}>
                      {user.is_active ? "Deactivate" : "Activate"}
                    </button>

                    <button className="btn btn-danger-soft" onClick={() => deleteUser(user.id)}>
                      Delete
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

export default ManageUsers;