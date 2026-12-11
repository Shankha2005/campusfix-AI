function MatchSuggestion({ match }) {
  if (!match) {
    return null;
  }

  return (
    <div className="alert alert-info">
      <strong>Possible match found</strong>
      <p>
        Item #{match.item_id}: {match.title} — Similarity: {match.similarity}
      </p>
    </div>
  );
}

export default MatchSuggestion;