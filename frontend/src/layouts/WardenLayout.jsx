import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Sidebar from "../components/common/Sidebar.jsx";
import { wardenNavItems } from "../utils/constants.js";

function WardenLayout() {
  return (
    <div className="dashboard-layout">
      <Sidebar title="Warden" items={wardenNavItems} />
      <div className="dashboard-main">
        <Navbar variant="dashboard" />
        <main className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default WardenLayout;