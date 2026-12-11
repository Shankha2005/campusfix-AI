function TextInput({
  label,
  name,
  value,
  onChange,
  type = "text",
  placeholder = "",
  error = "",
  required = false
}) {
  return (
    <div className="form-field">
      {label && <label htmlFor={name}>{label}</label>}

      <input
        id={name}
        className="form-control"
        type={type}
        name={name}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        required={required}
      />

      {error && <span className="form-error">{error}</span>}
    </div>
  );
}

export default TextInput;