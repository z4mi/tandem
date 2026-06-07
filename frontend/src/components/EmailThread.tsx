import { Mail } from 'lucide-react';
import { Email } from '../types';

interface EmailThreadProps {
  emails: Email[];
}

const EmailThread = ({ emails }: EmailThreadProps) => {
  return (
    <div className="bg-white shadow-sm border border-gray-200 rounded-lg overflow-hidden">
      <div className="px-6 py-4 border-b border-gray-200 bg-gray-50 flex items-center gap-2">
        <Mail className="h-5 w-5 text-gray-500" />
        <h2 className="text-lg font-semibold text-gray-900">Email Thread</h2>
      </div>
      <div className="divide-y divide-gray-200">
        {emails.length > 0 ? (
          emails.map((email) => (
            <div key={email.id} className="p-6 hover:bg-gray-50 transition-colors">
              <div className="flex justify-between items-start mb-2">
                <div>
                  <p className="text-sm font-bold text-gray-900">{email.sender}</p>
                  <p className="text-xs text-gray-500">{email.subject}</p>
                </div>
                <p className="text-xs text-gray-400">{new Date(email.received_at).toLocaleString()}</p>
              </div>
              <p className="text-sm text-gray-700 mt-4 whitespace-pre-wrap">{email.body}</p>
            </div>
          ))
        ) : (
          <div className="p-6 text-center text-gray-500 text-sm">No emails found for this case.</div>
        )}
      </div>
    </div>
  );
};

export default EmailThread;
