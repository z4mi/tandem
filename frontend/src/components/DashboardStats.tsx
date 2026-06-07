import { Stats } from '../api/stats';
import { LayoutDashboard, AlertCircle, CheckCircle2, Clock } from 'lucide-react';

interface DashboardStatsProps {
  stats: Stats;
}

const DashboardStats = ({ stats }: DashboardStatsProps) => {
  const statCards = [
    {
      label: 'New Cases',
      value: stats.cases_by_status.new || 0,
      icon: <AlertCircle className="h-6 w-6 text-blue-500" />,
      bg: 'bg-blue-50',
    },
    {
      label: 'In Progress',
      value: stats.cases_by_status['in-progress'] || 0,
      icon: <Clock className="h-6 w-6 text-yellow-500" />,
      bg: 'bg-yellow-50',
    },
    {
      label: 'Resolved',
      value: stats.cases_by_status.resolved || 0,
      icon: <CheckCircle2 className="h-6 w-6 text-green-500" />,
      bg: 'bg-green-50',
    },
    {
      label: 'Overdue',
      value: stats.overdue_count,
      icon: <AlertCircle className="h-6 w-6 text-red-500" />,
      bg: 'bg-red-50',
    },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {statCards.map((stat, idx) => (
        <div key={idx} className="bg-white p-6 rounded-lg shadow-sm border border-gray-200 flex items-center">
          <div className={`${stat.bg} p-3 rounded-lg mr-4`}>
            {stat.icon}
          </div>
          <div>
            <p className="text-sm font-medium text-gray-500">{stat.label}</p>
            <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default DashboardStats;
