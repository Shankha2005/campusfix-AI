import axiosClient from "./axiosClient.js";

export const userApi = {
  getUsers() {
    return axiosClient.get("/users");
  },

  getUser(id) {
    return axiosClient.get(`/users/${id}`);
  },

  updateUser(id, payload) {
    return axiosClient.put(`/users/${id}`, payload);
  },

  deleteUser(id) {
    return axiosClient.delete(`/users/${id}`);
  },

  getWorkers() {
    return axiosClient.get("/users/workers");
  },

  getWardens() {
    return axiosClient.get("/users/wardens");
  },

  getSecretaries() {
    return axiosClient.get("/users/secretaries");
  }
};