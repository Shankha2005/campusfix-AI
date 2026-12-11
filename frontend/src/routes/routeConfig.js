export const ROUTES = {
  PUBLIC: {
    LANDING: "/",
    ABOUT: "/about",
    CONTACT: "/contact",
    LOGIN: "/login",
    SIGNUP: "/signup"
  },

  STUDENT: {
    DASHBOARD: "/student/dashboard",
    SUBMIT_COMPLAINT: "/student/submit-complaint",
    MY_COMPLAINTS: "/student/my-complaints",
    LOST_FOUND: "/student/lost-found",
    NOTIFICATIONS: "/student/notifications",
    PROFILE: "/student/profile"
  },

  WARDEN: {
    DASHBOARD: "/warden/dashboard",
    COMPLAINTS: "/warden/complaints",
    ASSIGN_WORKER: "/warden/assign-worker",
    REPORTS: "/warden/reports"
  },

  WORKER: {
    DASHBOARD: "/worker/dashboard",
    TASKS: "/worker/tasks",
    RESOLVED_TASKS: "/worker/resolved"
  },

  SECRETARY: {
    DASHBOARD: "/secretary/dashboard",
    LOST_FOUND: "/secretary/lost-found",
    SPORTS: "/secretary/sports",
    REPORTS: "/secretary/reports"
  },

  ADMIN: {
    DASHBOARD: "/admin/dashboard",
    USERS: "/admin/users",
    HOSTELS: "/admin/hostels",
    DEPARTMENTS: "/admin/departments",
    COMPLAINTS: "/admin/complaints",
    REPORTS: "/admin/reports"
  }
};