import { Brain, Calendar, User, CheckCircle } from 'lucide-react';
import { CaseMetadata } from '../types';

interface MetadataPanelProps {
  metadata?: CaseMetadata;
}

const MetadataPanel = ({ metadata }: MetadataPanelProps) => {
  let parsedData: any = null;
  if (metadata?.extracted_data) {
    try {
      parsedData = JSON.parse(metadata.extracted_data);
    } catch (e) {
      console.error('Failed to parse metadata extracted_data', e);
    }
  }

  return (
    <div className="bg-white shadow-sm border border-gray-200 rounded-lg p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
        <Brain className="h-5 w-5 text-purple-500" />
        AI Extraction
      </h2>
      {parsedData ? (
        <div className="space-y-4">
          {parsedData.extracted_dates && (
            <div>
              <p className="text-xs font-medium text-gray-500 uppercase flex items-center gap-1">
                <Calendar className="h-3 w-3" />
                Key Dates
              </p>
              <div className="mt-2 space-y-1">
                {parsedData.extracted_dates.map((date: any, idx: number) => (
                  <div key={idx} className="flex justify-between text-sm">
                    <span className="text-gray-600">{date.label}:</span>
                    <span className="font-medium text-gray-900">{date.date}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {parsedData.parties && (
            <div>
              <p className="text-xs font-medium text-gray-500 uppercase flex items-center gap-1">
                <User className="h-3 w-3" />
                Parties
              </p>
              <div className="mt-2 flex flex-wrap gap-1">
                {parsedData.parties.map((party: string, idx: number) => (
                  <span key={idx} className="bg-gray-100 text-gray-700 px-2 py-0.5 rounded text-xs">
                    {party}
                  </span>
                ))}
              </div>
            </div>
          )}

          {parsedData.compliance_items && (
            <div>
              <p className="text-xs font-medium text-gray-500 uppercase flex items-center gap-1">
                <CheckCircle className="h-3 w-3" />
                Compliance Items
              </p>
              <ul className="mt-2 space-y-1">
                {parsedData.compliance_items.map((item: string, idx: number) => (
                  <li key={idx} className="text-sm text-gray-700 flex items-start gap-1">
                    <span className="text-blue-500 mt-1">•</span>
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="pt-4 border-t border-gray-100">
            <div className="flex justify-between items-center">
              <span className="text-xs font-medium text-gray-500 uppercase">Confidence Score</span>
              <span className={`text-sm font-bold ${metadata?.confidence_score && metadata.confidence_score > 0.9 ? 'text-green-600' : 'text-yellow-600'}`}>
                {metadata?.confidence_score ? Math.round(metadata.confidence_score * 100) : 0}%
              </span>
            </div>
            <div className="mt-1 w-full bg-gray-200 rounded-full h-1.5">
              <div 
                className={`h-1.5 rounded-full ${metadata?.confidence_score && metadata.confidence_score > 0.9 ? 'bg-green-500' : 'bg-yellow-500'}`}
                style={{ width: `${(metadata?.confidence_score || 0) * 100}%` }}
              ></div>
            </div>
          </div>
          <p className="text-[10px] text-gray-400 mt-2">Model: {metadata?.ai_model_version || 'unknown'}</p>
        </div>
      ) : (
        <div className="text-center py-4 text-gray-500 text-sm">AI analysis pending...</div>
      )}
    </div>
  );
};

export default MetadataPanel;
