import { BrowserRouter as Router, Routes, Route, NavLink } from 'react-router-dom';
import { LayoutDashboard, FileText, ActivitySquare } from 'lucide-react';
import Dashboard from '../pages/Dashboard';
import Documents from '../pages/Documents';
import AgentMonitor from '../pages/AgentMonitor';

export default function Sidebar() {
  const navItems = [
    { name: 'Dashboard', path: '/', icon: LayoutDashboard },
    { name: 'Knowledge Base', path: '/documents', icon: FileText },
    { name: 'Agent Monitor', path: '/monitor', icon: ActivitySquare },
  ];

  return (
    <div className="flex h-screen bg-slate-900 w-64 flex-col text-slate-300">
      <div className="p-6 text-2xl font-bold text-white tracking-tight">
        <span className="text-blue-500">Agent</span>Flow
      </div>
      <nav className="flex-1 space-y-2 p-4">
        {navItems.map((item) => (
          <NavLink
            key={item.name}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center space-x-3 rounded-lg px-4 py-3 transition-all duration-200 ${
                isActive
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-900/50'
                  : 'hover:bg-slate-800 hover:text-white'
              }`
            }
          >
            <item.icon className="h-5 w-5" />
            <span className="font-medium">{item.name}</span>
          </NavLink>
        ))}
      </nav>
      <div className="p-4 text-xs text-slate-500 text-center">
        Enterprise Multi-Agent System
      </div>
    </div>
  );
}
