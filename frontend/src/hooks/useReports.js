import { useState } from "react";
import { reportApi } from "../api/reportApi.js";

function downloadBlob(blob, filename) {
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement("a");

  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();

  link.remove();
  window.URL.revokeObjectURL(url);
}

export function useReports() {
  const [loading, setLoading] = useState(false);

  const downloadReport = async (reportName) => {
    setLoading(true);

    try {
      const apiMap = {
        complaints: {
          call: reportApi.complaintsCsv,
          filename: "complaints.csv"
        },
        hostelSummary: {
          call: reportApi.hostelSummaryCsv,
          filename: "hostel-summary.csv"
        },
        workerPerformance: {
          call: reportApi.workerPerformanceCsv,
          filename: "worker-performance.csv"
        },
        departmentSummary: {
          call: reportApi.departmentSummaryCsv,
          filename: "department-summary.csv"
        }
      };

      const report = apiMap[reportName];

      if (!report) {
        throw new Error("Invalid report name");
      }

      const response = await report.call();
      downloadBlob(response.data, report.filename);
    } finally {
      setLoading(false);
    }
  };

  return {
    loading,
    downloadReport
  };
}