import axiosClient from "./axiosClient.js";

export const feedbackApi = {
  submitFeedback(payload) {
    return axiosClient.post("/feedback", payload);
  },

  getFeedback() {
    return axiosClient.get("/feedback");
  },

  getComplaintFeedback(complaintId) {
    return axiosClient.get(`/feedback/complaint/${complaintId}`);
  }
};