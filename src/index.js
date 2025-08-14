import React, { useEffect } from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));

function Root() {
  useEffect(() => {
    // Discover backend base URL dynamically and expose on window
    (async () => {
      if (typeof window === 'undefined') return;
      if (process.env.REACT_APP_API_BASE) {
        window.__SHBK_API_BASE = process.env.REACT_APP_API_BASE;
        return;
      }

      const host = window.location.hostname || '127.0.0.1';
      const candidates = [
        `http://${host}:5000`,
        `http://${host}:5001`,
        'http://127.0.0.1:5000',
        'http://127.0.0.1:5001',
        'http://localhost:5000',
        'http://localhost:5001'
      ];

      const tryBase = async (base) => {
        try {
          const res = await fetch(`${base}/api/health`, { method: 'GET' });
          if (res.ok) return true;
        } catch (e) {}
        return false;
      };

      for (const base of candidates) {
        // eslint-disable-next-line no-await-in-loop
        const ok = await tryBase(base);
        if (ok) {
          window.__SHBK_API_BASE = base;
          // eslint-disable-next-line no-console
          console.log('Backend detected at', base);
          return;
        }
      }

      // Fallback: same-origin (for production build served by backend)
      window.__SHBK_API_BASE = '';
    })();
  }, []);

  return (
    <React.StrictMode>
      <App />
    </React.StrictMode>
  );
}

root.render(<Root />);
