const About = () => {
  return (
    <div className="bg-white shadow-sm border border-gray-200 rounded-lg p-8 max-w-3xl mx-auto">
      <h1 className="text-3xl font-bold text-gray-900 mb-6 text-center">About MCMC Compliance System</h1>
      <div className="space-y-4 text-gray-700 leading-relaxed">
        <p>
          This dashboard is part of our MCMC Compliance Case Automation System, designed to streamline 
          the ingestion, analysis, and management of compliance-related communications.
        </p>
        <p>
          We use AI to automatically classify incoming emails and extract key structured data like deadlines, 
          parties, and regulation references, helping compliance teams act faster.
        </p>
        <div className="pt-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-3">System Features</h2>
          <ul className="list-disc pl-5 space-y-2">
            <li><strong>Automated Ingestion:</strong> Connects to IMAP mailboxes to capture compliance notices.</li>
            <li><strong>AI-Powered Extraction:</strong> Automatically identifies case types and key data.</li>
            <li><strong>Centralized Dashboard:</strong> Track the status and deadlines of all compliance matters.</li>
            <li><strong>Full Audit Trail:</strong> Maintain a history of all communications and status changes.</li>
          </ul>
        </div>
        <p className="pt-6 text-sm text-gray-500 text-center">
          Built by Tandem Engineering.
        </p>
      </div>
    </div>
  );
};

export default About;
