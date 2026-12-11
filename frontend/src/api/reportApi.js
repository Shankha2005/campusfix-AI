import axiosClient from "./axiosClient.js";

export const reportApi = {
  complaintsCsv() {
    return axiosClient.get("/reports/complaints.csv", {
      responseType: "blob"
    });
  },

  hostelSummaryCsv() {
    return axiosClient.get("/reports/hostel-summary.csv", {
      responseType: "blob"
    });
  },

  workerPerformanceCsv() {
    return axiosClient.get("/reports/worker-performance.csv", {
      responseType: "blob"
    });
  },

  departmentSummaryCsv() {
    return axiosClient.get("/reports/department-summary.csv", {
      responseType: "blob"
    });
  }
};