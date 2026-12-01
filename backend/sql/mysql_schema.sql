-- =====================================================================
-- Project: Lex Bench – Full-Stack Document Intelligence & Management Web App
-- Relational MySQL Schema for File Metadata, Users & Analysis Logs
-- =====================================================================

CREATE DATABASE IF NOT EXISTS lexbench_fullstack_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE lexbench_fullstack_db;

CREATE TABLE IF NOT EXISTS documents_documentrecord (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    owner_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    file_name VARCHAR(255) NOT NULL DEFAULT '',
    file_size_bytes INT UNSIGNED NOT NULL DEFAULT 0,
    raw_content LONGTEXT NOT NULL,
    document_type VARCHAR(100) NOT NULL DEFAULT 'General Agreement',
    risk_tier VARCHAR(20) NOT NULL DEFAULT 'LOW',
    status VARCHAR(20) NOT NULL DEFAULT 'QUEUED',
    summary_text LONGTEXT NOT NULL,
    key_clauses JSON NOT NULL,
    created_at DATETIME(6) NOT NULL,
    updated_at DATETIME(6) NOT NULL,
    CONSTRAINT fk_doc_owner FOREIGN KEY (owner_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    INDEX idx_doc_owner_status (owner_id, status),
    INDEX idx_doc_title (title),
    INDEX idx_doc_type (document_type)
);

CREATE TABLE IF NOT EXISTS documents_analysislog (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    document_id BIGINT NOT NULL,
    action VARCHAR(100) NOT NULL,
    processing_ms INT UNSIGNED NOT NULL DEFAULT 0,
    details TEXT NOT NULL,
    logged_at DATETIME(6) NOT NULL,
    CONSTRAINT fk_log_document FOREIGN KEY (document_id) REFERENCES documents_documentrecord(id) ON DELETE CASCADE,
    INDEX idx_log_doc (document_id)
);
