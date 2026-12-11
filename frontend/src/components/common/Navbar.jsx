import { Link } from "react-router-dom";
import { Bell, LogOut, Moon, Sun } from "lucide-react";
import { useAuth } from "../../hooks/useAuth.js";
import { useNotifications } from "../../hooks/useNotifications.js";
import { useContext } from "react";
import { ThemeContext } from "../../context/ThemeContext.jsx";

function Navbar({ variant = "public" }) {
  const { user, isAuthenticated, logout } = useAuth();
  const { unreadCount } = useNotifications();
  const { theme, toggleTheme } = useContext(ThemeContext);

  return (
    <header className={`navbar navbar-${variant}`}>
      <Link to="/" className="brand">
        <span className="brand-mark">CF</span>
        <span>CampusFix AI</span>
      </Link>

      <nav className="navbar-actions">
        {variant === "public" && (
          <>
            <Link to="/about">About</Link>
            <Link to="/contact">Contact</Link>
            <Link to="/login" className="btn btn-outline">Login</Link>
            <Link to="/signup" className="btn btn-primary">Signup</Link>
          </>
        )}

        {variant === "dashboard" && (
          <>
            <button className="icon-btn" onClick={toggleTheme} aria-label="Toggle theme">
              {theme === "light" ? <Moon size={18} /> : <Sun size={18} />}
            </button>

            <button className="notification-button" aria-label="Notifications">
              <Bell size={18} />
              {unreadCount > 0 && <span className="notification-count">{unreadCount}</span>}
            </button>

            <span className="user-pill">{user?.name || "User"}</span>

            {isAuthenticated && (
              <button className="btn btn-danger-soft" onClick={logout}>
                <LogOut size={16} />
                Logout
              </button>
            )}
          </>
        )}
      </nav>
    </header>
  );
}

export default Navbar;