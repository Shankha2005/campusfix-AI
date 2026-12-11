import { Link } from "react-router-dom";

function NotFoundPage() {
  return (
    <div className="page-shell">
      <h1>404 - Page Not Found</h1>
      <p className="muted-text">The page you are looking for does not exist.</p>
      <Link to="/" className="btn btn-primary">
        Go Home
      </Link>
    </div>
  );
}

export default NotFoundPage;