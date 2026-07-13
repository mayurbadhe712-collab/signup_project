import axios from 'axios';

const api = axios.create({
  // Use Render live URL in production, but since the frontend is static on GitHub pages, we just hardcode it
  // Alternatively we could use Vite env vars, but hardcoding for simplicity here as we only have one live backend
  baseURL: 'https://signup-project-owjs.onrender.com'
});

// Add a request interceptor to automatically attach the token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

export default api;
