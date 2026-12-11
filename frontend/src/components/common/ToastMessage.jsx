function ToastMessage({ type = "info", message, onClose }) {
  if (!message) {
    return null;
  }

  return (
    <div className={`toast toast-${type}`}>
      <span>{message}</span>
      {onClose && (
        <button onClick={onClose} aria-label="Close toast">
          ×
        </button>
      )}
    </div>
  );
}

export default ToastMessage;