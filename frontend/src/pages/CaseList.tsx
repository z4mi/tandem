import { useState, useEffect, useMemo } from 'react';
import toast from 'react-hot-toast';
import CaseFilters from '../components/CaseFilters';
import CaseTable from '../components/CaseTable';
import DashboardStats from '../components/DashboardStats';
import { getCases } from '../api/cases';
import { getStats, Stats } from '../api/stats';
import { Case, CaseStatus, CaseType, CasePriority } from '../types';

const CaseList = () => {
  const [cases, setCases] = useState<Case[]>([]);
  const [stats, setStats] = useState<Stats | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [statusFilter, setStatusFilter] = useState<CaseStatus | 'all'>('all');
  const [typeFilter, setTypeFilter] = useState<CaseType | 'all'>('all');
  const [priorityFilter, setPriorityFilter] = useState<CasePriority | 'all'>('all');

  useEffect(() => {
    const fetchData = async () => {
      setIsLoading(true);
      const filters: any = {};
      if (statusFilter !== 'all') filters.status = statusFilter;
      if (typeFilter !== 'all') filters.case_type = typeFilter;
      if (priorityFilter !== 'all') filters.priority = priorityFilter;
      
      try {
        const [casesData, statsData] = await Promise.all([
          getCases(filters),
          getStats()
        ]);
        
        setCases(casesData);
        setStats(statsData);
      } catch (error) {
        toast.error('Failed to load dashboard data. Showing local fallback.');
      } finally {
        setIsLoading(false);
      }
    };
    fetchData();
  }, [statusFilter, typeFilter, priorityFilter]);

  const filteredCases = useMemo(() => {
    return cases.filter((c) => {
      const searchStr = searchTerm.toLowerCase();
      const matchesSearch =
        (c.case_number?.toLowerCase().includes(searchStr)) ||
        (c.subject?.toLowerCase().includes(searchStr));
      
      return matchesSearch;
    });
  }, [cases, searchTerm]);

  if (isLoading && cases.length === 0) {
    return (
      <div className="flex justify-center items-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-gray-900">Compliance Dashboard</h1>
      
      {stats && <DashboardStats stats={stats} />}

      <CaseFilters
        searchTerm={searchTerm}
        onSearchChange={setSearchTerm}
        statusFilter={statusFilter}
        onStatusChange={setStatusFilter}
        typeFilter={typeFilter}
        onTypeChange={setTypeFilter}
        priorityFilter={priorityFilter}
        onPriorityChange={setPriorityFilter}
      />

      <div className="relative">
        {isLoading && (
          <div className="absolute inset-0 bg-white bg-opacity-50 flex justify-center items-center z-10">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
          </div>
        )}
        <CaseTable cases={filteredCases} />
      </div>
    </div>
  );
};

export default CaseList;
