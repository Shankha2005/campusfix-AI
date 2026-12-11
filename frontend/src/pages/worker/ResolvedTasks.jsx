import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import StatusBadge from "../../components/common/StatusBadge.jsx";
import { assignmentApi } from "../../api/assignmentApi.js";

function ResolvedTasks() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadTasks() {
      try {
        const response = await assignmentApi.getMyTasks();
        setTasks(response.data.data || []);
      } finally {
        setLoading(false);
      }
    }

    loadTasks();
  }, []);

  if (loading) {
    return <LoadingSpinner text="Loading resolved tasks..." />;
  }

  const resolvedTasks = tasks.filter((task) => task.status === "Resolved");

  return (
    <>
      <PageHeader
        title="Resolved Tasks"
        description="Tasks you have already marked as resolved."
      />

      {resolvedTasks.length ? (
        <div className="item-list">
          {resolvedTasks.map((task) => (
            <article className="item-card" key={task.id}>
              <div className="item-card-header">
                <div>
                  <h3>{task.complaint?.title}</h3>
                  <p>{task.complaint?.description}</p>
                </div>

                <StatusBadge status={task.status} />
              </div>

              <div className="item-meta">
                <span>Complaint #{task.complaint_id}</span>
                <span>Location: {task.complaint?.location_text || "-"}</span>
              </div>
            </article>
          ))}
        </div>
      ) : (
        <EmptyState title="No resolved tasks" message="Resolved tasks will appear here." />
      )}
    </>
  );
}

export default ResolvedTasks;