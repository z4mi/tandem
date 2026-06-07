import client from './client';
import { mockCases, mockEmails, mockAttachments, mockMetadata } from './mock';
import { Case, Email, Attachment, CaseMetadata } from '../types';

export const getCases = async (filters?: {
  case_type?: string;
  status?: string;
  priority?: string;
}): Promise<Case[]> => {
  try {
    const response = await client.get<Case[]>('/cases', { params: filters });
    return response.data;
  } catch (error) {
    console.error('API Error fetching cases, falling back to mock data:', error);
    return mockCases;
  }
};

export const getCaseById = async (id: string): Promise<Case | undefined> => {
  try {
    const response = await client.get<Case>(`/cases/${id}`);
    return response.data;
  } catch (error) {
    console.error(`API Error fetching case ${id}, falling back to mock data:`, error);
    return mockCases.find((c) => c.id === id);
  }
};

export const getEmailsForCase = async (caseId: string): Promise<Email[]> => {
  try {
    const response = await client.get<Email[]>(`/cases/${caseId}/emails`);
    return response.data;
  } catch (error) {
    console.error(`API Error fetching emails for case ${caseId}, falling back to mock data:`, error);
    return mockEmails[caseId] || [];
  }
};

export const getAttachmentsForCase = async (caseId: string): Promise<Attachment[]> => {
  try {
    const response = await client.get<Attachment[]>(`/cases/${caseId}/attachments`);
    return response.data;
  } catch (error) {
    console.error(`API Error fetching attachments for case ${caseId}, falling back to mock data:`, error);
    return mockAttachments[caseId] || [];
  }
};

export const updateCase = async (id: string, data: Partial<Case>): Promise<Case | undefined> => {
  try {
    const response = await client.patch<Case>(`/cases/${id}`, data);
    return response.data;
  } catch (error) {
    console.error(`API Error updating case ${id}:`, error);
    throw error;
  }
};
