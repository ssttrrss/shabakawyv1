# 🚀 Shabakawy Enhanced v3.0.0

**شبكتك في الحفظ والصون - Your Network in Safety and Protection**

[![Version](https://img.shields.io/badge/version-3.0.0-blue.svg)](https://github.com/ssttrrss/shabakawyv1)
[![Python](https://img.shields.io/badge/python-3.8+-green.svg)](https://python.org)
[![Node.js](https://img.shields.io/badge/node.js-16+-orange.svg)](https://nodejs.org)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey.svg)](https://github.com/ssttrrss/shabakawyv1)

## 🌟 Overview

**Shabakawy Enhanced** is a professional, modern network security monitoring and router control application that combines the power of native Python tools with a beautiful, responsive web interface. Built with cutting-edge technologies, it provides enterprise-grade network security in an intuitive, user-friendly package.

### ✨ Key Features

- 🔒 **Advanced Network Security**: DDoS detection, MITM prevention, MAC spoofing detection
- 🌐 **Modern Web Dashboard**: React-based interface with real-time updates and interactive charts
- 🖥️ **Hybrid Deployment**: Web interface + native backend for optimal performance
- 🔍 **Network Discovery**: Automatic device detection and monitoring
- 🛡️ **Router Management**: Secure router control and device management
- 📊 **Real-time Analytics**: Live network traffic visualization and threat analysis
- 🌍 **Cross-Platform**: Works seamlessly on Linux, Windows, and macOS
- ⚡ **High Performance**: Optimized for speed and minimal resource usage

## 🏗️ Architecture

### Hybrid Deployment Model

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Interface │    │  Native Backend │    │ Desktop Wrapper │
│   (React/Port 3000) │    │ (Python/Port 5000) │    │ (Electron)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │  Core Security  │
                    │     Engine      │
                    └─────────────────┘
```

### Technology Stack

- **Frontend**: React 18, Tailwind CSS, Framer Motion, Recharts
- **Backend**: Python Flask, Flask-SocketIO, Scapy, psutil
- **Desktop**: Electron for cross-platform desktop experience
- **Security**: Advanced packet analysis, threat detection, router automation
- **Database**: JSON-based configuration with real-time logging

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** with pip
- **Node.js 16+** with npm
- **Linux/Windows/macOS** (cross-platform support)

### Installation

#### 🐧 Linux & macOS

```bash
# Clone the repository
git clone https://github.com/ssttrrss/shabakawyv1.git
cd shabakawyv1

# Make installation script executable
chmod +x install_enhanced.sh

# Run installation
./install_enhanced.sh
```

#### 🪟 Windows

```cmd
# Clone the repository
git clone https://github.com/ssttrrss/shabakawyv1.git
cd shabakawyv1

# Run installation script
install_enhanced.bat
```

### 🎯 Running the Application

#### Development Mode (Web Interface)
```bash
# Linux/macOS
./run_enhanced_dev.sh

# Windows
run_enhanced_dev.bat
```

Then open [http://localhost:3000](http://localhost:3000) in your browser.

#### Production Mode (Desktop App)
```bash
# Linux/macOS
./run_enhanced.sh

# Windows
run_enhanced.bat
```

## 🎨 Features & Capabilities

### 🔍 Network Scanner
- **Device Discovery**: Automatic network device detection
- **Port Scanning**: Comprehensive port analysis
- **Traffic Monitoring**: Real-time packet capture and analysis
- **Device Profiling**: MAC address, vendor, and connection history

### 🛡️ Security Analysis
- **Threat Detection**: DDoS, MITM, MAC spoofing, and anomaly detection
- **Packet Analysis**: Deep packet inspection and filtering
- **Real-time Alerts**: Instant notification of security threats
- **Automated Response**: Configurable threat mitigation

### 🌐 Router Control
- **Multi-Brand Support**: TP-Link, Netgear, ASUS, Linksys, D-Link, and more
- **Device Management**: Connected device monitoring and control
- **Security Settings**: Firewall configuration and access control
- **Traffic Shaping**: Bandwidth management and QoS

### 📊 Dashboard & Analytics
- **Real-time Monitoring**: Live network status and metrics
- **Interactive Charts**: Traffic visualization with Recharts
- **Performance Metrics**: CPU, memory, and network usage
- **Historical Data**: Logging and trend analysis

## 🔧 Configuration

### Application Settings
```json
{
  "network": {
    "scan_interval": 30,
    "auto_scan": true,
    "max_devices": 100
  },
  "security": {
    "ddos_threshold": 1000,
    "mitm_detection": true,
    "auto_block": true
  },
  "router": {
    "default_gateway": "192.168.1.1",
    "auto_connect": false
  }
}
```

### Configuration Location
- **Linux/macOS**: `~/.shabakawy/shabakawy.conf`
- **Windows**: `%USERPROFILE%\.shabakawy\shabakawy.conf`

## 🧪 Testing & Validation

### Run Comprehensive Tests
```bash
python test_comprehensive.py
```

### Test Coverage
- ✅ File structure validation
- ✅ Dependency verification
- ✅ Build process testing
- ✅ Backend API testing
- ✅ Frontend functionality testing
- ✅ Interactive elements testing
- ✅ Cross-platform compatibility
- ✅ Performance benchmarking

## 📁 Project Structure

```
shabakawy-enhanced/
├── 📄 README.md                    # This file
├── 📄 package.json                 # Node.js configuration
├── 📄 requirements_enhanced.txt    # Python dependencies
├── 📄 install_enhanced.sh          # Linux/macOS installer
├── 📄 install_enhanced.bat         # Windows installer
├── 📄 run_enhanced.sh              # Production launcher
├── 📄 run_enhanced_dev.sh          # Development launcher
├── 📁 src/                         # Source code
│   ├── 📄 backend_server.py        # Flask API server
│   ├── 📄 config_manager.py        # Configuration management
│   ├── 📄 network.py               # Network security engine
│   ├── 📄 router.py                # Router control engine
│   ├── 📄 utils.py                 # Utility functions
│   ├── 📄 App.js                   # Main React component
│   ├── 📄 index.js                 # React entry point
│   ├── 📄 index.css                # Main stylesheet
│   ├── 📁 context/                 # React context
│   ├── 📁 hooks/                   # React hooks
│   ├── 📁 components/              # React components
│   └── 📁 pages/                   # Application pages
├── 📁 electron/                    # Desktop application
├── 📁 public/                      # Static assets
├── 📁 build/                       # Production build
└── 📁 venv/                        # Python virtual environment
```

## 🌍 Cross-Platform Support

### Linux
- **Full native support** with system integration
- **Advanced networking tools** (nmap, tcpdump, iptables)
- **System service integration** (systemd, logrotate)
- **Firewall configuration** (ufw, firewalld)

### Windows
- **Native Windows security tools** integration
- **Windows Firewall** configuration
- **PowerShell** script support
- **Windows Defender** compatibility

### macOS
- **Native macOS application** support
- **macOS security features** integration
- **Homebrew** package management
- **macOS firewall** configuration

## 🔌 API Endpoints

### Core Endpoints
- `GET /api/health` - Health check
- `GET /api/system/info` - System information
- `GET /api/network/interfaces` - Network interfaces

### Network Management
- `POST /api/network/scan` - Start network scan
- `GET /api/network/devices` - Discovered devices
- `POST /api/network/stop` - Stop network scan

### Router Control
- `POST /api/router/connect` - Connect to router
- `GET /api/router/devices` - Router devices
- `POST /api/router/block` - Block device

### Security
- `GET /api/security/threats` - Security threats
- `POST /api/security/scan` - Security scan
- `POST /api/security/block` - Block threat

## 🚀 Performance & Optimization

### Backend Optimization
- **Asynchronous processing** for network operations
- **Background monitoring threads** for continuous surveillance
- **Efficient packet processing** with Scapy
- **Memory management** with psutil

### Frontend Optimization
- **React optimization** with proper component structure
- **Tailwind CSS** for minimal CSS bundle size
- **Lazy loading** for better performance
- **Real-time updates** with Socket.IO

## 🔒 Security Features

### Network Security
- **DDoS Protection**: Automatic detection and mitigation
- **MITM Prevention**: Man-in-the-middle attack detection
- **MAC Spoofing Detection**: Address spoofing prevention
- **Packet Filtering**: Advanced packet analysis and filtering

### Application Security
- **CORS Protection**: Cross-origin resource sharing security
- **Input Validation**: Comprehensive input sanitization
- **Rate Limiting**: API endpoint protection
- **Secure Configuration**: Encrypted configuration storage

## 📊 Monitoring & Logging

### Real-time Monitoring
- **Network traffic** analysis and visualization
- **System performance** metrics and alerts
- **Security events** logging and notification
- **Device activity** tracking and reporting

### Logging System
- **Structured logging** with JSON format
- **Log rotation** and archival
- **Multiple log levels** (DEBUG, INFO, WARNING, ERROR)
- **Centralized log management**

## 🛠️ Development

### Prerequisites
```bash
# Python dependencies
pip install -r requirements_enhanced.txt

# Node.js dependencies
npm install
```

### Development Commands
```bash
# Start development servers
npm run dev

# Build for production
npm run build

# Run tests
npm test

# Start Electron app
npm run electron
```

### Code Quality
- **ESLint** for JavaScript/React code quality
- **Black** for Python code formatting
- **Flake8** for Python linting
- **TypeScript** support (optional)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Code Standards
- Follow existing code style and conventions
- Add comprehensive tests for new features
- Update documentation for API changes
- Ensure cross-platform compatibility

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Original Shabakawy Project**: Foundation and inspiration
- **React Community**: Modern frontend framework
- **Python Security Tools**: Network analysis capabilities
- **Open Source Contributors**: Community support and feedback

## 📞 Support & Community

- **GitHub Issues**: [Report bugs and request features](https://github.com/ssttrrss/shabakawyv1/issues)
- **Discussions**: [Join community discussions](https://github.com/ssttrrss/shabakawyv1/discussions)
- **Documentation**: [Comprehensive documentation](https://github.com/ssttrrss/shabakawyv1/wiki)
- **Security**: [Report security vulnerabilities](mailto:security@shabakawy.com)

## 🎯 Roadmap

### v3.1.0 (Q2 2024)
- [ ] Mobile application support
- [ ] Advanced threat intelligence
- [ ] Machine learning integration
- [ ] Cloud-based monitoring

### v3.2.0 (Q3 2024)
- [ ] Multi-tenant support
- [ ] Advanced analytics dashboard
- [ ] Plugin system
- [ ] Enterprise features

### v4.0.0 (Q4 2024)
- [ ] Complete UI/UX overhaul
- [ ] Advanced security features
- [ ] Performance optimization
- [ ] Extended platform support

---

**شبكتك في الحفظ والصون - Your Network in Safety and Protection**

Built with ❤️ by the Shabakawy Team 