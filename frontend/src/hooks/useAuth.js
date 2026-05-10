import { useState } from 'react';
import useAuthStore from '../store/authStore';

const useAuth = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  
  const { user, token, setUser, setToken, clearAuth } = useAuthStore();

  const login = (response) => {
    setToken(response.data.token);
    setUser({
      id: response.data.userId,
      name: response.data.name,
      email: response.data.email,
      role: response.data.role,
    });
  };

  const logout = () => {
    clearAuth();
  };

  return {
    user,
    token,
    loading,
    error,
    setLoading,
    setError,
    login,
    logout,
  };
};

export default useAuth;
