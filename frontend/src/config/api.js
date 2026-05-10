// API Configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const API_ENDPOINTS = {
  // Auth endpoints
  AUTH: {
    STUDENT_REGISTER: `${API_BASE_URL}/auth/student/register`,
    STUDENT_LOGIN: `${API_BASE_URL}/auth/student/login`,
    FACULTY_REGISTER: `${API_BASE_URL}/auth/faculty/register`,
    FACULTY_LOGIN: `${API_BASE_URL}/auth/faculty/login`,
    ADMIN_REGISTER: `${API_BASE_URL}/auth/admin/register`,
    ADMIN_LOGIN: `${API_BASE_URL}/auth/admin/login`,
    FORGOT_PASSWORD: `${API_BASE_URL}/auth/forgot-password`,
    RESET_PASSWORD: `${API_BASE_URL}/auth/reset-password`,
    CHANGE_PASSWORD: `${API_BASE_URL}/auth/change-password`,
  },
  // Student endpoints
  STUDENT: {
    PROFILE: `${API_BASE_URL}/student/profile`,
    ENROLLMENTS: `${API_BASE_URL}/student/enrollments`,
    ATTENDANCE: `${API_BASE_URL}/student/attendance`,
    MARKS: `${API_BASE_URL}/student/marks`,
    FEES: `${API_BASE_URL}/student/fees`,
  },
  // Faculty endpoints
  FACULTY: {
    PROFILE: `${API_BASE_URL}/faculty/profile`,
    COURSES: `${API_BASE_URL}/faculty/courses`,
    ATTENDANCE: `${API_BASE_URL}/faculty/attendance`,
  },
  // Admin endpoints
  ADMIN: {
    USERS: `${API_BASE_URL}/admin/users`,
    ANNOUNCEMENTS: `${API_BASE_URL}/admin/announcements`,
    REPORTS: `${API_BASE_URL}/admin/reports`,
  },
};

export default API_ENDPOINTS;
