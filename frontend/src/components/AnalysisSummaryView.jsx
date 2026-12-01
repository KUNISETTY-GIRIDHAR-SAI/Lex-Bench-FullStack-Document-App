import React from 'react';

export default function AnalysisSummaryView({ document }) {
  if (!document) {
    return (
      <div className="panel summary-panel empty">
        <p className="muted">Select a document to view extracted summary, clauses, and audit logs.</p>
      </div>
    );
  }

  return (
    <div className="panel summary-panel">
      <div className="summary-header">
        <div>
          <h2>{document.title}</h2>
          <small className="muted">{document.file_name} • {document.file_size_bytes} bytes</small>
        </div>
        <div className="badges">
          <span className={`badge status-${document.status.toLowerCase()}`}>{document.status}</span>
          <span className={`badge risk-${document.risk_tier.toLowerCase()}`}>{document.risk_tier} RISK</span>
        </div>
      </div>

      <div className="summary-block">
        <h4>Executive Analysis Summary</h4>
        <p>{document.summary_text}</p>
      </div>

      <div className="summary-block">
        <h4>Key Clauses Identified ({document.key_clauses?.length || 0})</h4>
        {document.key_clauses && document.key_clauses.length > 0 ? (
          document.key_clauses.map((c, idx) => (
            <div key={idx} className="clause-card">
              <div className="clause-title">
                <strong>{c.title}</strong>
                <span className="tag">{c.severity}</span>
              </div>
              <p>{c.excerpt}</p>
            </div>
          ))
        ) : (
          <p className="muted">No specialized clauses flagged.</p>
        )}
      </div>

      <div className="summary-block">
        <h4>Processing & Audit Logs</h4>
        {document.logs?.map((log) => (
          <div key={log.id} className="log-line">
            <span>{log.action} ({log.processing_ms}ms)</span>
            <small className="muted">{log.details}</small>
          </div>
        ))}
      </div>
    </div>
  );
}
