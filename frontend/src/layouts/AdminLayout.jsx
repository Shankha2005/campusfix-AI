import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Sidebar from "../components/common/Sidebar.jsx";
import { adminNavItems } from "../utils/constants.js";

function AdminLayout() {
  return (
    <div className="dashboard-layout">
      <Sidebar title="Admin" items={adminNavItems} />
      <div className="dashboard-main">
        <Navbar variant="dashboard" />
        <main className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default AdminLayout;