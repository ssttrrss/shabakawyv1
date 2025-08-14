const { contextBridge, ipcRenderer } = require('electron');

// Expose protected methods that allow the renderer process to use
// the ipcRenderer without exposing the entire object
contextBridge.exposeInMainWorld('electronAPI', {
  // System information
  getSystemInfo: () => ipcRenderer.invoke('get-system-info'),
  getNetworkInterfaces: () => ipcRenderer.invoke('get-network-interfaces'),
  
  // Network operations
  startNetworkScan: (options) => ipcRenderer.invoke('start-network-scan', options),
  stopNetworkScan: () => ipcRenderer.invoke('stop-network-scan'),
  getScanResults: () => ipcRenderer.invoke('get-scan-results'),
  
  // Router operations
  connectToRouter: (config) => ipcRenderer.invoke('connect-to-router', config),
  getRouterInfo: () => ipcRenderer.invoke('get-router-info'),
  getConnectedDevices: () => ipcRenderer.invoke('get-connected-devices'),
  
  // Security operations
  startSecurityAnalysis: (options) => ipcRenderer.invoke('start-security-analysis', options),
  getSecurityAlerts: () => ipcRenderer.invoke('get-security-alerts'),
  getThreatReport: () => ipcRenderer.invoke('get-threat-report'),
  
  // Configuration
  loadConfiguration: () => ipcRenderer.invoke('load-configuration'),
  saveConfiguration: (config) => ipcRenderer.invoke('save-configuration', config),
  
  // Menu actions
  onMenuAction: (callback) => ipcRenderer.on('menu-action', callback),
  
  // File operations
  openFileDialog: (options) => ipcRenderer.invoke('open-file-dialog', options),
  saveFileDialog: (options) => ipcRenderer.invoke('save-file-dialog', options),
  
  // Notifications
  showNotification: (options) => ipcRenderer.invoke('show-notification', options),
  
  // Logging
  logMessage: (level, message) => ipcRenderer.invoke('log-message', level, message),
  
  // Remove listeners
  removeAllListeners: (channel) => ipcRenderer.removeAllListeners(channel)
});

// Handle window events
window.addEventListener('DOMContentLoaded', () => {
  // Notify that the renderer is ready
  ipcRenderer.send('renderer-ready');
});

// Handle beforeunload to clean up
window.addEventListener('beforeunload', () => {
  ipcRenderer.removeAllListeners('menu-action');
});
