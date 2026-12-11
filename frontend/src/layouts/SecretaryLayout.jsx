import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Sidebar from "../components/common/Sidebar.jsx";
import { secretaryNavItems } from "../utils/constants.js";

function SecretaryLayout() {
  return (
    <div className="dashboard-layout">
      <Sidebar title="Secretary" items={secretaryNavItems} />
      <div className="dashboard-main">
        <Navbar variant="dashboard" />
        <main className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default SecretaryLayout;