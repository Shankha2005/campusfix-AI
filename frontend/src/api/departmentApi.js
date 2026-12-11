import axiosClient from "./axiosClient.js";

export const departmentApi = {
  getDepartments() {
    return axiosClient.get("/departments");
  },

  getDepartment(id) {
    return axiosClient.get(`/departments/${id}`);
  },

  createDepartment(payload) {
    return axiosClient.post("/departments", payload);
  },

  updateDepartment(id, payload) {
    return axiosClient.put(`/departments/${id}`, payload);
  },

  deleteDepartment(id) {
    return axiosClient.delete(`/departments/${id}`);
  }
};