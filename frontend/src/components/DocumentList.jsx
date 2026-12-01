import React from 'react';

export default function DocumentList({ documents, selectedId, onSelect, onDelete, search, onSearchChange }) {
  return (
    <div className="panel doc-list-panel">
      <div className="list-header">
        <h3>Documents ({documents.length})</h3>
        <input
          type="text"
          className="search-box"
          placeholder="Search title, type, summary..."
          value={search}
          onChange={(e) => onSearchChange(e.target.value)}
        />
      </div>
      <div className="doc-items">
        {documents.length === 0 ? (
          <p className="muted">No matching documents found.</p>
        ) : (
          documents.map((doc) => (
            <div
              key={doc.id}
              className={`doc-row ${selectedId === doc.id ? 'selected' : ''}`}
              onClick={() => onSelect(doc)}
            >
              <div className="doc-row-top">
                <strong>{doc.title}</strong>
                <span className={`badge status-${doc.status.toLowerCase()}`}>{doc.status}</span>
              </div>
              <div className="doc-row-meta">
                <span>{doc.document_type}</span>
                <span className={`badge risk-${doc.risk_tier.toLowerCase()}`}>{doc.risk_tier} RISK</span>
              </div>
              <button
                className="btn-link-danger"
                onClick={(e) => {
                  e.stopPropagation();
                  onDelete(doc.id);
                }}
              >
                Delete
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
