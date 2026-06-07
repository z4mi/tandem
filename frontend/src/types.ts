export type CaseType = 'WBAS Audit' | 'NC' | 'CD';
export type CaseStatus = 'new' | 'in-progress' | 'resolved' | 'closed';
export type CasePriority = 'low' | 'medium' | 'high' | 'critical';

export interface Attachment {
  id: string;
  email_id?: string;
  case_id: string;
  filename: string;
  content_type?: string;
  file_size?: number;
  storage_path: string;
  created_at: string;
}

export interface Email {
  id: string;
  case_id?: string;
  message_id: string;
  thread_id?: string;
  sender: string;
  recipients?: string;
  subject?: string;
  body_text?: string;
  body_html?: string;
  received_at?: string;
  created_at: string;
}

export interface CaseMetadata {
  id: string;
  case_id: string;
  extracted_data?: string; // JSON string
  confidence_score?: number;
  ai_model_version?: string;
  processed_at: string;
}

export interface Case {
  id: string;
  case_number?: string;
  case_type: CaseType;
  status: CaseStatus;
  priority: CasePriority;
  subject?: string;
  description?: string;
  deadline_at?: string;
  received_at: string;
  resolved_at?: string;
  created_at: string;
  updated_at: string;
  emails: Email[];
  attachments: Attachment[];
  metadata_records?: CaseMetadata;
}
