import client from './client';

export interface Stats {
  cases_by_type: Record<string, number>;
  cases_by_status: Record<string, number>;
  overdue_count: number;
}

export const getStats = async (): Promise<Stats> => {
  try {
    const response = await client.get<Stats>('/stats');
    return response.data;
  } catch (error) {
    console.error('API Error fetching stats, falling back to mock data:', error);
    return {
      cases_by_type: { 'WBAS Audit': 10, 'NC': 5, 'CD': 2 },
      cases_by_status: { 'new': 4, 'in-progress': 8, 'resolved': 3, 'closed': 2 },
      overdue_count: 3,
    };
  }
};
