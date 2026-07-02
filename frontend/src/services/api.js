import axios from 'axios';

// Create configured Axios client
const client = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Invokes GET /api/cars/{id} endpoint.
 */
export const getCarDetails = async (id) => {
  try {
    const response = await client.get(`/api/cars/${id}`);
    return response.data;
  } catch (error) {
    const detail = error.response?.data?.detail || "Could not retrieve car specifications details.";
    throw new Error(detail);
  }
};

/**
 * Invokes POST /api/recommend endpoint.
 */
export const getRecommendations = async (payload) => {
  try {
    const response = await client.post('/api/recommend', payload);
    return response.data;
  } catch (error) {
    // If 404 is returned, treat it as a business-level empty search match state rather than a code exception crash.
    if (error.response?.status === 404) {
      return { recommendations: [] };
    }
    const detail = error.response?.data?.detail || "Failed to generate recommended shortlist.";
    throw new Error(detail);
  }
};

export default client;
