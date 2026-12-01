import React, { useState, useEffect } from 'react';
import { lexApi } from './services/api';
import UploadPanel from './components/UploadPanel';
import DocumentList from './components/DocumentList';
import AnalysisSummaryView from './components/AnalysisSummaryView';

export default function App() {
  const [user, setUser] = useState(localStorage.getItem('lex_user') || '');
  const [documents, setDocuments] = useState([]);
  const [selectedDoc, setSelectedDoc] = useState(null);
  const [search, setSearch] = useState('');
  const [auth, setAuth] = useState({ username: '', email: '', password: '' });
  const [isRegister, setIsRegister] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (user) {
      lexApi.listDocuments(search)
        .then((docs) => {
          setDocuments(docs);
          if (!selectedDoc && docs.length > 0) setSelectedDoc(docs[0]);
        })
        .catch((err) => setError(err.message));
    }
  }, [user, search]);

  const handleAuthSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      const data = isRegister
        ? await lexApi.register(auth)
        : await lexApi.login(auth.username, auth.password);
      localStorage.setItem('lex_token', data.token);
      localStorage.setItem('lex_user', data.username);
      setUser(data.username);
    } catch (err) {
      setError(err.message);
    }
  };

  const handleUpload = async (formData) => {
    setError('');
    try {
      const created = await lexApi.uploadDocument(formData);
      setDocuments((prev) => [created, ...prev]);
      setSelectedDoc(created);
    } catch (err) {
      setError(err.message);
    }
  };

  const handleDelete = async (id) => {
    await lexApi.deleteDocument(id);
    setDocuments((prev) => prev.filter((d) => d.id !== id));
    if (selectedDoc?.id === id) setSelectedDoc(null);
  };

  const logout = () => {
    localStorage.removeItem('lex_token');
    localStorage.removeItem('lex_user');
    setUser('');
    setDocuments([]);
    setSelectedDoc(null);
  };

  return (
    <div className="app">
      <header className="header">
        <div className="brand">⚖️ Lex Bench <small>Full-Stack Document Management</small></div>
        {user && (
          <div className="user-bar">
            <span>Signed in: <strong>{user}</strong></span>
            <button className="btn-outline" onClick={logout}>Sign Out</button>
          </div>
        )}
      </header>

      {error && <div className="error-banner">{error}</div>}

      {!user ? (
        <div className="auth-panel">
          <h2>{isRegister ? 'Create Workspace Account' : 'Sign In to Lex Bench'}</h2>
          <form onSubmit={handleAuthSubmit}>
            <input type="text" placeholder="Username" required value={auth.username} onChange={(e) => setAuth({ ...auth, username: e.target.value })} />
            {isRegister && (
              <input type="email" placeholder="Email" value={auth.email} onChange={(e) => setAuth({ ...auth, email: e.target.value })} />
            )}
            <input type="password" placeholder="Password" required value={auth.password} onChange={(e) => setAuth({ ...auth, password: e.target.value })} />
            <button type="submit" className="btn-primary">{isRegister ? 'Register' : 'Sign In'}</button>
          </form>
          <p className="switch-link" onClick={() => setIsRegister(!isRegister)}>
            {isRegister ? 'Already registered? Sign In' : 'Need an account? Register'}
          </p>
        </div>
      ) : (
        <main className="workspace-grid">
          <div className="left-col">
            <UploadPanel onUpload={handleUpload} />
            <DocumentList
              documents={documents}
              selectedId={selectedDoc?.id}
              onSelect={setSelectedDoc}
              onDelete={handleDelete}
              search={search}
              onSearchChange={setSearch}
            />
          </div>
          <div className="right-col">
            <AnalysisSummaryView document={selectedDoc} />
          </div>
        </main>
      )}
    </div>
  );
}
