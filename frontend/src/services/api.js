import axios from 'axios';

const api = axios.create({ baseURL: '/api' });

export const sendChatMessage = (message, currentFormData, sessionId = 'default') =>
  api.post('/chat/', { message, current_form_data: currentFormData, session_id: sessionId });

export const saveInteraction = (formData) =>
  api.post('/interactions/', formData);

export const updateInteraction = (id, formData) =>
  api.put(`/interactions/${id}`, formData);

export const fetchInteractions = () =>
  api.get('/interactions/');

export default api;
