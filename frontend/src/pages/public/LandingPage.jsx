import { Link } from "react-router-dom";

function LandingPage() {
  return (
    <section className="hero-section">
      <div className="hero-card">
        <p className="eyebrow">Smart campus issue support</p>
        <h1>CampusFix AI</h1>
        <p>
          Report hostel complaints, sports facility issues, lost and found cases,
          mess problems, transport issues, and network problems from one clean portal.
        </p>

        <div className="hero-actions">
          <Link to="/signup" className="btn btn-primary">
            Get Started
          </Link>
          <Link to="/login" className="btn btn-outline">
            Login
          </Link>
        </div>
      </div>

      <div className="feature-grid">
        <div className="feature-card">
          <h3>Hostel Issues</h3>
          <p>Route hostel complaints to wardens and maintenance workers.</p>
        </div>

        <div className="feature-card">
          <h3>Sports & Gymkhana</h3>
          <p>Send gym, ground, court, and equipment issues to Sports Secretary.</p>
        </div>

        <div className="feature-card">
          <h3>Lost & Found</h3>
          <p>Match lost and found reports with smart text similarity.</p>
        </div>

        <div className="feature-card">
          <h3>AI Routing</h3>
          <p>Classify, prioritize, detect duplicates, and route issues faster.</p>
        </div>
      </div>
    </section>
  );
}

export default LandingPage;