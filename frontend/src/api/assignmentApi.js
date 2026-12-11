import axiosClient from "./axiosClient.js";

export const assignmentApi = {
  createAssignment(payload) {
    return axiosClient.post("/assignments", payload);
  },

  getMyTasks() {
    return axiosClient.get("/assignments/my-tasks");
  },

  updateTaskStatus(id, payload) {
    return axiosClient.put(`/assignments/${id}/status`, payload);
  },

  resolveTask(id, payload) {
    return axiosClient.post(`/assignments/${id}/resolve`, payload);
  }
};