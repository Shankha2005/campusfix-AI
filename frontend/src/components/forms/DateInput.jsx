function DateInput({ label, name, value, onChange, required = false }) {
  return (
    <div className="form-field">
      {label && <label htmlFor={name}>{label}</label>}

      <input
        id={name}
        className="form-control"
        type="date"
        name={name}
        value={value}
        onChange={onChange}
        required={required}
      />
    </div>
  );
}

export default DateInput;