import axiosClient from "./axiosClient.js";

export const complaintApi = {
  getCategories() {
    return axiosClient.get("/categories");
  },

  createComplaint(payload) {
    return axiosClient.post("/complaints", payload);
  },

  getComplaints() {
    return axiosClient.get("/complaints");
  },

  getComplaint(id) {
    return axiosClient.get(`/complaints/${id}`);
  },

  addComment(id, payload) {
    return axiosClient.post(`/complaints/${id}/comments`, payload);
  },

  updateStatus(id, payload) {
    return axiosClient.post(`/complaints/${id}/status`, payload);
  },

  reopen(id, payload) {
    return axiosClient.post(`/complaints/${id}/reopen`, payload);
  },

  escalate(id, payload) {
    return axiosClient.post(`/complaints/${id}/escalate`, payload);
  },

  reject(id, payload) {
    return axiosClient.post(`/complaints/${id}/reject`, payload);
  },

  uploadImage(id, formData) {
    return axiosClient.post(`/complaints/${id}/images`, formData, {
      headers: {
        "Content-Type": "multipart/form-data"
      }
    });
  }
};