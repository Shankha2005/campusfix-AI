import { Outlet } from "react-router-dom";
import Navbar from "../components/common/Navbar.jsx";
import Footer from "../components/common/Footer.jsx";

function PublicLayout() {
  return (
    <div className="app-layout">
      <Navbar variant="public" />
      <main className="main-content public-content">
        <Outlet />
      </main>
      <Footer />
    </div>
  );
}

export default PublicLayout;