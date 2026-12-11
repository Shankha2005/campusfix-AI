export const ROLES = {
  STUDENT: "student",
  WARDEN: "warden",
  WORKER: "worker",
  SECRETARY: "secretary",
  SUPER_ADMIN: "super_admin"
};

export const ISSUE_TYPES = {
  HOSTEL: "hostel",
  SPORTS: "sports",
  LOST_FOUND: "lost_found",
  MESS: "mess",
  TRANSPORT: "transport",
  NETWORK: "network",
  SECURITY: "security",
  GENERAL: "general"
};

export const COMPLAINT_STATUSES = {
  SUBMITTED: "Submitted",
  AI_CLASSIFIED: "AI Classified",
  ROUTED: "Routed",
  ASSIGNED: "Assigned",
  IN_PROGRESS: "In Progress",
  WAITING_FOR_MATERIAL: "Waiting for Material",
  WAITING_FOR_APPROVAL: "Waiting for Approval",
  RESOLVED: "Resolved",
  STUDENT_CONFIRMED: "Student Confirmed",
  REOPENED: "Reopened",
  ESCALATED: "Escalated",
  REJECTED: "Rejected"
};

export const PRIORITIES = {
  CRITICAL: "Critical",
  HIGH: "High",
  MEDIUM: "Medium",
  LOW: "Low"
};

export const studentNavItems = [
  { label: "Dashboard", path: "/student/dashboard" },
  { label: "Submit Issue", path: "/student/submit-complaint" },
  { label: "My Complaints", path: "/student/my-complaints" },
  { label: "Lost & Found", path: "/student/lost-found" },
  { label: "Notifications", path: "/student/notifications" },
  { label: "Profile", path: "/student/profile" }
];

export const wardenNavItems = [
  { label: "Dashboard", path: "/warden/dashboard" },
  { label: "Hostel Complaints", path: "/warden/complaints" },
  { label: "Assign Worker", path: "/warden/assign-worker" },
  { label: "Reports", path: "/warden/reports" }
];

export const workerNavItems = [
  { label: "Dashboard", path: "/worker/dashboard" },
  { label: "Assigned Tasks", path: "/worker/tasks" },
  { label: "Resolved Tasks", path: "/worker/resolved" }
];

export const secretaryNavItems = [
  { label: "Dashboard", path: "/secretary/dashboard" },
  { label: "Lost & Found", path: "/secretary/lost-found" },
  { label: "Sports Issues", path: "/secretary/sports" },
  { label: "Reports", path: "/secretary/reports" }
];

export const adminNavItems = [
  { label: "Dashboard", path: "/admin/dashboard" },
  { label: "Users", path: "/admin/users" },
  { label: "Hostels", path: "/admin/hostels" },
  { label: "Departments", path: "/admin/departments" },
  { label: "Complaints", path: "/admin/complaints" },
  { label: "Reports", path: "/admin/reports" }
];