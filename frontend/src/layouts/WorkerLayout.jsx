import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Sidebar from "../components/common/Sidebar.jsx";
import { workerNavItems } from "../utils/constants.js";

function WorkerLayout() {
  return (
    <div className="dashboard-layout">
      <Sidebar title="Worker" items={workerNavItems} />
      <div className="dashboard-main">
        <Navbar variant="dashboard" />
        <main className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default WorkerLayout;