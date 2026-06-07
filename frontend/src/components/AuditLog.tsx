import { History } from 'lucide-react';

interface AuditLogProps {
  caseId: string;
}

const AuditLog = ({ caseId }: AuditLogProps) => {
  // Placeholder for audit log data
  const logs = [
    { id: 1, action: 'Case Created', user: 'System', date: '2026-06-01 10:05' },
    { id: 2, action: 'AI Analysis Completed', user: 'AI Engine', date: '2026-06-01 10:06' },
    { id: 3, action: 'Status Updated to In-Progress', user: 'User A', date: '2026-06-02 14:40' },
  ];

  return (
    <div className="bg-white shadow-sm border border-gray-200 rounded-lg p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
        <History className="h-5 w-5 text-gray-500" />
        Audit Trail
      </h2>
      <div className="flow-root">
        <ul className="-mb-8">
          {logs.map((log, logIdx) => (
            <li key={log.id}>
              <div className="relative pb-8">
                {logIdx !== logs.length - 1 ? (
                  <span className="absolute top-4 left-4 -ml-px h-full w-0.5 bg-gray-200" aria-hidden="true" />
                ) : null}
                <div className="relative flex space-x-3">
                  <div>
                    <span className="h-8 w-8 rounded-full bg-gray-100 flex items-center justify-center ring-8 ring-white">
                      <History className="h-4 w-4 text-gray-500" />
                    </span>
                  </div>
                  <div className="min-w-0 flex-1 pt-1.5 flex justify-between space-x-4">
                    <div>
                      <p className="text-sm text-gray-500">
                        {log.action} <span className="font-medium text-gray-900">by {log.user}</span>
                      </p>
                    </div>
                    <div className="text-right text-sm whitespace-nowrap text-gray-500">
                      <time dateTime={log.date}>{log.date}</time>
                    </div>
                  </div>
                </div>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default AuditLog;
