import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Network, Search, Users, Activity } from 'lucide-react';

const NetworkScanner = () => {
  const API_BASE = (typeof window !== 'undefined' && window.__SHBK_API_BASE) || process.env.REACT_APP_API_BASE || '';
  const [scanning, setScanning] = useState(false);
  const [devices, setDevices] = useState([]);
  const [loadingDevices, setLoadingDevices] = useState(false);
  const [message, setMessage] = useState('');

  const startScan = async () => {
    try {
      setMessage('');
      setScanning(true);
      const res = await fetch(`${API_BASE}/api/network/scan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ options: { mode: 'quick' } }),
      });
      const data = await res.json();
      if (!data.success) {
        setMessage(data.message || data.error || 'Failed to start scan');
        setScanning(false);
      } else {
        setMessage('Scan started');
        // Optionally poll devices after a short delay
        setTimeout(fetchDevices, 2000);
      }
    } catch (e) {
      setMessage('Failed to contact backend');
      setScanning(false);
    }
  };

  const fetchDevices = async () => {
    try {
      setLoadingDevices(true);
      const res = await fetch(`${API_BASE}/api/network/devices`);
      const data = await res.json();
      setDevices(Array.isArray(data.devices) ? data.devices : []);
    } catch (e) {
      setDevices([]);
    } finally {
      setLoadingDevices(false);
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
          <h1 className="text-3xl font-bold text-white mb-2">Network Scanner</h1>
          <p className="text-dark-400">
            Discover and monitor devices on your network
          </p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Network Status</h3>
          <div className="space-y-4">
            <div className="flex items-center space-x-3">
              <Network className="w-5 h-5 text-primary-400" />
              <span className="text-white">Network: Active</span>
            </div>
            <div className="flex items-center space-x-3">
              <Users className="w-5 h-5 text-success-400" />
              <span className="text-white">Devices: {devices.length}</span>
            </div>
            <div className="flex items-center space-x-3">
              <Activity className="w-5 h-5 text-warning-400" />
              <span className="text-white">Scanning: {scanning ? 'Active' : 'Idle'}</span>
            </div>
            {message && (
              <div className="text-sm text-dark-300">{message}</div>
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
            <button onClick={startScan} className="w-full p-3 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors">
              Start Network Scan
            </button>
            <button onClick={fetchDevices} className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors">
              {loadingDevices ? 'Loading Devices...' : 'View All Devices'}
            </button>
            <button disabled className="w-full p-3 bg-dark-700 text-white rounded-lg opacity-50 cursor-not-allowed">
              Export Results
            </button>
          </div>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-4">Network Devices</h3>
        {devices.length === 0 ? (
          <div className="text-center text-dark-400 py-8">
            <Search className="w-16 h-16 mx-auto mb-4 opacity-50" />
            <p>Start a network scan to discover devices</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead>
                <tr className="text-left text-dark-300">
                  <th className="py-2 pr-4">IP</th>
                  <th className="py-2 pr-4">MAC</th>
                  <th className="py-2 pr-4">Hostname</th>
                  <th className="py-2 pr-4">Vendor</th>
                  <th className="py-2 pr-4">Status</th>
                </tr>
              </thead>
              <tbody>
                {devices.map((d, idx) => (
                  <tr key={idx} className="border-t border-dark-700 text-white">
                    <td className="py-2 pr-4">{d.ip || '-'}</td>
                    <td className="py-2 pr-4">{d.mac || '-'}</td>
                    <td className="py-2 pr-4">{d.hostname || '-'}</td>
                    <td className="py-2 pr-4">{d.vendor || '-'}</td>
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

export default NetworkScanner;
