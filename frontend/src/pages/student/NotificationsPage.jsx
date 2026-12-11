import { useEffect } from "react";

import PageHeader from "../../components/common/PageHeader.jsx";
import LoadingSpinner from "../../components/common/LoadingSpinner.jsx";
import EmptyState from "../../components/common/EmptyState.jsx";
import { useNotifications } from "../../hooks/useNotifications.js";
import { formatDateTime } from "../../utils/dateUtils.js";

function NotificationsPage() {
  const {
    notifications,
    loading,
    fetchNotifications,
    markRead,
    markAllRead
  } = useNotifications();

  useEffect(() => {
    fetchNotifications();
  }, [fetchNotifications]);

  if (loading) {
    return <LoadingSpinner text="Loading notifications..." />;
  }

  return (
    <>
      <PageHeader
        title="Notifications"
        description="Track updates on complaints, assignments, and lost/found matches."
        actions={
          <button className="btn btn-outline" onClick={markAllRead}>
            Mark All Read
          </button>
        }
      />

      {notifications.length ? (
        <div className="item-list">
          {notifications.map((notification) => (
            <article
              className={`item-card ${notification.is_read ? "" : "unread-card"}`}
              key={notification.id}
            >
              <div className="item-card-header">
                <div>
                  <h3>{notification.title}</h3>
                  <p>{notification.message}</p>
                  <small>{formatDateTime(notification.created_at)}</small>
                </div>

                {!notification.is_read && (
                  <button
                    className="btn btn-outline"
                    onClick={() => markRead(notification.id)}
                  >
                    Mark Read
                  </button>
                )}
              </div>
            </article>
          ))}
        </div>
      ) : (
        <EmptyState title="No notifications" message="You are all caught up." />
      )}
    </>
  );
}

export default NotificationsPage;