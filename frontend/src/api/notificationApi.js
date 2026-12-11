import axiosClient from "./axiosClient.js";

export const notificationApi = {
  getNotifications() {
    return axiosClient.get("/notifications");
  },

  markRead(id) {
    return axiosClient.put(`/notifications/${id}/read`);
  },

  markAllRead() {
    return axiosClient.put("/notifications/read-all");
  }
};