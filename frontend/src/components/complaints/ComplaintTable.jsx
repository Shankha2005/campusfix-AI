import { Link } from "react-router-dom";

import PriorityBadge from "../common/PriorityBadge.jsx";
import StatusBadge from "../common/StatusBadge.jsx";

function ComplaintTable({ complaints = [] }) {
  return (
    <div className="table-card">
      <table>
        <thead>
          <tr>
            <th>Title</th>
            <th>Issue Type</th>
            <th>Category</th>
            <th>Status</th>
            <th>Priority</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          {complaints.map((complaint) => (
            <tr key={complaint.id}>
              <td>{complaint.title}</td>
              <td>{complaint.issue_type}</td>
              <td>{complaint.category?.name || complaint.predicted_category || "-"}</td>
              <td><StatusBadge status={complaint.status} /></td>
              <td><PriorityBadge priority={complaint.priority} /></td>
              <td>
                <Link to={`/complaints/${complaint.id}`} className="btn btn-outline">
                  View
                </Link>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default ComplaintTable;