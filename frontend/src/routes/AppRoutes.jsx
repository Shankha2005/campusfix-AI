import { Route, Routes } from "react-router-dom";

import ProtectedRoute from "./ProtectedRoute.jsx";
import RoleBasedRoute from "./RoleBasedRoute.jsx";

import PublicLayout from "../layouts/PublicLayout.jsx";
import StudentLayout from "../layouts/StudentLayout.jsx";
import WardenLayout from "../layouts/WardenLayout.jsx";
import WorkerLayout from "../layouts/WorkerLayout.jsx";
import SecretaryLayout from "../layouts/SecretaryLayout.jsx";
import AdminLayout from "../layouts/AdminLayout.jsx";

import LandingPage from "../pages/public/LandingPage.jsx";
import AboutPage from "../pages/public/AboutPage.jsx";
import ContactPage from "../pages/public/ContactPage.jsx";
import LoginPage from "../pages/public/LoginPage.jsx";
import SignupPage from "../pages/public/SignupPage.jsx";
import NotFoundPage from "../pages/public/NotFoundPage.jsx";

import StudentDashboard from "../pages/student/StudentDashboard.jsx";
import SubmitComplaint from "../pages/student/SubmitComplaint.jsx";
import MyComplaints from "../pages/student/MyComplaints.jsx";
import ComplaintDetails from "../pages/student/ComplaintDetails.jsx";
import LostFoundPage from "../pages/student/LostFoundPage.jsx";
import SubmitLostItem from "../pages/student/SubmitLostItem.jsx";
import SubmitFoundItem from "../pages/student/SubmitFoundItem.jsx";
import NotificationsPage from "../pages/student/NotificationsPage.jsx";
import FeedbackPage from "../pages/student/FeedbackPage.jsx";
import StudentProfile from "../pages/student/StudentProfile.jsx";

import WardenDashboard from "../pages/warden/WardenDashboard.jsx";
import HostelComplaints from "../pages/warden/HostelComplaints.jsx";
import AssignWorker from "../pages/warden/AssignWorker.jsx";
import WardenReports from "../pages/warden/WardenReports.jsx";

import WorkerDashboard from "../pages/worker/WorkerDashboard.jsx";
import AssignedTasks from "../pages/worker/AssignedTasks.jsx";
import ResolvedTasks from "../pages/worker/ResolvedTasks.jsx";

import SecretaryDashboard from "../pages/secretary/SecretaryDashboard.jsx";
import LostFoundRequests from "../pages/secretary/LostFoundRequests.jsx";
import SportsComplaints from "../pages/secretary/SportsComplaints.jsx";
import DepartmentReports from "../pages/secretary/DepartmentReports.jsx";

import AdminDashboard from "../pages/admin/AdminDashboard.jsx";
import ManageUsers from "../pages/admin/ManageUsers.jsx";
import ManageHostels from "../pages/admin/ManageHostels.jsx";
import ManageDepartments from "../pages/admin/ManageDepartments.jsx";
import AllComplaints from "../pages/admin/AllComplaints.jsx";
import AdminReports from "../pages/admin/AdminReports.jsx";

import { ROLES } from "../utils/constants.js";

function AppRoutes() {
  return (
    <Routes>
      <Route element={<PublicLayout />}>
        <Route path="/" element={<LandingPage />} />
        <Route path="/about" element={<AboutPage />} />
        <Route path="/contact" element={<ContactPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/signup" element={<SignupPage />} />
      </Route>

      <Route element={<ProtectedRoute />}>
        <Route element={<RoleBasedRoute allowedRoles={[ROLES.STUDENT, ROLES.WARDEN, ROLES.WORKER, ROLES.SECRETARY, ROLES.SUPER_ADMIN]} />}>
          <Route path="/complaints/:id" element={<ComplaintDetails />} />
        </Route>

        <Route element={<RoleBasedRoute allowedRoles={[ROLES.STUDENT]} />}>
          <Route element={<StudentLayout />}>
            <Route path="/student/dashboard" element={<StudentDashboard />} />
            <Route path="/student/submit-complaint" element={<SubmitComplaint />} />
            <Route path="/student/my-complaints" element={<MyComplaints />} />
            <Route path="/student/complaints/:id" element={<ComplaintDetails />} />
            <Route path="/student/lost-found" element={<LostFoundPage />} />
            <Route path="/student/lost-found/lost" element={<SubmitLostItem />} />
            <Route path="/student/lost-found/found" element={<SubmitFoundItem />} />
            <Route path="/student/notifications" element={<NotificationsPage />} />
            <Route path="/student/feedback/:complaintId" element={<FeedbackPage />} />
            <Route path="/student/profile" element={<StudentProfile />} />
          </Route>
        </Route>

        <Route element={<RoleBasedRoute allowedRoles={[ROLES.WARDEN, ROLES.SUPER_ADMIN]} />}>
          <Route element={<WardenLayout />}>
            <Route path="/warden/dashboard" element={<WardenDashboard />} />
            <Route path="/warden/complaints" element={<HostelComplaints />} />
            <Route path="/warden/assign-worker" element={<AssignWorker />} />
            <Route path="/warden/reports" element={<WardenReports />} />
          </Route>
        </Route>

        <Route element={<RoleBasedRoute allowedRoles={[ROLES.WORKER]} />}>
          <Route element={<WorkerLayout />}>
            <Route path="/worker/dashboard" element={<WorkerDashboard />} />
            <Route path="/worker/tasks" element={<AssignedTasks />} />
            <Route path="/worker/resolved" element={<ResolvedTasks />} />
          </Route>
        </Route>

        <Route element={<RoleBasedRoute allowedRoles={[ROLES.SECRETARY, ROLES.SUPER_ADMIN]} />}>
          <Route element={<SecretaryLayout />}>
            <Route path="/secretary/dashboard" element={<SecretaryDashboard />} />
            <Route path="/secretary/lost-found" element={<LostFoundRequests />} />
            <Route path="/secretary/sports" element={<SportsComplaints />} />
            <Route path="/secretary/reports" element={<DepartmentReports />} />
          </Route>
        </Route>

        <Route element={<RoleBasedRoute allowedRoles={[ROLES.SUPER_ADMIN]} />}>
          <Route element={<AdminLayout />}>
            <Route path="/admin/dashboard" element={<AdminDashboard />} />
            <Route path="/admin/users" element={<ManageUsers />} />
            <Route path="/admin/hostels" element={<ManageHostels />} />
            <Route path="/admin/departments" element={<ManageDepartments />} />
            <Route path="/admin/complaints" element={<AllComplaints />} />
            <Route path="/admin/reports" element={<AdminReports />} />
          </Route>
        </Route>
      </Route>

      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
}

export default AppRoutes;