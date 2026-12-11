import axiosClient from "./axiosClient.js";

export const authApi = {
  signup(payload) {
    return axiosClient.post("/auth/signup", payload);
  },

  login(payload) {
    return axiosClient.post("/auth/login", payload);
  },

  me() {
    return axiosClient.get("/auth/me");
  },

  updateProfile(payload) {
    return axiosClient.put("/auth/profile", payload);
  },

  refresh(refreshToken) {
    return axiosClient.post(
      "/auth/refresh",
      {},
      {
        headers: {
          Authorization: `Bearer ${refreshToken}`
        }
      }
    );
  },

  logout() {
    return axiosClient.post("/auth/logout");
  }
};