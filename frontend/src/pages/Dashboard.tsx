import React, { useState } from 'react';
import { Send, Loader2 } from 'lucide-react';

export default function Dashboard() {
  const [task, setTask] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    // TODO: API Call to submit task
    setTimeout(() => setIsSubmitting(false), 2000);
  };

  return (
    <div className="p-10 max-w-5xl mx-auto">
      <div className="mb-10">
        <h1 className="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">
          Agentic Task Dashboard
        </h1>
        <p className="text-lg text-slate-500">
          Delegate complex objectives to your autonomous AI team.
        </p>
      </div>

      <div className="bg-white rounded-2xl shadow-xl shadow-slate-200/50 p-8 mb-10 border border-slate-100 transition-all hover:shadow-2xl hover:shadow-slate-200/50">
        <h2 className="text-xl font-semibold text-slate-800 mb-6">New Objective</h2>
        <form onSubmit={handleSubmit}>
          <textarea
            value={task}
            onChange={(e) => setTask(e.target.value)}
            placeholder="e.g. Research the Indian AI startup ecosystem and generate a market analysis report..."
            className="w-full h-32 p-4 bg-slate-50 border border-slate-200 rounded-xl focus:ring-4 focus:ring-blue-500/20 focus:border-blue-500 transition-all resize-none text-slate-700 placeholder-slate-400"
            required
          />
          <div className="mt-6 flex justify-end">
            <button
              type="submit"
              disabled={isSubmitting || !task.trim()}
              className="flex items-center space-x-2 bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl font-medium transition-all transform hover:scale-105 active:scale-95 disabled:opacity-50 disabled:hover:scale-100"
            >
              {isSubmitting ? <Loader2 className="w-5 h-5 animate-spin" /> : <Send className="w-5 h-5" />}
              <span>{isSubmitting ? 'Delegating...' : 'Delegate Task'}</span>
            </button>
          </div>
        </form>
      </div>
      
      <div>
        <h2 className="text-xl font-semibold text-slate-800 mb-6">Recent Tasks</h2>
        <div className="grid gap-4">
          {/* Placeholder for task list */}
          <div className="bg-white p-6 rounded-xl border border-slate-100 shadow-sm flex items-center justify-between hover:border-blue-200 transition-colors cursor-pointer">
            <div>
              <h3 className="font-semibold text-slate-800">Market Analysis Report</h3>
              <p className="text-sm text-slate-500 mt-1">Research the Indian AI startup ecosystem...</p>
            </div>
            <div className="bg-emerald-100 text-emerald-700 px-3 py-1 rounded-full text-sm font-medium">
              Completed
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
