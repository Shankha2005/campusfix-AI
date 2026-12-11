function SelectInput({
  label,
  name,
  value,
  onChange,
  options = [],
  error = "",
  required = false
}) {
  return (
    <div className="form-field">
      {label && <label htmlFor={name}>{label}</label>}

      <select
        id={name}
        className="form-control"
        name={name}
        value={value}
        onChange={onChange}
        required={required}
      >
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>

      {error && <span className="form-error">{error}</span>}
    </div>
  );
}

export default SelectInput;