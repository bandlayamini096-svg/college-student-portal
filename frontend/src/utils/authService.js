import apiClient from '../utils/apiClient';
import API_ENDPOINTS from '../config/api';

// Student Auth
export const studentRegister = (userData) => {
  return apiClient.post(API_ENDPOINTS.AUTH.STUDENT_REGISTER, userData);
};

export const studentLogin = (email, password) => {
  return apiClient.post(API_ENDPOINTS.AUTH.STUDENT_LOGIN, { email, password });
};

// Faculty Auth
export const facultyRegister = (userData) => {
  return apiClient.post(API_ENDPOINTS.AUTH.FACULTY_REGISTER, userData);
};

export const facultyLogin = (email, password) => {
  return apiClient.post(API_ENDPOINTS.AUTH.FACULTY_LOGIN, { email, password });
};

// Admin Auth
export const adminRegister = (userData) => {
  return apiClient.post(API_ENDPOINTS.AUTH.ADMIN_REGISTER, userData);
};

export const adminLogin = (email, password) => {
  return apiClient.post(API_ENDPOINTS.AUTH.ADMIN_LOGIN, { email, password });
};

// Password Management
export const forgotPassword = (email) => {
  return apiClient.post(API_ENDPOINTS.AUTH.FORGOT_PASSWORD, { email });
};

export const resetPassword = (token, newPassword) => {
  return apiClient.post(API_ENDPOINTS.AUTH.RESET_PASSWORD, {
    token,
    new_password: newPassword,
    new_password_confirm: newPassword,
  });
};

export const changePassword = (oldPassword, newPassword) => {
  return apiClient.post(API_ENDPOINTS.AUTH.CHANGE_PASSWORD, {
    old_password: oldPassword,
    new_password: newPassword,
    new_password_confirm: newPassword,
  });
};
