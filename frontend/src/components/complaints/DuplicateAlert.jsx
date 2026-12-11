function DuplicateAlert({ duplicate }) {
  if (!duplicate?.is_duplicate) {
    return null;
  }

  return (
    <div className="alert alert-warning">
      <strong>Possible duplicate found.</strong>
      <p>
        Similarity: {duplicate.best_match?.similarity}. Existing complaint:
        {" "}
        {duplicate.best_match?.title}
      </p>
    </div>
  );
}

export default DuplicateAlert;