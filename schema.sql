-- MCMC Compliance Case Automation System - SQLite Schema

-- Cases table: Central record for a compliance matter
CREATE TABLE cases (
    id TEXT PRIMARY KEY, -- Using UUID strings
    case_number TEXT UNIQUE,
    case_type TEXT NOT NULL, -- e.g., 'WBAS Audit', 'NC' (Non-Compliance), 'CD' (Compound)
    status TEXT NOT NULL DEFAULT 'new', -- 'new', 'in-progress', 'resolved', 'closed'
    priority TEXT DEFAULT 'medium', -- 'low', 'medium', 'high', 'critical'
    subject TEXT,
    description TEXT,
    received_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    deadline_at DATETIME,
    resolved_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_cases_status ON cases(status);
CREATE INDEX idx_cases_type ON cases(case_type);
CREATE INDEX idx_cases_deadline ON cases(deadline_at);

-- Emails table: Tracks all communications related to cases
CREATE TABLE emails (
    id TEXT PRIMARY KEY,
    case_id TEXT,
    message_id TEXT UNIQUE,
    thread_id TEXT,
    sender TEXT NOT NULL,
    recipients TEXT, -- comma separated
    subject TEXT,
    body_text TEXT,
    body_html TEXT,
    received_at DATETIME,
    raw_content_path TEXT, -- pointer to raw eml or blob storage
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (case_id) REFERENCES cases(id)
);

CREATE INDEX idx_emails_case_id ON emails(case_id);
CREATE INDEX idx_emails_sender ON emails(sender);

-- Attachments table: Files extracted from emails
CREATE TABLE attachments (
    id TEXT PRIMARY KEY,
    email_id TEXT,
    case_id TEXT,
    filename TEXT NOT NULL,
    content_type TEXT,
    file_size INTEGER,
    storage_path TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (email_id) REFERENCES emails(id),
    FOREIGN KEY (case_id) REFERENCES cases(id)
);

CREATE INDEX idx_attachments_case_id ON attachments(case_id);

-- Case metadata extracted via AI: Structured data from LLM analysis
CREATE TABLE case_metadata (
    id TEXT PRIMARY KEY,
    case_id TEXT UNIQUE,
    extracted_data TEXT, -- JSON string for key dates, parties, compliance items
    confidence_score REAL,
    ai_model_version TEXT,
    processed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (case_id) REFERENCES cases(id)
);

-- Notifications: Tracking alerts sent to stakeholders
CREATE TABLE notifications (
    id TEXT PRIMARY KEY,
    case_id TEXT,
    recipient TEXT NOT NULL,
    channel TEXT NOT NULL, -- 'email', 'slack', 'system'
    status TEXT DEFAULT 'pending', -- 'pending', 'sent', 'failed'
    sent_at DATETIME,
    error_message TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (case_id) REFERENCES cases(id)
);

CREATE INDEX idx_notifications_case_id ON notifications(case_id);
CREATE INDEX idx_notifications_status ON notifications(status);

-- Audit Logs: Tracking all manual and automated changes
CREATE TABLE audit_logs (
    id TEXT PRIMARY KEY,
    entity_type TEXT, -- 'case', 'email', 'metadata'
    entity_id TEXT,
    action TEXT, -- 'create', 'update', 'status_change', 'ai_analysis'
    old_values TEXT, -- JSON string
    new_values TEXT, -- JSON string
    changed_by TEXT, -- user id or 'system:ai'
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_logs_entity ON audit_logs(entity_type, entity_id);
