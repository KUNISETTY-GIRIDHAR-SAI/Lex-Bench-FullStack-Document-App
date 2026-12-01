const API_BASE = 'http://127.0.0.1:8000/api';

async function apiRequest(endpoint, options = {}) {
  const token = localStorage.getItem('lex_token');
  const isFormData = options.body instanceof FormData;
  const headers = {
    ...(!isFormData ? { 'Content-Type': 'application/json' } : {}),
    ...(token ? { Authorization: `Token ${token}` } : {}),
    ...(options.headers || {}),
  };

  const res = await fetch(`${API_BASE}${endpoint}`, { ...options, headers });
  if (res.status === 204) return null;
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || 'Request failed');
  return data;
}

export const lexApi = {
  register: (payload) => apiRequest('/auth/register/', { method: 'POST', body: JSON.stringify(payload) }),
  login: (username, password) => apiRequest('/auth/login/', { method: 'POST', body: JSON.stringify({ username, password }) }),
  listDocuments: (search = '') => {
    const qs = search ? `?search=${encodeURIComponent(search)}` : '';
    return apiRequest(`/documents/${qs}`);
  },
  uploadDocument: (formData) => apiRequest('/documents/', { method: 'POST', body: formData }),
  deleteDocument: (id) => apiRequest(`/documents/${id}/`, { method: 'DELETE' }),
};
