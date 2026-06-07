import { Case, Email, Attachment, CaseMetadata } from '../types';

export const mockCases: Case[] = [
  {
    id: '1',
    case_number: 'CASE-2026-001',
    case_type: 'WBAS Audit',
    status: 'new',
    priority: 'high',
    subject: 'WBAS Audit Notice - Licensee A',
    description: 'Annual WBAS audit for Licensee A. Please review attached documents.',
    received_at: '2026-06-01T10:00:00Z',
    deadline_at: '2026-06-15T17:00:00Z',
    resolved_at: null,
    created_at: '2026-06-01T10:05:00Z',
    updated_at: '2026-06-01T10:05:00Z',
  },
  {
    id: '2',
    case_number: 'CASE-2026-002',
    case_type: 'NC',
    status: 'in-progress',
    priority: 'critical',
    subject: 'Non-Compliance Notification - Licensee B',
    description: 'Urgent: Licensee B found in violation of regulation X.',
    received_at: '2026-06-02T14:30:00Z',
    deadline_at: '2026-06-05T17:00:00Z',
    resolved_at: null,
    created_at: '2026-06-02T14:40:00Z',
    updated_at: '2026-06-03T09:00:00Z',
  },
  {
    id: '3',
    case_number: 'CASE-2026-003',
    case_type: 'CD',
    status: 'resolved',
    priority: 'medium',
    subject: 'Compound Direction - Licensee C',
    description: 'Direction issued to Licensee C regarding compound payment.',
    received_at: '2026-05-25T11:00:00Z',
    deadline_at: '2026-06-10T17:00:00Z',
    resolved_at: '2026-06-04T16:00:00Z',
    created_at: '2026-05-25T11:15:00Z',
    updated_at: '2026-06-04T16:00:00Z',
  },
  {
    id: '4',
    case_number: 'CASE-2026-004',
    case_type: 'WBAS Audit',
    status: 'closed',
    priority: 'low',
    subject: 'WBAS Audit Completion - Licensee D',
    description: 'Audit completed successfully for Licensee D.',
    received_at: '2026-05-20T09:00:00Z',
    deadline_at: '2026-05-30T17:00:00Z',
    resolved_at: '2026-05-28T14:00:00Z',
    created_at: '2026-05-20T09:10:00Z',
    updated_at: '2026-05-28T14:00:00Z',
  },
];

export const mockEmails: Record<string, Email[]> = {
  '1': [
    {
      id: 'e1',
      sender: 'mcmc-portal@mcmc.gov.my',
      subject: 'WBAS Audit Notice - Licensee A',
      body: 'Dear Licensee A, This is an official notice for the annual WBAS audit...',
      received_at: '2026-06-01T10:00:00Z',
    },
  ],
  '2': [
    {
      id: 'e2',
      sender: 'compliance@mcmc.gov.my',
      subject: 'Non-Compliance Notification - Licensee B',
      body: 'URGENT: Violation of regulation X has been detected...',
      received_at: '2026-06-02T14:30:00Z',
    },
  ],
};

export const mockAttachments: Record<string, Attachment[]> = {
  '1': [
    { id: 'a1', filename: 'audit_instructions.pdf', size: '1.2 MB', type: 'application/pdf' },
    { id: 'a2', filename: 'licensee_form_v2.docx', size: '450 KB', type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' },
  ],
  '2': [
    { id: 'a3', filename: 'violation_report.pdf', size: '2.5 MB', type: 'application/pdf' },
  ],
};

export const mockMetadata: Record<string, CaseMetadata> = {
  '1': {
    extracted_dates: [
      { label: 'Audit Start', date: '2026-06-15' },
      { label: 'Submission Deadline', date: '2026-07-01' },
    ],
    parties: ['Licensee A', 'MCMC Enforcement Division'],
    compliance_items: ['Section 4.2: Infrastructure Log', 'Section 5.1: Billing Accuracy'],
    confidence: 0.95,
  },
  '2': {
    extracted_dates: [
      { label: 'Violation Date', date: '2026-05-28' },
      { label: 'Remediation Deadline', date: '2026-06-05' },
    ],
    parties: ['Licensee B'],
    compliance_items: ['Regulation X: Data Privacy'],
    confidence: 0.88,
  },
};
