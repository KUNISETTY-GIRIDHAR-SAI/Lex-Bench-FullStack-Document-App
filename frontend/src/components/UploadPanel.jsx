import React, { useState } from 'react';

export default function UploadPanel({ onUpload }) {
  const [title, setTitle] = useState('');
  const [rawContent, setRawContent] = useState('');
  const [file, setFile] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      const formData = new FormData();
      if (title) formData.append('title', title);
      if (file) {
        formData.append('file', file);
      } else {
        formData.append('raw_content', rawContent);
      }
      await onUpload(formData);
      setTitle('');
      setRawContent('');
      setFile(null);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form className="panel upload-panel" onSubmit={handleSubmit}>
      <h3>Upload or Paste Document</h3>
      <input
        type="text"
        placeholder="Document Title (e.g. Cloud MSA 2026)"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        required={!file}
      />
      <input
        type="file"
        accept=".txt,.md"
        onChange={(e) => setFile(e.target.files[0] || null)}
      />
      {!file && (
        <textarea
          rows="7"
          placeholder="Paste contract or legal text for real-time analysis..."
          value={rawContent}
          onChange={(e) => setRawContent(e.target.value)}
          required
        />
      )}
      <button type="submit" className="btn-primary" disabled={submitting}>
        {submitting ? 'Processing...' : 'Analyze & Save Document'}
      </button>
    </form>
  );
}
