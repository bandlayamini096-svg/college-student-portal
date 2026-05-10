import apiClient from './apiClient';

export const getFacultyProfile = () => apiClient.get('/faculty/profile');
export const updateFacultyProfile = (data) => apiClient.put('/faculty/profile/update', data);
export const getFacultyCourses = () => apiClient.get('/faculty/courses');
export const markAttendance = (data) => apiClient.post('/faculty/attendance/mark', data);
export const getCourseAttendance = (courseId, params) => apiClient.get(`/faculty/attendance/course/${courseId}`, { params });
export const getStudentCourseAttendance = (studentId, courseId) => apiClient.get(`/faculty/attendance/student/${studentId}/course/${courseId}`);