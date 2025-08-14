import React from 'react';
import { motion } from 'framer-motion';
import { Settings as SettingsIcon, Save, RefreshCw } from 'lucide-react';

const Settings = () => {
  return (
    <div className="p-6 space-y-6">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex items-center justify-between"
      >
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Settings</h1>
          <p className="text-dark-400">
            Configure application preferences and settings
          </p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="bg-dark-800 border border-dark-700 rounded-xl p-6"
        >
          <h3 className="text-lg font-semibold text-white mb-4">General Settings</h3>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-dark-300 mb-2">
                Theme
              </label>
              <select className="w-full p-2 bg-dark-700 border border-dark-600 rounded-lg text-white">
                <option value="dark">Dark</option>
                <option value="light">Light</option>
                <option value="cyber">Cyber</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-dark-300 mb-2">
                Auto Refresh
              </label>
              <input type="checkbox" className="mr-2" defaultChecked />
              <span className="text-white">Enable automatic updates</span>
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
            <button className="w-full p-3 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors flex items-center justify-center space-x-2">
              <Save className="w-4 h-4" />
              <span>Save Settings</span>
            </button>
            <button className="w-full p-3 bg-dark-700 hover:bg-dark-600 text-white rounded-lg transition-colors flex items-center justify-center space-x-2">
              <RefreshCw className="w-4 h-4" />
              <span>Reset to Default</span>
            </button>
          </div>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-dark-800 border border-dark-700 rounded-xl p-6"
      >
        <h3 className="text-lg font-semibold text-white mb-4">Advanced Settings</h3>
        <div className="text-center text-dark-400 py-8">
          <SettingsIcon className="w-16 h-16 mx-auto mb-4 opacity-50" />
          <p>Advanced configuration options coming soon</p>
        </div>
      </motion.div>
    </div>
  );
};

export default Settings;
