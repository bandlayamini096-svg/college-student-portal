import apiClient from './apiClient';

export const getStudentProfile = () => apiClient.get('/student/profile');
export const updateStudentProfile = (data) => apiClient.put('/student/profile/update', data);
export const getStudentEnrollments = (params) => apiClient.get('/student/enrollments', { params });
export const enrollInCourse = (data) => apiClient.post('/student/enroll', data);
export const getStudentAttendance = () => apiClient.get('/student/attendance');
export const getStudentMarks = (params) => apiClient.get('/student/marks', { params });
export const getStudentFees = () => apiClient.get('/student/fees');
export const makeFeePayment = (data) => apiClient.post('/student/fees/pay', data);