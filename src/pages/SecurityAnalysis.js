import React from 'react';
import { motion } from 'framer-motion';
import { Shield, AlertTriangle, CheckCircle, Activity } from 'lucide-react';

const SecurityAnalysis = () => {
  return (
    <div className="p-6 space-y-6">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex items-center justify-between"
      >
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Security Analysis</h1>
          <p className="text-dark-400">
            Monitor and analyze security threats
          </p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Security Status</h3>
          <div className="space-y-4">
            <div className="flex items-center space-x-3">
              <Shield className="w-5 h-5 text-success-400" />
              <span className="text-white">Status: Secure</span>
            </div>
            <div className="flex items-center space-x-3">
              <AlertTriangle className="w-5 h-5 text-warning-400" />
              <span className="text-white">Threats: 0</span>
            </div>
            <div className="flex items-center space-x-3">
              <Activity className="w-5 h-5 text-primary-400" />
              <span className="text-white">Monitoring: Active</span>
            </div>
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Quick Actions</h3>
          <div className="space-y-3">
            <button className="w-full p-3 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors">
              Start Security Scan
            </button>
            <button className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors">
              View Threats
            </button>
            <button className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors">
              Security Report
            </button>
          </div>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-4">Security Threats</h3>
        <div className="text-center text-dark-400 py-8">
          <CheckCircle className="w-16 h-16 mx-auto mb-4 text-success-400" />
          <p>No security threats detected</p>
        </div>
      </motion.div>
    </div>
  );
};

export default SecurityAnalysis;
