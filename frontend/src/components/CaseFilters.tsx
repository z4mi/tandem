import { CaseType, CaseStatus, CasePriority } from '../types';

interface CaseFiltersProps {
  searchTerm: string;
  onSearchChange: (value: string) => void;
  statusFilter: CaseStatus | 'all';
  onStatusChange: (value: CaseStatus | 'all') => void;
  typeFilter: CaseType | 'all';
  onTypeChange: (value: CaseType | 'all') => void;
  priorityFilter: CasePriority | 'all';
  onPriorityChange: (value: CasePriority | 'all') => void;
}

const CaseFilters = ({
  searchTerm,
  onSearchChange,
  statusFilter,
  onStatusChange,
  typeFilter,
  onTypeChange,
  priorityFilter,
  onPriorityChange,
}: CaseFiltersProps) => {
  return (
    <div className="bg-white p-4 rounded-lg shadow-sm border border-gray-200 flex flex-wrap gap-4 items-center">
      <div className="relative flex-1 min-w-[200px]">
        <input
          type="text"
          className="block w-full pl-3 pr-3 py-2 border border-gray-300 rounded-md leading-5 bg-white placeholder-gray-500 focus:outline-none focus:ring-1 focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
          placeholder="Search case number or subject..."
          value={searchTerm}
          onChange={(e) => onSearchChange(e.target.value)}
        />
      </div>
      
      <select
        className="text-sm border-gray-300 rounded-md shadow-sm focus:border-blue-500 focus:ring-blue-500"
        value={statusFilter}
        onChange={(e) => onStatusChange(e.target.value as any)}
      >
        <option value="all">All Statuses</option>
        <option value="new">New</option>
        <option value="in-progress">In Progress</option>
        <option value="resolved">Resolved</option>
        <option value="closed">Closed</option>
      </select>

      <select
        className="text-sm border-gray-300 rounded-md shadow-sm focus:border-blue-500 focus:ring-blue-500"
        value={typeFilter}
        onChange={(e) => onTypeChange(e.target.value as any)}
      >
        <option value="all">All Types</option>
        <option value="WBAS Audit">WBAS Audit</option>
        <option value="NC">NC</option>
        <option value="CD">CD</option>
      </select>

      <select
        className="text-sm border-gray-300 rounded-md shadow-sm focus:border-blue-500 focus:ring-blue-500"
        value={priorityFilter}
        onChange={(e) => onPriorityChange(e.target.value as any)}
      >
        <option value="all">All Priorities</option>
        <option value="low">Low</option>
        <option value="medium">Medium</option>
        <option value="high">High</option>
        <option value="critical">Critical</option>
      </select>
    </div>
  );
};

export default CaseFilters;
