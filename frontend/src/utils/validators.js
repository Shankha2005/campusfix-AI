export function isEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

export function isRequired(value) {
  return value !== undefined && value !== null && String(value).trim() !== "";
}

export function validatePassword(password) {
  if (!password || password.length < 6) {
    return "Password must be at least 6 characters long.";
  }

  return "";
}