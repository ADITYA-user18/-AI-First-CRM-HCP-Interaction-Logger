import { useState, useEffect } from 'react';
import InteractionForm from './components/InteractionForm';
import ChatPanel from './components/ChatPanel';
import { FiMoon, FiSun } from 'react-icons/fi';

export default function App() {
  const [isDark, setIsDark] = useState(false);

  useEffect(() => {
    if (isDark) {
      document.body.classList.add('dark');
    } else {
      document.body.classList.remove('dark');
    }
  }, [isDark]);

  return (
    <div className="app-container">
      <div className="header-row">
        <h1 className="page-title">Log HCP Interaction</h1>
        <button className="theme-toggle" onClick={() => setIsDark(!isDark)}>
          {isDark ? <><FiSun size={16} /> Light Mode</> : <><FiMoon size={16} /> Dark Mode</>}
        </button>
      </div>
      
      <div className="split-layout">
        <div className="panel-left">
          <div className="form-header">
            Interaction Details
          </div>
          <InteractionForm />
        </div>
        <div className="panel-right">
          <div className="chat-header">
            <div className="chat-header-title">
              🤖 AI Assistant
            </div>
            <div className="chat-header-sub">
              Log interaction via chat
            </div>
          </div>
          <ChatPanel />
        </div>
      </div>
    </div>
  );
}
