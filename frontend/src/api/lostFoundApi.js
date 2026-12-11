import axiosClient from "./axiosClient.js";

export const lostFoundApi = {
  submitLost(payload) {
    return axiosClient.post("/lost-found/lost", payload);
  },

  submitFound(payload) {
    return axiosClient.post("/lost-found/found", payload);
  },

  submitLostWithImage(formData) {
    return axiosClient.post("/lost-found/lost", formData, {
      headers: {
        "Content-Type": "multipart/form-data"
      }
    });
  },

  submitFoundWithImage(formData) {
    return axiosClient.post("/lost-found/found", formData, {
      headers: {
        "Content-Type": "multipart/form-data"
      }
    });
  },

  getItems() {
    return axiosClient.get("/lost-found");
  },

  getItem(id) {
    return axiosClient.get(`/lost-found/${id}`);
  },

  claimItem(id, payload) {
    return axiosClient.post(`/lost-found/${id}/claim`, payload);
  },

  getMatches() {
    return axiosClient.get("/lost-found/matches");
  }
};