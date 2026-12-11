import { useEffect, useState } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import StatusBadge from "../../components/common/StatusBadge.jsx";
import SelectInput from "../../components/forms/SelectInput.jsx";
import TextAreaInput from "../../components/forms/TextAreaInput.jsx";
import { assignmentApi } from "../../api/assignmentApi.js";
import { useAuth } from "../../hooks/useAuth.js";

function AssignedTasks() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedStatus, setSelectedStatus] = useState({});
  const [notes, setNotes] = useState({});
  const { user } = useAuth();

  const loadTasks = async () => {
    const response = await assignmentApi.getMyTasks();
    // Backend already filters by worker, but double-check on frontend
    const allTasks = response.data.data || [];
    const myTasks = user
      ? allTasks.filter((task) => task.assigned_to === user.id)
      : allTasks;
    setTasks(myTasks);
  };

  useEffect(() => {
    async function load() {
      try {
        await loadTasks();
      } finally {
        setLoading(false);
      }
    }

    load();
  }, [user]);

  const handleStatusUpdate = async (taskId) => {
    await assignmentApi.updateTaskStatus(taskId, {
      status: selectedStatus[taskId] || "In Progress",
      note: notes[taskId] || ""
    });

    await loadTasks();
  };

  const handleResolve = async (taskId) => {
    await assignmentApi.resolveTask(taskId, {
      note: notes[taskId] || "Task resolved"
    });

    await loadTasks();
  };

  if (loading) {
    return <LoadingSpinner text="Loading assigned tasks..." />;
  }

  const activeTasks = tasks.filter((task) => task.status !== "Resolved");

  return (
    <>
      <PageHeader
        title="Assigned Tasks"
        description="Update task status and mark completed work as resolved."
      />

      {activeTasks.length ? (
        <div className="item-list">
          {activeTasks.map((task) => (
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
                <span>Gender Zone: {task.complaint?.gender_zone || "-"}</span>
              </div>

              <div className="form-grid">
                <SelectInput
                  label="New Status"
                  name={`status-${task.id}`}
                  value={selectedStatus[task.id] || "In Progress"}
                  onChange={(event) =>
                    setSelectedStatus((prev) => ({
                      ...prev,
                      [task.id]: event.target.value
                    }))
                  }
                  options={[
                    { value: "In Progress", label: "In Progress" },
                    { value: "Waiting for Material", label: "Waiting for Material" },
                    { value: "Waiting for Approval", label: "Waiting for Approval" },
                    { value: "Resolved", label: "Resolved" }
                  ]}
                />

                <TextAreaInput
                  label="Note"
                  name={`note-${task.id}`}
                  value={notes[task.id] || ""}
                  onChange={(event) =>
                    setNotes((prev) => ({
                      ...prev,
                      [task.id]: event.target.value
                    }))
                  }
                />
              </div>

              <div className="button-row">
                <button className="btn btn-outline" onClick={() => handleStatusUpdate(task.id)}>
                  Update Status
                </button>

                <button className="btn btn-primary" onClick={() => handleResolve(task.id)}>
                  Mark Resolved
                </button>
              </div>
            </article>
          ))}
        </div>
      ) : (
        <EmptyState title="No active tasks" message="You have no pending assigned tasks." />
      )}
    </>
  );
}

export default AssignedTasks;