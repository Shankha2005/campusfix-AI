function TextAreaInput({
  label,
  name,
  value,
  onChange,
  placeholder = "",
  error = "",
  required = false,
  rows = 4
}) {
  return (
    <div className="form-field">
      {label && <label htmlFor={name}>{label}</label>}

      <textarea
        id={name}
        className="form-control"
        name={name}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        required={required}
        rows={rows}
      />

      {error && <span className="form-error">{error}</span>}
    </div>
  );
}

export default TextAreaInput;