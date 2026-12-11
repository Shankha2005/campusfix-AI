import { createContext, useCallback, useEffect, useMemo, useState } from "react";
import { authApi } from "../api/authApi.js";

export const AuthContext = createContext(null);

const ACCESS_TOKEN_KEY = "campusfix_access_token";
const REFRESH_TOKEN_KEY = "campusfix_refresh_token";
const USER_KEY = "campusfix_user";

function getStoredUser() {
  try {
    const rawUser = localStorage.getItem(USER_KEY);
    return rawUser ? JSON.parse(rawUser) : null;
  } catch {
    return null;
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(getStoredUser);
  const [loading, setLoading] = useState(false);

  const accessToken = localStorage.getItem(ACCESS_TOKEN_KEY);

  const isAuthenticated = Boolean(accessToken && user);

  const storeSession = useCallback((sessionData) => {
    const { access_token, refresh_token, user: sessionUser } = sessionData;

    if (access_token) {
      localStorage.setItem(ACCESS_TOKEN_KEY, access_token);
    }

    if (refresh_token) {
      localStorage.setItem(REFRESH_TOKEN_KEY, refresh_token);
    }

    if (sessionUser) {
      localStorage.setItem(USER_KEY, JSON.stringify(sessionUser));
      setUser(sessionUser);
    }
  }, []);

  const login = useCallback(
    async (payload) => {
      setLoading(true);

      try {
        const response = await authApi.login(payload);
        storeSession(response.data.data);
        return response.data.data;
      } finally {
        setLoading(false);
      }
    },
    [storeSession]
  );

  const signup = useCallback(
    async (payload) => {
      setLoading(true);

      try {
        const response = await authApi.signup(payload);
        storeSession(response.data.data);
        return response.data.data;
      } finally {
        setLoading(false);
      }
    },
    [storeSession]
  );

  const logout = useCallback(() => {
    localStorage.removeItem(ACCESS_TOKEN_KEY);
    localStorage.removeItem(REFRESH_TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
    setUser(null);
  }, []);

  const fetchCurrentUser = useCallback(async () => {
    if (!localStorage.getItem(ACCESS_TOKEN_KEY)) {
      return null;
    }

    setLoading(true);

    try {
      const response = await authApi.me();
      const currentUser = response.data.data;
      localStorage.setItem(USER_KEY, JSON.stringify(currentUser));
      setUser(currentUser);
      return currentUser;
    } catch {
      logout();
      return null;
    } finally {
      setLoading(false);
    }
  }, [logout]);

  const updateProfile = useCallback(async (payload) => {
    const response = await authApi.updateProfile(payload);
    const updatedUser = response.data.data;
    localStorage.setItem(USER_KEY, JSON.stringify(updatedUser));
    setUser(updatedUser);
    return updatedUser;
  }, []);

  useEffect(() => {
    if (localStorage.getItem(ACCESS_TOKEN_KEY) && !user) {
      fetchCurrentUser();
    }
  }, [fetchCurrentUser, user]);

  const value = useMemo(
    () => ({
      user,
      loading,
      isAuthenticated,
      login,
      signup,
      logout,
      fetchCurrentUser,
      updateProfile
    }),
    [
      user,
      loading,
      isAuthenticated,
      login,
      signup,
      logout,
      fetchCurrentUser,
      updateProfile
    ]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}