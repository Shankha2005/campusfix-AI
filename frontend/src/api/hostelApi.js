import axiosClient from "./axiosClient.js";

export const hostelApi = {
  getHostels() {
    return axiosClient.get("/hostels");
  },

  getHostel(id) {
    return axiosClient.get(`/hostels/${id}`);
  },

  createHostel(payload) {
    return axiosClient.post("/hostels", payload);
  },

  updateHostel(id, payload) {
    return axiosClient.put(`/hostels/${id}`, payload);
  },

  deleteHostel(id) {
    return axiosClient.delete(`/hostels/${id}`);
  },

  getBlocks(hostelId) {
    return axiosClient.get(`/hostels/${hostelId}/blocks`);
  },

  createBlock(hostelId, payload) {
    return axiosClient.post(`/hostels/${hostelId}/blocks`, payload);
  }
};