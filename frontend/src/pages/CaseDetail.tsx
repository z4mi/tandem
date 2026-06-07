import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Clock } from 'lucide-react';
import toast from 'react-hot-toast';
import { getCaseById, getEmailsForCase, getAttachmentsForCase } from '../api/cases';
import { Case, Email, Attachment } from '../types';
import StatusBadge from '../components/StatusBadge';
import PriorityBadge from '../components/PriorityBadge';
import EmailThread from '../components/EmailThread';
import AttachmentList from '../components/AttachmentList';
import MetadataPanel from '../components/MetadataPanel';
import AuditLog from '../components/AuditLog';

const CaseDetail = () => {
  const { id } = useParams<{ id: string }>();
  const [caseData, setCaseData] = useState<Case | null>(null);
  const [emails, setEmails] = useState<Email[]>([]);
  const [attachments, setAttachments] = useState<Attachment[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      if (!id) return;
      setIsLoading(true);
      try {
        const [c, e, a] = await Promise.all([
          getCaseById(id),
          getEmailsForCase(id),
          getAttachmentsForCase(id),
        ]);
        
        if (c) setCaseData(c);
        setEmails(e.length > 0 ? e : (c?.emails || []));
        setAttachments(a.length > 0 ? a : (c?.attachments || []));
      } catch (error) {
        toast.error('Failed to load case details. Showing local fallback.');
      } finally {
        setIsLoading(false);
      }
    };
    fetchData();
  }, [id]);

  if (isLoading) {
    return (
      <div className="flex justify-center items-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (!caseData) {
    return (
      <div className="text-center py-12">
        <h2 className="text-xl font-semibold text-gray-900">Case not found</h2>
        <Link to="/" className="text-blue-600 hover:underline mt-2 inline-block">Back to dashboard</Link>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-4">
        <Link to="/" className="p-2 hover:bg-gray-100 rounded-full transition-colors">
          <ArrowLeft className="h-5 w-5 text-gray-500" />
        </Link>
        <div>
          <h1 className="text-2xl font-bold text-gray-900">{caseData.case_number || 'No Case Number'}</h1>
          <p className="text-sm text-gray-500">{caseData.subject}</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Main Content - Emails and Details */}
        <div className="lg:col-span-2 space-y-6">
          {/* Case Info Card */}
          <div className="bg-white shadow-sm border border-gray-200 rounded-lg p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
              <Clock className="h-5 w-5 text-blue-500" />
              Case Details
            </h2>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <p className="text-xs font-medium text-gray-500 uppercase">Type</p>
                <p className="mt-1 text-sm text-gray-900">{caseData.case_type}</p>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 uppercase">Status</p>
                <div className="mt-1">
                  <StatusBadge status={caseData.status} />
                </div>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 uppercase">Priority</p>
                <div className="mt-1">
                  <PriorityBadge priority={caseData.priority} />
                </div>
              </div>
              <div>
                <p className="text-xs font-medium text-gray-500 uppercase">Received At</p>
                <p className="mt-1 text-sm text-gray-900">{new Date(caseData.received_at).toLocaleString()}</p>
              </div>
            </div>
            <div className="mt-6">
              <p className="text-xs font-medium text-gray-500 uppercase">Description</p>
              <p className="mt-1 text-sm text-gray-700 whitespace-pre-wrap">{caseData.description || 'No description provided.'}</p>
            </div>
          </div>

          <EmailThread emails={emails} />
          
          <AuditLog caseId={caseData.id} />
        </div>

        {/* Sidebar - Metadata and Attachments */}
        <div className="space-y-6">
          <MetadataPanel metadata={caseData.metadata_records} />
          <AttachmentList attachments={attachments} />
        </div>
      </div>
    </div>
  );
};

export default CaseDetail;
