function ImageUpload({ label = "Upload Image", name = "image", onChange, error = "" }) {
  return (
    <div className="form-field">
      <label htmlFor={name}>{label}</label>

      <input
        id={name}
        className="form-control"
        type="file"
        name={name}
        accept="image/png,image/jpeg,image/jpg,image/webp"
        onChange={onChange}
      />

      {error && <span className="form-error">{error}</span>}
    </div>
  );
}

export default ImageUpload;