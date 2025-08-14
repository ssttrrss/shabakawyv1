import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { 
  Menu, 
  Bell, 
  Search, 
  User, 
  Settings as SettingsIcon,
  Moon,
  Sun,
  Wifi,
  Shield,
  Activity
} from 'lucide-react';
import { useApp } from '../context/AppContext';

const Header = ({ onMenuClick, sidebarOpen }) => {
  const { state, actions } = useApp();
  const [showNotifications, setShowNotifications] = useState(false);
  const [showUserMenu, setShowUserMenu] = useState(false);

  const toggleTheme = () => {
    const newTheme = state.theme === 'dark' ? 'light' : 'dark';
    actions.setTheme(newTheme);
  };

  const getStatusColor = () => {
    if (state.isScanning) return 'text-primary-400';
    if (state.securityThreats.length > 0) return 'text-warning-400';
    return 'text-success-400';
  };

  const getStatusText = () => {
    if (state.isScanning) return 'Scanning Active';
    if (state.securityThreats.length > 0) return `${state.securityThreats.length} Threats Detected`;
    return 'All Systems Secure';
  };

  return (
    <header className="bg-dark-800 border-b border-dark-700 px-6 py-4">
      <div className="flex items-center justify-between">
        {/* Left Section */}
        <div className="flex items-center space-x-4">
          <button
            onClick={onMenuClick}
            className="p-2 text-dark-400 hover:text-white hover:bg-dark-700 rounded-lg transition-colors"
          >
            <Menu className="w-5 h-5" />
          </button>
          
          {/* Breadcrumb */}
          <div className="hidden md:flex items-center space-x-2 text-dark-400">
            <span className="text-sm">Shabakawy</span>
            <span>/</span>
            <span className="text-white">Enhanced</span>
          </div>
        </div>

        {/* Center Section - Search */}
        <div className="flex-1 max-w-md mx-8">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-dark-400" />
            <input
              type="text"
              placeholder="Search devices, threats, or settings..."
              className="w-full pl-10 pr-4 py-2 bg-dark-700 border border-dark-600 rounded-lg text-white placeholder-dark-400 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
        </div>

        {/* Right Section */}
        <div className="flex items-center space-x-3">
          {/* Network Status */}
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            className="hidden lg:flex items-center space-x-2 px-3 py-2 bg-dark-700 rounded-lg"
          >
            <div className={`w-2 h-2 rounded-full ${getStatusColor()} animate-pulse`} />
            <span className="text-sm text-dark-300">{getStatusText()}</span>
          </motion.div>

          {/* Theme Toggle */}
          <button
            onClick={toggleTheme}
            className="p-2 text-dark-400 hover:text-white hover:bg-dark-700 rounded-lg transition-colors"
            title={`Switch to ${state.theme === 'dark' ? 'light' : 'dark'} theme`}
          >
            {state.theme === 'dark' ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
          </button>

          {/* Notifications */}
          <div className="relative">
            <button
              onClick={() => setShowNotifications(!showNotifications)}
              className="p-2 text-dark-400 hover:text-white hover:bg-dark-700 rounded-lg transition-colors relative"
            >
              <Bell className="w-5 h-5" />
              {state.notifications.length > 0 && (
                <span className="absolute -top-1 -right-1 w-5 h-5 bg-danger-500 text-white text-xs rounded-full flex items-center justify-center">
                  {state.notifications.length}
                </span>
              )}
            </button>

            {/* Notifications Dropdown */}
            {showNotifications && (
              <motion.div
                initial={{ opacity: 0, y: -10, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: -10, scale: 0.95 }}
                className="absolute right-0 mt-2 w-80 bg-dark-700 border border-dark-600 rounded-lg shadow-xl z-50"
              >
                <div className="p-4 border-b border-dark-600">
                  <h3 className="text-lg font-semibold text-white">Notifications</h3>
                  <p className="text-sm text-dark-400">{state.notifications.length} unread</p>
                </div>
                <div className="max-h-64 overflow-y-auto">
                  {state.notifications.length > 0 ? (
                    state.notifications.map((notification) => (
                      <div key={notification.id} className="p-4 border-b border-dark-600 hover:bg-dark-600 transition-colors">
                        <div className="flex items-start space-x-3">
                          <div className="w-2 h-2 rounded-full bg-primary-500 mt-2 flex-shrink-0" />
                          <div className="flex-1">
                            <p className="text-sm text-white font-medium">{notification.title}</p>
                            <p className="text-xs text-dark-400 mt-1">{notification.message}</p>
                            <p className="text-xs text-dark-500 mt-2">{notification.timestamp}</p>
                          </div>
                        </div>
                      </div>
                    ))
                  ) : (
                    <div className="p-4 text-center text-dark-400">
                      <Bell className="w-8 h-8 mx-auto mb-2 opacity-50" />
                      <p>No notifications</p>
                    </div>
                  )}
                </div>
              </motion.div>
            )}
          </div>

          {/* User Menu */}
          <div className="relative">
            <button
              onClick={() => setShowUserMenu(!showUserMenu)}
              className="flex items-center space-x-2 p-2 text-dark-400 hover:text-white hover:bg-dark-700 rounded-lg transition-colors"
            >
              <div className="w-8 h-8 bg-gradient-to-br from-primary-500 to-primary-600 rounded-full flex items-center justify-center">
                <User className="w-4 h-4 text-white" />
              </div>
              <span className="hidden md:block text-sm font-medium">Admin</span>
            </button>

            {/* User Dropdown */}
            {showUserMenu && (
              <motion.div
                initial={{ opacity: 0, y: -10, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: -10, scale: 0.95 }}
                className="absolute right-0 mt-2 w-48 bg-dark-700 border border-dark-600 rounded-lg shadow-xl z-50"
              >
                <div className="p-2">
                  <button className="w-full flex items-center space-x-3 px-3 py-2 text-left text-dark-300 hover:text-white hover:bg-dark-600 rounded-lg transition-colors">
                    <User className="w-4 h-4" />
                    <span>Profile</span>
                  </button>
                  <button className="w-full flex items-center space-x-3 px-3 py-2 text-left text-dark-300 hover:text-white hover:bg-dark-600 rounded-lg transition-colors">
                    <SettingsIcon className="w-4 h-4" />
                    <span>Settings</span>
                  </button>
                  <div className="border-t border-dark-600 my-2" />
                  <button className="w-full flex items-center space-x-3 px-3 py-2 text-left text-dark-300 hover:text-white hover:bg-dark-600 rounded-lg transition-colors">
                    <Shield className="w-4 h-4" />
                    <span>Security</span>
                  </button>
                </div>
              </motion.div>
            )}
          </div>
        </div>
      </div>

      {/* Status Bar */}
      <div className="mt-4 flex items-center justify-between text-sm">
        <div className="flex items-center space-x-6">
          <div className="flex items-center space-x-2">
            <Wifi className="w-4 h-4 text-success-400" />
            <span className="text-dark-300">Network: Active</span>
          </div>
          <div className="flex items-center space-x-2">
            <Shield className="w-4 h-4 text-success-400" />
            <span className="text-dark-300">Security: Enabled</span>
          </div>
          <div className="flex items-center space-x-2">
            <Activity className="w-4 h-4 text-primary-400" />
            <span className="text-dark-300">Monitoring: Real-time</span>
          </div>
        </div>
        
        <div className="text-dark-400">
          <span>Last updated: {new Date().toLocaleTimeString()}</span>
        </div>
      </div>
    </header>
  );
};

export default Header;
