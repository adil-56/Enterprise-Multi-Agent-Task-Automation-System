import React from 'react';
import { Network, BrainCircuit, Search, LineChart, PenTool, CheckSquare } from 'lucide-react';

const agents = [
  { id: 'planner', name: 'Planner Agent', icon: BrainCircuit, color: 'bg-indigo-500' },
  { id: 'researcher', name: 'Research Agent', icon: Search, color: 'bg-blue-500' },
  { id: 'analyst', name: 'Analyst Agent', icon: LineChart, color: 'bg-cyan-500' },
  { id: 'writer', name: 'Writer Agent', icon: PenTool, color: 'bg-emerald-500' },
  { id: 'reviewer', name: 'Reviewer Agent', icon: CheckSquare, color: 'bg-amber-500' },
];

export default function AgentMonitor() {
  const activeAgent = 'researcher'; // Mock active agent

  return (
    <div className="p-10 max-w-5xl mx-auto">
      <div className="mb-10">
        <h1 className="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">
          Live Agent Monitor
        </h1>
        <p className="text-lg text-slate-500">
          Track the execution flow of your LangGraph multi-agent system in real-time.
        </p>
      </div>

      <div className="bg-white rounded-2xl shadow-xl shadow-slate-200/50 p-10 border border-slate-100">
        <div className="flex justify-between items-center mb-12">
          <div className="flex items-center space-x-3">
            <Network className="w-6 h-6 text-slate-400" />
            <h2 className="text-xl font-semibold text-slate-800">Task Execution Graph</h2>
          </div>
          <div className="flex items-center space-x-2 text-sm font-medium text-emerald-600 bg-emerald-50 px-3 py-1 rounded-full">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span>Task In Progress</span>
          </div>
        </div>

        <div className="relative">
          {/* Connection Line */}
          <div className="absolute top-1/2 left-0 w-full h-1 bg-slate-100 -translate-y-1/2 z-0 rounded-full"></div>
          
          <div className="relative z-10 flex justify-between items-center">
            {agents.map((agent, index) => {
              const isActive = agent.id === activeAgent;
              const isPast = agents.findIndex(a => a.id === activeAgent) > index;
              
              return (
                <div key={agent.id} className="flex flex-col items-center group">
                  <div 
                    className={`w-16 h-16 rounded-2xl flex items-center justify-center transition-all duration-500 shadow-lg ${
                      isActive ? \`\${agent.color} text-white scale-110 shadow-\${agent.color}/40 ring-4 ring-white\` :
                      isPast ? 'bg-slate-800 text-white shadow-slate-800/20' : 
                      'bg-white text-slate-400 border-2 border-slate-200 group-hover:border-slate-300'
                    }`}
                  >
                    <agent.icon className={\`w-8 h-8 \${isActive ? 'animate-pulse' : ''}\`} />
                  </div>
                  <div className="mt-4 text-center">
                    <h4 className={\`font-semibold \${isActive ? 'text-slate-900' : 'text-slate-500'}\`}>{agent.name}</h4>
                    <p className="text-xs text-slate-400 mt-1 uppercase tracking-wider font-medium">
                      {isActive ? 'Processing...' : isPast ? 'Completed' : 'Waiting'}
                    </p>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
      
      <div className="mt-10 bg-slate-900 rounded-2xl p-6 shadow-xl border border-slate-800 overflow-hidden">
        <div className="flex items-center space-x-3 mb-4 text-slate-400 border-b border-slate-800 pb-4">
          <span className="w-3 h-3 rounded-full bg-red-500"></span>
          <span className="w-3 h-3 rounded-full bg-yellow-500"></span>
          <span className="w-3 h-3 rounded-full bg-green-500"></span>
          <span className="ml-4 font-mono text-sm">terminal_output.log</span>
        </div>
        <div className="font-mono text-sm text-slate-300 space-y-2 h-48 overflow-y-auto">
          <p className="text-emerald-400">→ [Planner] Task received: Research Indian AI startup ecosystem.</p>
          <p className="text-emerald-400">→ [Planner] Plan created. Delegating to Researcher.</p>
          <p className="text-blue-400">→ [Researcher] Connecting to ChromaDB vector store...</p>
          <p className="text-blue-400">→ [Researcher] Retrieving relevant documents (k=5)...</p>
          <p className="text-blue-400 animate-pulse">→ [Researcher] Synthesizing context chunks...</p>
        </div>
      </div>
    </div>
  );
}
