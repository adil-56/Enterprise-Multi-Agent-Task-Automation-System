import React, { useState } from 'react';
import { UploadCloud, FileText } from 'lucide-react';

export default function Documents() {
  const [isDragging, setIsDragging] = useState(false);

  return (
    <div className="p-10 max-w-5xl mx-auto">
      <div className="mb-10">
        <h1 className="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">
          Knowledge Base
        </h1>
        <p className="text-lg text-slate-500">
          Upload PDFs to provide context for your agentic workflows.
        </p>
      </div>

      <div
        className={`bg-white rounded-2xl border-2 border-dashed p-12 text-center transition-all ${
          isDragging ? 'border-blue-500 bg-blue-50' : 'border-slate-300 hover:border-blue-400'
        }`}
        onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={(e) => { e.preventDefault(); setIsDragging(false); }}
      >
        <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-blue-100 text-blue-600 mb-6">
          <UploadCloud className="w-8 h-8" />
        </div>
        <h3 className="text-lg font-semibold text-slate-800 mb-2">Click or drag file to this area to upload</h3>
        <p className="text-slate-500 mb-8">Support for a single or bulk upload. Strictly prohibit from uploading company data or other band files.</p>
        <label className="bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 px-8 py-3 rounded-xl font-medium transition-colors cursor-pointer shadow-sm">
          Select Files
          <input type="file" className="hidden" accept=".pdf" multiple />
        </label>
      </div>

      <div className="mt-12">
        <h2 className="text-xl font-semibold text-slate-800 mb-6">Uploaded Documents</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Placeholder for Document Card */}
          <div className="bg-white p-6 rounded-xl border border-slate-100 shadow-sm flex items-start space-x-4 hover:shadow-md transition-shadow">
            <div className="p-3 bg-red-50 text-red-500 rounded-lg">
              <FileText className="w-6 h-6" />
            </div>
            <div>
              <h4 className="font-semibold text-slate-800 truncate" title="AI_Startup_Report_2023.pdf">AI_Startup_Report.pdf</h4>
              <p className="text-sm text-slate-500 mt-1">2.4 MB • Uploaded 2h ago</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
