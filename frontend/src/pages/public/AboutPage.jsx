function AboutPage() {
  return (
    <div className="page-shell">
      <h1>About CampusFix AI</h1>
      <p className="muted-text">
        CampusFix AI is a student-first campus support platform for complaints,
        facility issues, lost and found, and department-level routing.
      </p>

      <div className="content-section">
        <h2>What it handles</h2>
        <ul>
          <li>Hostel maintenance and official hostel requests</li>
          <li>Sports, gymkhana, ground, and court facility issues</li>
          <li>Lost and found cases routed to SWB Secretary</li>
          <li>Mess, transport, internet, safety, and general campus issues</li>
        </ul>
      </div>
    </div>
  );
}

export default AboutPage;