import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Router, Wifi, Settings, Shield } from 'lucide-react';

const RouterControl = () => {
  const API_BASE = (typeof window !== 'undefined' && window.__SHBK_API_BASE) || process.env.REACT_APP_API_BASE || '';
  const [status, setStatus] = useState({ connected: false, ssid: '-', security: '-', message: '' });
  const [connecting, setConnecting] = useState(false);
  const [devices, setDevices] = useState([]);

  const connectRouter = async () => {
    try {
      const ip = window.prompt('Router IP address', '192.168.1.1');
      if (!ip) return;
      const username = window.prompt('Username', 'admin');
      if (username === null) return;
      const password = window.prompt('Password') || '';
      setConnecting(true);
      setStatus(s => ({ ...s, message: '' }));
      const res = await fetch(`${API_BASE}/api/router/connect`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ip, username, password })
      });
      const data = await res.json();
      if (data && data.success) {
        setStatus({ connected: true, ssid: '-', security: '-', message: 'Connected' });
        fetchRouterDevices();
      } else {
        setStatus(s => ({ ...s, message: data.error || data.message || 'Failed to connect' }));
      }
    } catch (e) {
      setStatus(s => ({ ...s, message: 'Failed to contact backend' }));
    } finally {
      setConnecting(false);
    }
  };

  const fetchRouterDevices = async () => {
    try {
      const res = await fetch(`${API_BASE}/api/router/devices`);
      const data = await res.json();
      setDevices(Array.isArray(data.devices) ? data.devices : []);
    } catch (e) {
      setDevices([]);
    }
  };

  return (
    <div className="p-6 space-y-6">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex items-center justify-between"
      >
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Router Control</h1>
          <p className="text-dark-400">
            Manage your router and connected devices
          </p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Router Status</h3>
          <div className="space-y-4">
            <div className="flex items-center space-x-3">
              <Router className="w-5 h-5 text-primary-400" />
              <span className="text-white">Status: {status.connected ? 'Connected' : 'Disconnected'}</span>
            </div>
            <div className="flex items-center space-x-3">
              <Wifi className="w-5 h-5 text-success-400" />
              <span className="text-white">SSID: {status.ssid}</span>
            </div>
            <div className="flex items-center space-x-3">
              <Shield className="w-5 h-5 text-warning-400" />
              <span className="text-white">Security: {status.security}</span>
            </div>
            {status.message && (
              <div className="text-sm text-dark-300">{status.message}</div>
            )}
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Quick Actions</h3>
          <div className="space-y-3">
            <button onClick={connectRouter} className="w-full p-3 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors">
              {connecting ? 'Connecting...' : 'Connect to Router'}
            </button>
            <button onClick={fetchRouterDevices} className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors">
              View Connected Devices
            </button>
            <button className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors">
              Router Settings
            </button>
          </div>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-4">Connected Devices</h3>
        {devices.length === 0 ? (
          <div className="text-center text-dark-400 py-8">
            <Settings className="w-16 h-16 mx-auto mb-4 opacity-50" />
            <p>Connect to your router to view devices</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead>
                <tr className="text-left text-dark-300">
                  <th className="py-2 pr-4">Hostname</th>
                  <th className="py-2 pr-4">IP</th>
                  <th className="py-2 pr-4">MAC</th>
                  <th className="py-2 pr-4">Status</th>
                </tr>
              </thead>
              <tbody>
                {devices.map((d, idx) => (
                  <tr key={idx} className="border-t border-dark-700 text-white">
                    <td className="py-2 pr-4">{d.hostname || '-'}</td>
                    <td className="py-2 pr-4">{d.ip || '-'}</td>
                    <td className="py-2 pr-4">{d.mac || '-'}</td>
                    <td className="py-2 pr-4">{d.status || '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </motion.div>
    </div>
  );
};

export default RouterControl;
