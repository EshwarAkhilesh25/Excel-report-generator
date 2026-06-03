/**
 * API service for communicating with the backend.
 */
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Generate an Excel file based on a topic.
 * @param {string} topic - The topic to generate Excel for
 * @returns {Promise} Response with file_id and download_url
 */
export const generateExcel = async (topic) => {
  try {
    const response = await api.post('/api/v1/generate-excel', { topic });
    return response.data;
  } catch (error) {
    throw error.response?.data || { error: 'Failed to generate Excel file' };
  }
};

/**
 * Download an Excel file by file ID.
 * @param {string} fileId - The file ID to download
 * @returns {Promise} Blob response for file download
 */
export const downloadExcel = async (fileId) => {
  try {
    const response = await api.get(`/api/v1/download/${fileId}`, {
      responseType: 'blob',
    });
    return response;
  } catch (error) {
    throw error.response?.data || { error: 'Failed to download Excel file' };
  }
};

export default api;
