import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Sidebar from "../components/common/Sidebar.jsx";
import { studentNavItems } from "../utils/constants.js";

function StudentLayout() {
  return (
    <div className="dashboard-layout">
      <Sidebar title="Student" items={studentNavItems} />
      <div className="dashboard-main">
        <Navbar variant="dashboard" />
        <main className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default StudentLayout;