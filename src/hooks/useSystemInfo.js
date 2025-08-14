import { useState, useEffect } from 'react';

export function useSystemInfo() {
  const [systemInfo, setSystemInfo] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchSystemInfo() {
      try {
        setLoading(true);
        
        // Try to get system info from Electron API first
        if (window.electronAPI) {
          try {
            const info = await window.electronAPI.getSystemInfo();
            setSystemInfo(info);
            return;
          } catch (e) {
            console.log('Electron API not available, using fallback');
          }
        }
        
        // Fallback: Get basic system info from browser
        const fallbackInfo = {
          platform: navigator.platform,
          userAgent: navigator.userAgent,
          language: navigator.language,
          cookieEnabled: navigator.cookieEnabled,
          onLine: navigator.onLine,
          hardwareConcurrency: navigator.hardwareConcurrency,
          deviceMemory: navigator.deviceMemory,
          timestamp: new Date().toISOString()
        };
        
        setSystemInfo(fallbackInfo);
        
      } catch (err) {
        setError(err.message);
        console.error('Error fetching system info:', err);
      } finally {
        setLoading(false);
      }
    }

    fetchSystemInfo();
  }, []);

  return { systemInfo, loading, error };
}
