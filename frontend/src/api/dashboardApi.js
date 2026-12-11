import axiosClient from "./axiosClient.js";

export const dashboardApi = {
  student() {
    return axiosClient.get("/dashboard/student");
  },

  warden() {
    return axiosClient.get("/dashboard/warden");
  },

  worker() {
    return axiosClient.get("/dashboard/worker");
  },

  secretary() {
    return axiosClient.get("/dashboard/secretary");
  },

  admin() {
    return axiosClient.get("/dashboard/admin");
  }
};