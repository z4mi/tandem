import { Paperclip } from 'lucide-react';
import { Attachment } from '../types';

interface AttachmentListProps {
  attachments: Attachment[];
}

const AttachmentList = ({ attachments }: AttachmentListProps) => {
  return (
    <div className="bg-white shadow-sm border border-gray-200 rounded-lg p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
        <Paperclip className="h-5 w-5 text-gray-500" />
        Attachments
      </h2>
      <div className="space-y-3">
        {attachments.length > 0 ? (
          attachments.map((file) => (
            <div key={file.id} className="flex items-center p-3 border border-gray-100 rounded-lg hover:bg-gray-50 cursor-pointer transition-colors group">
              <div className="bg-blue-50 p-2 rounded group-hover:bg-blue-100">
                <Paperclip className="h-4 w-4 text-blue-600" />
              </div>
              <div className="ml-3 overflow-hidden">
                <p className="text-sm font-medium text-gray-900 truncate">{file.filename}</p>
                <p className="text-xs text-gray-500">{file.size}</p>
              </div>
            </div>
          ))
        ) : (
          <div className="text-center py-4 text-gray-500 text-sm">No attachments found.</div>
        )}
      </div>
    </div>
  );
};

export default AttachmentList;
