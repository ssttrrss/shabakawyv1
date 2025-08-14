import React, { createContext, useContext, useReducer, useEffect } from 'react';
import toast from 'react-hot-toast';

// Resolve API base dynamically at call time
const resolveApiBase = () => {
  if (typeof window !== 'undefined' && window.__SHBK_API_BASE) return window.__SHBK_API_BASE;
  if (process.env.REACT_APP_API_BASE) return process.env.REACT_APP_API_BASE;
  return '';
};

// Try to discover backend if base is not set
const discoverApiBaseIfNeeded = async () => {
  const current = resolveApiBase();
  if (current) return current;

  const host = (typeof window !== 'undefined' && window.location && window.location.hostname) || '127.0.0.1';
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
      if (typeof window !== 'undefined') window.__SHBK_API_BASE = base;
      return base;
    }
  }
  return '';
};

// Initial state
const initialState = {
  systemInfo: {},
  networkScanResults: [],
  discoveredDevices: [],
  routerStatus: 'disconnected',
  securityThreats: [],
  isScanning: false,
  isConnected: false,
  loading: false,
  error: null,
  // top-level UI state expected by components
  theme: 'dark',
  notifications: [],
  config: {
    theme: 'dark',
    autoRefresh: true,
    notifications: true
  }
};

// Action types
const actionTypes = {
  SET_LOADING: 'SET_LOADING',
  SET_ERROR: 'SET_ERROR',
  SET_SYSTEM_INFO: 'SET_SYSTEM_INFO',
  SET_NETWORK_SCAN_RESULTS: 'SET_NETWORK_SCAN_RESULTS',
  SET_ROUTER_STATUS: 'SET_ROUTER_STATUS',
  SET_SECURITY_THREATS: 'SET_SECURITY_THREATS',
  SET_SCANNING: 'SET_SCANNING',
  SET_CONNECTED: 'SET_CONNECTED',
  SET_CONFIG: 'SET_CONFIG',
  CLEAR_ERROR: 'CLEAR_ERROR'
};

// Reducer
const appReducer = (state, action) => {
  switch (action.type) {
    case actionTypes.SET_LOADING:
      return { ...state, loading: action.payload };
    case actionTypes.SET_ERROR:
      return { ...state, error: action.payload, loading: false };
    case actionTypes.SET_SYSTEM_INFO:
      return { ...state, systemInfo: action.payload };
    case actionTypes.SET_NETWORK_SCAN_RESULTS:
      return { ...state, networkScanResults: action.payload };
    case actionTypes.SET_ROUTER_STATUS:
      return { ...state, routerStatus: action.payload };
    case actionTypes.SET_SECURITY_THREATS:
      return { ...state, securityThreats: action.payload };
    case actionTypes.SET_SCANNING:
      return { ...state, isScanning: action.payload };
    case actionTypes.SET_CONNECTED:
      return { ...state, isConnected: action.payload };
    case actionTypes.SET_CONFIG: {
      const nextConfig = { ...state.config, ...action.payload };
      // Project commonly used fields to top-level for component compatibility
      const projected = { ...state };
      if (Object.prototype.hasOwnProperty.call(action.payload, 'theme')) {
        projected.theme = action.payload.theme;
      }
      return { ...projected, config: nextConfig };
    }
    case actionTypes.CLEAR_ERROR:
      return { ...state, error: null };
    default:
      return state;
  }
};

// API functions
const api = {
  async request(endpoint, options = {}) {
    try {
      let base = resolveApiBase();
      if (!base) {
        base = await discoverApiBaseIfNeeded();
      }
      const url = `${base}${endpoint}`;
      // eslint-disable-next-line no-console
      console.log('API request:', url);
      const response = await fetch(url, {
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
        },
        ...options,
      });

      if (!response.ok) {
        let detail = '';
        try { detail = await response.text(); } catch (e) {}
        throw new Error(`HTTP ${response.status} ${response.statusText} ${detail}`.trim());
      }

      return await response.json();
    } catch (error) {
      console.error(`API request failed for ${endpoint}:`, error);
      throw error;
    }
  },

  // System info
  async getSystemInfo() {
    return this.request('/api/system/info');
  },

  // Network scanning
  async startNetworkScan(scanType = 'quick') {
    return this.request('/api/network/scan', {
      method: 'POST',
      body: JSON.stringify({ scan_type: scanType }),
    });
  },

  async stopNetworkScan() {
    return this.request('/api/network/scan/stop', {
      method: 'POST',
    });
  },

  async getNetworkDevices() {
    return this.request('/api/network/devices');
  },

  // Router control
  async connectToRouter(routerConfig) {
    return this.request('/api/router/connect', {
      method: 'POST',
      body: JSON.stringify(routerConfig),
    });
  },

  async getRouterDevices() {
    return this.request('/api/router/devices');
  },

  // Security
  async startSecurityScan(scanType = 'threat') {
    return this.request('/api/security/scan', {
      method: 'POST',
      body: JSON.stringify({ scan_type: scanType }),
    });
  },

  async getSecurityThreats() {
    return this.request('/api/security/threats');
  },

  // Health check
  async healthCheck() {
    return this.request('/api/health');
  }
};

// Context
const AppContext = createContext();

// Provider component
export const AppProvider = ({ children }) => {
  const [state, dispatch] = useReducer(appReducer, initialState);

  // Actions
  const actions = {
    setLoading: (loading) => dispatch({ type: actionTypes.SET_LOADING, payload: loading }),
    setError: (error) => dispatch({ type: actionTypes.SET_ERROR, payload: error }),
    clearError: () => dispatch({ type: actionTypes.CLEAR_ERROR }),
    setSystemInfo: (info) => dispatch({ type: actionTypes.SET_SYSTEM_INFO, payload: info }),
    setNetworkScanResults: (results) => dispatch({ type: actionTypes.SET_NETWORK_SCAN_RESULTS, payload: results }),
    setRouterStatus: (status) => dispatch({ type: actionTypes.SET_ROUTER_STATUS, payload: status }),
    setSecurityThreats: (threats) => dispatch({ type: actionTypes.SET_SECURITY_THREATS, payload: threats }),
    setScanning: (scanning) => dispatch({ type: actionTypes.SET_SCANNING, payload: scanning }),
    setConnected: (connected) => dispatch({ type: actionTypes.SET_CONNECTED, payload: connected }),
    setConfig: (config) => dispatch({ type: actionTypes.SET_CONFIG, payload: config }),

    // Network scanning actions
    async startNetworkScan(scanType = 'quick') {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const result = await api.startNetworkScan(scanType);
        actions.setScanning(true);
        
        toast.success('Network scan started successfully');
        return result;
      } catch (error) {
        const errorMessage = `Failed to start network scan: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    async stopNetworkScan() {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const result = await api.stopNetworkScan();
        actions.setScanning(false);
        
        toast.success('Network scan stopped');
        return result;
      } catch (error) {
        const errorMessage = `Failed to stop network scan: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    async refreshNetworkDevices() {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const resp = await api.getNetworkDevices();
        const devices = Array.isArray(resp?.devices) ? resp.devices : [];
        actions.setNetworkScanResults(devices);
        // keep discoveredDevices in sync for components relying on it
        dispatch({ type: actionTypes.SET_NETWORK_SCAN_RESULTS, payload: devices });
        // also write to discoveredDevices explicitly
        state.discoveredDevices = devices;
        
        return devices;
      } catch (error) {
        const errorMessage = `Failed to refresh network devices: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    // Router control actions
    async connectToRouter(routerConfig) {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const result = await api.connectToRouter(routerConfig);
        actions.setConnected(true);
        actions.setRouterStatus('connected');
        
        toast.success('Successfully connected to router');
        return result;
      } catch (error) {
        const errorMessage = `Failed to connect to router: ${error.message}`;
        actions.setError(errorMessage);
        actions.setConnected(false);
        actions.setRouterStatus('disconnected');
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    async refreshRouterDevices() {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const devices = await api.getRouterDevices();
        return devices;
      } catch (error) {
        const errorMessage = `Failed to refresh router devices: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    // Security actions
    async startSecurityScan(scanType = 'threat') {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const result = await api.startSecurityScan(scanType);
        
        toast.success('Security scan started successfully');
        return result;
      } catch (error) {
        const errorMessage = `Failed to start security scan: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    async refreshSecurityThreats() {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const threats = await api.getSecurityThreats();
        actions.setSecurityThreats(threats);
        
        return threats;
      } catch (error) {
        const errorMessage = `Failed to refresh security threats: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    // System actions
    async refreshSystemInfo() {
      try {
        actions.setLoading(true);
        actions.clearError();
        
        const info = await api.getSystemInfo();
        actions.setSystemInfo(info);
        
        return info;
      } catch (error) {
        const errorMessage = `Failed to refresh system info: ${error.message}`;
        actions.setError(errorMessage);
        toast.error(errorMessage);
        throw error;
      } finally {
        actions.setLoading(false);
      }
    },

    // Configuration actions
    updateConfig(newConfig) {
      actions.setConfig(newConfig);
      toast.success('Configuration updated');
    },

    setTheme(newTheme) {
      actions.setConfig({ theme: newTheme });
    }
  };

  // Initialize data on mount
  useEffect(() => {
    const initializeApp = async () => {
      try {
        // Check backend health
        await api.healthCheck();
        
        // Load initial data
        await Promise.all([
          actions.refreshSystemInfo(),
          actions.refreshNetworkDevices(),
          actions.refreshSecurityThreats()
        ]);
        
        toast.success('Shabakawy Enhanced loaded successfully');
      } catch (error) {
        console.error('Failed to initialize app:', error);
        toast.error('Failed to connect to backend server');
      }
    };

    initializeApp();
  }, []);

  // Auto-refresh data
  useEffect(() => {
    if (!state.config.autoRefresh) return;

    const interval = setInterval(() => {
      if (!state.loading) {
        actions.refreshSystemInfo();
        actions.refreshNetworkDevices();
        actions.refreshSecurityThreats();
      }
    }, 30000); // Refresh every 30 seconds

    return () => clearInterval(interval);
  }, [state.config.autoRefresh, state.loading]);

  const contextValue = {
    state,        // provide full state object for components expecting state.*
    actions,      // provide actions object for components expecting actions.*
    ...state,     // also expose flattened state keys
    ...actions,   // and flattened action methods
  };

  return (
    <AppContext.Provider value={contextValue}>
      {children}
    </AppContext.Provider>
  );
};

// Hook to use the context
export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within an AppProvider');
  }
  return context;
};
