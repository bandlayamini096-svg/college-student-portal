import apiClient from './apiClient';

export const getAdminDashboard = () => apiClient.get('/admin/dashboard');
export const getAllStudents = (params) => apiClient.get('/admin/students', { params });
export const getAllFaculty = (params) => apiClient.get('/admin/faculty', { params });
export const deactivateUser = (userId) => apiClient.put(`/admin/users/${userId}/deactivate`);
export const getAllSubjects = () => apiClient.get('/admin/subjects');
export const createSubject = (data) => apiClient.post('/admin/subjects/create', data);
export const updateSubject = (subjectId, data) => apiClient.put(`/admin/subjects/${subjectId}`, data);
export const deleteSubject = (subjectId) => apiClient.delete(`/admin/subjects/${subjectId}`);
export const getAllCourses = () => apiClient.get('/admin/courses');
export const createCourse = (data) => apiClient.post('/admin/courses/create', data);
export const getAnnouncements = () => apiClient.get('/admin/announcements');
export const createAnnouncement = (data) => apiClient.post('/admin/announcements/create', data);
export const updateAnnouncement = (announcementId, data) => apiClient.put(`/admin/announcements/${announcementId}`, data);
export const deleteAnnouncement = (announcementId) => apiClient.delete(`/admin/announcements/${announcementId}`);
export const getFeeStructures = () => apiClient.get('/admin/fees');
export const createFeeStructure = (data) => apiClient.post('/admin/fees/create', data);