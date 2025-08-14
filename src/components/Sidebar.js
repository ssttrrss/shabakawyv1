import React from 'react';
import { NavLink } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  LayoutDashboard, 
  Network, 
  Router, 
  Shield, 
  Settings, 
  X,
  Activity,
  Users,
  BarChart3,
  Zap
} from 'lucide-react';
import { useApp } from '../context/AppContext';

const Sidebar = ({ onClose }) => {
  const { state, actions } = useApp();

  const menuItems = [
    {
      path: '/',
      icon: LayoutDashboard,
      label: 'Dashboard',
      description: 'Overview & Analytics'
    },
    {
      path: '/network',
      icon: Network,
      label: 'Network Scanner',
      description: 'Device Discovery & Monitoring'
    },
    {
      path: '/router',
      icon: Router,
      label: 'Router Control',
      description: 'Device Management & Settings'
    },
    {
      path: '/security',
      icon: Shield,
      label: 'Security Analysis',
      description: 'Threat Detection & Response'
    },
    {
      path: '/settings',
      icon: Settings,
      label: 'Settings',
      description: 'Configuration & Preferences'
    }
  ];

  const quickStats = [
    {
      label: 'Devices Online',
      value: state.discoveredDevices.length,
      icon: Users,
      color: 'text-success-400'
    },
    {
      label: 'Active Threats',
      value: state.securityThreats.length,
      icon: Shield,
      color: 'text-warning-400'
    },
    {
      label: 'Network Status',
      value: state.isScanning ? 'Scanning' : 'Idle',
      icon: Activity,
      color: state.isScanning ? 'text-primary-400' : 'text-dark-400'
    }
  ];

  return (
    <div className="h-full flex flex-col bg-dark-800 border-r border-dark-700">
      {/* Header */}
      <div className="p-6 border-b border-dark-700">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 bg-gradient-to-br from-primary-500 to-primary-600 rounded-lg flex items-center justify-center">
              <Shield className="w-6 h-6 text-white" />
            </div>
            <div>
              <h2 className="text-lg font-bold text-white">Shabakawy</h2>
              <p className="text-xs text-dark-400">Enhanced v3.0.0</p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-2 text-dark-400 hover:text-white hover:bg-dark-700 rounded-lg transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
        
        {/* Arabic Text */}
        <div className="text-center py-2 bg-dark-700 rounded-lg">
          <p className="text-sm text-primary-300 font-medium">
            شبكتك في الحفظ والصون
          </p>
          <p className="text-xs text-dark-400 mt-1">
            Your Network in Safety and Protection
          </p>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="px-4 py-3">
        <h3 className="text-xs font-semibold text-dark-400 uppercase tracking-wider mb-3">
          Quick Stats
        </h3>
        <div className="space-y-2">
          {quickStats.map((stat, index) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.1 }}
              className="flex items-center justify-between p-3 bg-dark-700 rounded-lg hover:bg-dark-600 transition-colors"
            >
              <div className="flex items-center space-x-3">
                <stat.icon className={`w-4 h-4 ${stat.color}`} />
                <span className="text-sm text-dark-300">{stat.label}</span>
              </div>
              <span className="text-sm font-medium text-white">{stat.value}</span>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Navigation Menu */}
      <nav className="flex-1 px-4 py-3">
        <h3 className="text-xs font-semibold text-dark-400 uppercase tracking-wider mb-3">
          Navigation
        </h3>
        <ul className="space-y-1">
          {menuItems.map((item, index) => (
            <motion.li
              key={item.path}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.1 + 0.3 }}
            >
              <NavLink
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center space-x-3 px-3 py-3 rounded-lg transition-all duration-200 group ${
                    isActive
                      ? 'bg-primary-600 text-white shadow-lg'
                      : 'text-dark-300 hover:text-white hover:bg-dark-700'
                  }`
                }
                onClick={onClose}
              >
                <item.icon className="w-5 h-5" />
                <div className="flex-1">
                  <span className="font-medium">{item.label}</span>
                  <p className="text-xs text-dark-400 group-hover:text-dark-300 transition-colors">
                    {item.description}
                  </p>
                </div>
              </NavLink>
            </motion.li>
          ))}
        </ul>
      </nav>

      {/* Footer */}
      <div className="p-4 border-t border-dark-700">
        <div className="text-center">
          <div className="flex items-center justify-center space-x-2 mb-2">
            <Zap className="w-4 h-4 text-primary-400" />
            <span className="text-sm text-dark-400">Powered by</span>
          </div>
          <div className="flex items-center justify-center space-x-2">
            <BarChart3 className="w-4 h-4 text-success-400" />
            <span className="text-xs text-dark-500">Advanced Analytics</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Sidebar;
