function SearchInput({ value, onChange, placeholder = "Search..." }) {
  return (
    <input
      className="form-control"
      type="search"
      value={value}
      onChange={onChange}
      placeholder={placeholder}
    />
  );
}

export default SearchInput;