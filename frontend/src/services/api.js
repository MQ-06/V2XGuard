import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

export const simulationAPI = {
  getVehicles: () => api.get('/vehicles'),
  getMessages: () => api.get('/messages'),
  getAlerts: () => api.get('/alerts'),
  startAttack: (attackType) => api.post('/attacks/start', { attack_type: attackType }),
  stopAttack: (attackType) => api.post('/attacks/stop', { attack_type: attackType }),
  getStatistics: () => api.get('/statistics'),
  getInfrastructure: () => api.get('/infrastructure')
};

export default api;

