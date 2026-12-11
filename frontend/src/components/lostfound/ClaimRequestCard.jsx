function ClaimRequestCard({ claim }) {
  return (
    <div className="item-card">
      <h3>Claim Request #{claim.id}</h3>
      <p>{claim.claim_note}</p>
      <div className="item-meta">
        <span>Status: {claim.status}</span>
        <span>Claimant: {claim.claimant?.name}</span>
      </div>
    </div>
  );
}

export default ClaimRequestCard;