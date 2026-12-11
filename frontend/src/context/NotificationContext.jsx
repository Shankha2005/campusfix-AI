import { createContext, useCallback, useMemo, useState } from "react";
import { notificationApi } from "../api/notificationApi.js";

export const NotificationContext = createContext(null);

export function NotificationProvider({ children }) {
  const [notifications, setNotifications] = useState([]);
  const [loading, setLoading] = useState(false);

  const unreadCount = notifications.filter((notification) => !notification.is_read).length;

  const fetchNotifications = useCallback(async () => {
    setLoading(true);

    try {
      const response = await notificationApi.getNotifications();
      setNotifications(response.data.data || []);
      return response.data.data || [];
    } finally {
      setLoading(false);
    }
  }, []);

  const markRead = useCallback(async (id) => {
    const response = await notificationApi.markRead(id);
    const updatedNotification = response.data.data;

    setNotifications((prev) =>
      prev.map((notification) =>
        notification.id === id ? updatedNotification : notification
      )
    );

    return updatedNotification;
  }, []);

  const markAllRead = useCallback(async () => {
    const response = await notificationApi.markAllRead();
    setNotifications(response.data.data || []);
    return response.data.data || [];
  }, []);

  const value = useMemo(
    () => ({
      notifications,
      unreadCount,
      loading,
      fetchNotifications,
      markRead,
      markAllRead
    }),
    [notifications, unreadCount, loading, fetchNotifications, markRead, markAllRead]
  );

  return (
    <NotificationContext.Provider value={value}>
      {children}
    </NotificationContext.Provider>
  );
}