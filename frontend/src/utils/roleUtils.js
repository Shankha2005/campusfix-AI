import { ROLES } from "./constants.js";

export function getDashboardPathForRole(role) {
  const map = {
    [ROLES.STUDENT]: "/student/dashboard",
    [ROLES.WARDEN]: "/warden/dashboard",
    [ROLES.WORKER]: "/worker/dashboard",
    [ROLES.SECRETARY]: "/secretary/dashboard",
    [ROLES.SUPER_ADMIN]: "/admin/dashboard"
  };

  return map[role] || "/";
}

export function isStaffRole(role) {
  return [ROLES.WARDEN, ROLES.WORKER, ROLES.SECRETARY, ROLES.SUPER_ADMIN].includes(role);
}