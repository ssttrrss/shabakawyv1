import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { 
  Activity, 
  Shield, 
  Wifi, 
  Users, 
  AlertTriangle, 
  CheckCircle,
  Play,
  Square,
  RefreshCw
} from 'lucide-react';
import { useApp } from '../context/AppContext';
import { 
  LineChart, 
  Line, 
  AreaChart, 
  Area, 
  BarChart, 
  Bar, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell
} from 'recharts';

const Dashboard = () => {
  const { 
    systemInfo, 
    networkScanResults, 
    routerStatus, 
    securityThreats, 
    isScanning, 
    isConnected,
    loading,
    error,
    startNetworkScan,
    stopNetworkScan,
    refreshNetworkDevices,
    refreshSystemInfo,
    refreshSecurityThreats
  } = useApp();

  const [currentTime, setCurrentTime] = useState(new Date());

  // Update time every second
  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  // Mock data for charts (replace with real data when available)
  const networkTrafficData = [
    { time: '00:00', incoming: 120, outgoing: 80 },
    { time: '04:00', incoming: 90, outgoing: 60 },
    { time: '08:00', incoming: 200, outgoing: 150 },
    { time: '12:00', incoming: 300, outgoing: 250 },
    { time: '16:00', incoming: 280, outgoing: 220 },
    { time: '20:00', incoming: 180, outgoing: 140 },
    { time: '23:59', incoming: 100, outgoing: 70 }
  ];

  const threatDistributionData = [
    { name: 'DDoS', value: securityThreats.filter(t => t.threat_type === 'ddos').length, color: '#ef4444' },
    { name: 'MITM', value: securityThreats.filter(t => t.threat_type === 'mitm').length, color: '#f59e0b' },
    { name: 'Spoofing', value: securityThreats.filter(t => t.threat_type === 'spoofing').length, color: '#8b5cf6' },
    { name: 'Anomaly', value: securityThreats.filter(t => t.threat_type === 'anomaly').length, color: '#06b6d4' }
  ];

  const systemPerformanceData = [
    { metric: 'CPU', value: systemInfo.cpu_percent || 45, color: '#3b82f6' },
    { metric: 'Memory', value: systemInfo.memory_percent || 62, color: '#10b981' },
    { metric: 'Disk', value: systemInfo.disk_percent || 28, color: '#f59e0b' },
    { metric: 'Network', value: 78, color: '#8b5cf6' }
  ];

  const handleNetworkScan = async () => {
    if (isScanning) {
      await stopNetworkScan();
    } else {
      await startNetworkScan('comprehensive');
    }
  };

  const handleRefresh = async () => {
    await Promise.all([
      refreshSystemInfo(),
      refreshNetworkDevices(),
      refreshSecurityThreats()
    ]);
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'connected': return 'text-success-400';
      case 'scanning': return 'text-warning-400';
      case 'disconnected': return 'text-danger-400';
      default: return 'text-dark-400';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'connected': return <CheckCircle className="w-5 h-5 text-success-400" />;
      case 'scanning': return <Activity className="w-5 h-5 text-warning-400" />;
      case 'disconnected': return <AlertTriangle className="w-5 h-5 text-danger-400" />;
      default: return <AlertTriangle className="w-5 h-5 text-dark-400" />;
    }
  };

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex items-center justify-between"
      >
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Dashboard</h1>
          <p className="text-dark-400">
            Welcome back! Here's what's happening with your network security.
          </p>
        </div>
        <div className="text-right">
          <div className="text-sm text-dark-400">{currentTime.toLocaleDateString()}</div>
          <div className="text-lg font-mono text-white">{currentTime.toLocaleTimeString()}</div>
        </div>
      </motion.div>

      {/* Error Display */}
      {error && (
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="bg-danger-900/20 border border-danger-700 rounded-xl p-4"
        >
          <div className="flex items-center space-x-3">
            <AlertTriangle className="w-5 h-5 text-danger-400" />
            <span className="text-danger-400">{error}</span>
          </div>
        </motion.div>
      )}

      {/* Quick Stats */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6"
      >
        <div className="bg-dark-800 border border-dark-700 rounded-xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-dark-400 text-sm">Network Status</p>
              <p className="text-2xl font-bold text-white">
                {isScanning ? 'Scanning' : routerStatus === 'connected' ? 'Connected' : 'Disconnected'}
              </p>
            </div>
            {getStatusIcon(routerStatus)}
          </div>
        </div>

        <div className="bg-dark-800 border border-dark-700 rounded-xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-dark-400 text-sm">Devices Found</p>
              <p className="text-2xl font-bold text-white">
                {networkScanResults.length || 0}
              </p>
            </div>
            <Users className="w-8 h-8 text-primary-400" />
          </div>
        </div>

        <div className="bg-dark-800 border border-dark-700 rounded-xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-dark-400 text-sm">Security Threats</p>
              <p className="text-2xl font-bold text-white">
                {securityThreats.length || 0}
              </p>
            </div>
            <Shield className="w-8 h-8 text-warning-400" />
          </div>
        </div>

        <div className="bg-dark-800 border border-dark-700 rounded-xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-dark-400 text-sm">System Load</p>
              <p className="text-2xl font-bold text-white">
                {systemInfo.cpu_percent || 'N/A'}%
              </p>
            </div>
            <Activity className="w-8 h-8 text-success-400" />
          </div>
        </div>
      </motion.div>

      {/* Network Traffic Chart */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-lg font-semibold text-white">Network Traffic</h3>
          <div className="flex items-center space-x-2">
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-primary-400 rounded-full"></div>
              <span className="text-dark-400 text-sm">Incoming</span>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-success-400 rounded-full"></div>
              <span className="text-dark-400 text-sm">Outgoing</span>
            </div>
          </div>
        </div>
        <ResponsiveContainer width="100%" height={300}>
          <AreaChart data={networkTrafficData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="time" stroke="#9CA3AF" />
            <YAxis stroke="#9CA3AF" />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: '#1f2937', 
                border: '1px solid #374151',
                borderRadius: '8px'
              }}
            />
            <Area 
              type="monotone" 
              dataKey="incoming" 
              stackId="1" 
              stroke="#3b82f6" 
              fill="#3b82f6" 
              fillOpacity={0.3}
            />
            <Area 
              type="monotone" 
              dataKey="outgoing" 
              stackId="1" 
              stroke="#10b981" 
              fill="#10b981" 
              fillOpacity={0.3}
            />
          </AreaChart>
        </ResponsiveContainer>
      </motion.div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Threat Distribution */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-6">Threat Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={threatDistributionData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {threatDistributionData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: '#1f2937', 
                  border: '1px solid #374151',
                  borderRadius: '8px'
                }}
              />
            </PieChart>
          </ResponsiveContainer>
        </motion.div>

        {/* System Performance */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-6">System Performance</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={systemPerformanceData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis dataKey="metric" stroke="#9CA3AF" />
              <YAxis stroke="#9CA3AF" />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: '#1f2937', 
                  border: '1px solid #374151',
                  borderRadius: '8px'
                }}
              />
              <Bar dataKey="value" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </motion.div>
      </div>

      {/* Quick Actions */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-6">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <button
            onClick={handleNetworkScan}
            disabled={loading}
            className={`flex items-center justify-center space-x-3 p-4 rounded-lg transition-colors ${
              isScanning 
                ? 'bg-warning-600 hover:bg-warning-700 text-white' 
                : 'bg-primary-600 hover:bg-primary-700 text-white'
            } disabled:opacity-50`}
          >
            {isScanning ? (
              <>
                <Square className="w-5 h-5" />
                <span>Stop Scan</span>
              </>
            ) : (
              <>
                <Play className="w-5 h-5" />
                <span>Start Network Scan</span>
              </>
            )}
          </button>

          <button
            onClick={handleRefresh}
            disabled={loading}
            className="flex items-center justify-center space-x-3 p-4 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors disabled:opacity-50"
          >
            <RefreshCw className={`w-5 h-5 ${loading ? 'animate-spin' : ''}`} />
            <span>Refresh Data</span>
          </button>

          <button
            onClick={() => {
              const base = (window && window.__SHBK_API_BASE) || process.env.REACT_APP_API_BASE || 'http://127.0.0.1:5001';
              window.open(`${base}/api/health`, '_blank');
            }}
            className="flex items-center justify-center space-x-3 p-4 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors"
          >
            <Activity className="w-5 h-5" />
            <span>API Status</span>
          </button>
        </div>
      </motion.div>

      {/* Recent Activity */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-6">Recent Activity</h3>
        <div className="space-y-4">
          {securityThreats.length > 0 ? (
            securityThreats.slice(0, 5).map((threat, index) => (
              <div key={index} className="flex items-center space-x-4 p-3 bg-dark-700 rounded-lg">
                <AlertTriangle className="w-5 h-5 text-warning-400" />
                <div className="flex-1">
                  <p className="text-white font-medium">{threat.threat_type}</p>
                  <p className="text-dark-400 text-sm">{threat.description}</p>
                </div>
                <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                  threat.severity === 'high' ? 'bg-danger-900 text-danger-300' :
                  threat.severity === 'medium' ? 'bg-warning-900 text-warning-300' :
                  'bg-success-900 text-success-300'
                }`}>
                  {threat.severity}
                </span>
              </div>
            ))
          ) : (
            <div className="text-center text-dark-400 py-8">
              <CheckCircle className="w-16 h-16 mx-auto mb-4 text-success-400 opacity-50" />
              <p>No security threats detected</p>
              <p className="text-sm">Your network is secure!</p>
            </div>
          )}
        </div>
      </motion.div>
    </div>
  );
};

export default Dashboard;
