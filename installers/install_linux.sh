#!/bin/bash

# Shabakawy Enhanced Linux Installer
# Automated installation script with comprehensive error handling

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color
BOLD='\033[1m'
UNDERLINE='\033[4m'

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "\n${PURPLE}${BOLD}${UNDERLINE}$1${NC}"
}

print_step() {
    echo -e "\n${CYAN}${BOLD}Step $1:${NC} $2"
}

# Function to detect Linux distribution
detect_distro() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        DISTRO=$ID
        VERSION=$VERSION_ID
        PRETTY_NAME=$PRETTY_NAME
    elif [ -f /etc/redhat-release ]; then
        DISTRO="rhel"
        VERSION=$(cat /etc/redhat-release | sed 's/.*release \([0-9.]*\).*/\1/')
        PRETTY_NAME="Red Hat Enterprise Linux"
    elif [ -f /etc/debian_version ]; then
        DISTRO="debian"
        VERSION=$(cat /etc/debian_version)
        PRETTY_NAME="Debian"
    else
        DISTRO="unknown"
        VERSION="unknown"
        PRETTY_NAME="Unknown Distribution"
    fi
    
    print_status "Detected distribution: $PRETTY_NAME ($DISTRO $VERSION)"
}

# Function to check if running as root
check_root() {
    if [ "$EUID" -ne 0 ]; then
        print_error "This script must be run as root (use sudo)"
        print_status "Run: sudo $0"
        exit 1
    fi
}

# Function to check system requirements
check_system_requirements() {
    print_step "1" "Checking system requirements..."
    
    # Check memory
    MEMORY_KB=$(grep MemTotal /proc/meminfo | awk '{print $2}')
    MEMORY_GB=$((MEMORY_KB / 1024 / 1024))
    
    if [ $MEMORY_GB -lt 4 ]; then
        print_warning "Recommended: 4GB RAM minimum. Current: ${MEMORY_GB}GB"
    else
        print_success "Memory: ${MEMORY_GB}GB (✓ Sufficient)"
    fi
    
    # Check disk space
    DISK_SPACE=$(df / | tail -1 | awk '{print $4}')
    DISK_SPACE_GB=$((DISK_SPACE / 1024 / 1024))
    
    if [ $DISK_SPACE_GB -lt 2 ]; then
        print_error "Insufficient disk space. Need 2GB, available: ${DISK_SPACE_GB}GB"
        exit 1
    else
        print_success "Disk space: ${DISK_SPACE_GB}GB (✓ Sufficient)"
    fi
    
    # Check internet connection
    if ping -c 1 8.8.8.8 &> /dev/null; then
        print_success "Internet connection: ✓ Available"
    else
        print_warning "Internet connection: ⚠️ Unavailable (some features may not work)"
    fi
}

# Function to update package lists
update_packages() {
    print_step "2" "Updating package lists..."
    
    case $DISTRO in
        "ubuntu"|"debian"|"kali"|"parrot")
            apt update -qq
            ;;
        "fedora"|"rhel"|"centos"|"rocky"|"alma")
            dnf update -y --quiet || yum update -y --quiet
            ;;
        "arch"|"manjaro")
            pacman -Sy --quiet
            ;;
        *)
            print_warning "Unknown distribution, skipping package update"
            ;;
    esac
    
    print_success "Package lists updated"
}

# Function to install Python
install_python() {
    print_step "3" "Installing Python..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python $PYTHON_VERSION is already installed"
        return 0
    fi
    
    case $DISTRO in
        "ubuntu"|"debian"|"kali"|"parrot")
            apt install -y python3 python3-pip python3-venv python3-dev
            ;;
        "fedora"|"rhel"|"centos"|"rocky"|"alma")
            dnf install -y python3 python3-pip python3-devel || yum install -y python3 python3-pip python3-devel
            ;;
        "arch"|"manjaro")
            pacman -S --noconfirm python python-pip
            ;;
        *)
            print_error "Unsupported distribution for Python installation"
            return 1
            ;;
    esac
    
    if command -v python3 &> /dev/null; then
        print_success "Python 3 installed successfully"
    else
        print_error "Failed to install Python 3"
        return 1
    fi
}

# Function to install system dependencies
install_system_deps() {
    print_step "4" "Installing system dependencies..."
    
    case $DISTRO in
        "ubuntu"|"debian"|"kali"|"parrot")
            apt install -y \
                build-essential \
                python3-dev \
                libpcap-dev \
                libffi-dev \
                libssl-dev \
                libxml2-dev \
                libxslt1-dev \
                zlib1g-dev \
                git \
                curl \
                wget \
                chromium-browser \
                chromium-chromedriver \
                nmap \
                wireshark-qt \
                tcpdump \
                net-tools \
                iproute2
            ;;
        "fedora"|"rhel"|"centos"|"rocky"|"alma")
            dnf install -y \
                gcc \
                python3-devel \
                libpcap-devel \
                libffi-devel \
                openssl-devel \
                libxml2-devel \
                libxslt-devel \
                zlib-devel \
                git \
                curl \
                wget \
                chromium \
                chromium-headless-chromium \
                nmap \
                wireshark \
                tcpdump \
                net-tools \
                iproute
            ;;
        "arch"|"manjaro")
            pacman -S --noconfirm \
                base-devel \
                python \
                libpcap \
                libffi \
                openssl \
                libxml2 \
                libxslt \
                zlib \
                git \
                curl \
                wget \
                chromium \
                nmap \
                wireshark-qt \
                tcpdump \
                net-tools \
                iproute2
            ;;
        *)
            print_warning "Unknown distribution, skipping system dependencies"
            ;;
    esac
    
    print_success "System dependencies installed"
}

# Function to create Python virtual environment
create_virtual_environment() {
    print_step "5" "Creating Python virtual environment..."
    
    cd /tmp/shabakawy
    
    # Remove existing venv if corrupted
    if [ -d "venv" ]; then
        rm -rf venv
    fi
    
    # Create new venv
    python3 -m venv venv
    
    # Activate venv and upgrade pip
    source venv/bin/activate
    pip install --upgrade pip
    
    print_success "Virtual environment created and activated"
}

# Function to install Python dependencies
install_python_deps() {
    print_step "6" "Installing Python dependencies..."
    
    source venv/bin/activate
    
    # Install required packages
    pip install \
        PyQt5>=5.15.0 \
        scapy>=2.4.0 \
        psutil>=5.8.0 \
        requests>=2.25.0 \
        selenium>=4.0.0 \
        beautifulsoup4>=4.9.0 \
        lxml>=4.6.0 \
        cryptography>=3.4.0 \
        paramiko>=2.7.0 \
        netifaces>=0.11.0 \
        matplotlib>=3.5.0 \
        numpy>=1.21.0 \
        pandas>=1.3.0 \
        plotly>=5.0.0 \
        dash>=2.0.0 \
        flask>=2.0.0 \
        fastapi>=0.68.0 \
        uvicorn>=0.15.0 \
        sqlalchemy>=1.4.0 \
        alembic>=1.7.0
    
    print_success "Python dependencies installed successfully"
}

# Function to setup firewall rules
setup_firewall() {
    print_step "7" "Setting up firewall rules..."
    
    # Check if firewall is active
    if command -v ufw &> /dev/null && ufw status | grep -q "Status: active"; then
        print_status "UFW firewall detected, adding rules..."
        ufw allow out 53/tcp  # DNS
        ufw allow out 53/udp  # DNS
        ufw allow out 80/tcp  # HTTP
        ufw allow out 443/tcp # HTTPS
        ufw allow out 22/tcp  # SSH
        print_success "Firewall rules configured"
    elif command -v firewall-cmd &> /dev/null; then
        print_status "Firewalld detected, adding rules..."
        firewall-cmd --permanent --add-service=dns
        firewall-cmd --permanent --add-service=http
        firewall-cmd --permanent --add-service=https
        firewall-cmd --permanent --add-service=ssh
        firewall-cmd --reload
        print_success "Firewall rules configured"
    else
        print_warning "No supported firewall detected, skipping firewall configuration"
    fi
}

# Function to create configuration
create_config() {
    print_step "8" "Creating configuration..."
    
    # Create config directory
    mkdir -p /etc/shabakawy
    
    # Create enhanced configuration
    cat > /etc/shabakawy/shabakawy.conf << 'EOF'
[network]
scan_interval = 30
packet_capture_timeout = 60
max_devices = 100
scan_ports = 22,23,25,53,80,110,143,443,993,995,3306,3389,5432,8080
network_segments = 192.168.1.0/24,192.168.2.0/24

[security]
ddos_threshold = 1000
mitm_detection = true
auto_block = true
arp_monitoring = true
mac_spoofing_detection = true
anomaly_detection = true
custom_rules = true

[router]
default_gateway = 192.168.1.1
admin_port = 80
timeout = 30
username = admin
password = 
supported_models = tp-link,netgear,asus,linksys,d-link,belkin,tenda,huawei

[gui]
theme = modern
auto_refresh = true
notifications = true
animations = true
dark_mode = true
language = en

[monitoring]
log_level = INFO
log_rotation = daily
log_retention = 30
performance_monitoring = true
resource_usage_alerts = true

[integration]
nmap_integration = true
wireshark_integration = true
siem_integration = false
webhook_notifications = false
email_alerts = false
EOF
    
    chmod 644 /etc/shabakawy/shabakawy.conf
    print_success "Enhanced configuration created"
}

# Function to setup logging
setup_logging() {
    print_step "9" "Setting up logging..."
    
    # Create log directory
    mkdir -p /var/log/shabakawy
    
    # Create logrotate configuration
    cat > /etc/logrotate.d/shabakawy << 'EOF'
/var/log/shabakawy/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 644 root root
    postrotate
        systemctl reload shabakawy.service > /dev/null 2>&1 || true
    endscript
}
EOF
    
    print_success "Logging configured with rotation"
}

# Function to create systemd service
create_service() {
    print_step "10" "Creating systemd service..."
    
    cat > /etc/systemd/system/shabakawy.service << EOF
[Unit]
Description=Shabakawy Network Security Monitor
After=network.target
Wants=network.target

[Service]
Type=simple
User=root
Group=root
WorkingDirectory=/tmp/shabakawy
ExecStart=/tmp/shabakawy/venv/bin/python run.py
ExecReload=/bin/kill -HUP \$MAINPID
Restart=on-failure
RestartSec=5
StandardOutput=journal
StandardError=journal
SyslogIdentifier=shabakawy

# Security settings
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/log/shabakawy /etc/shabakawy

[Install]
WantedBy=multi-user.target
EOF
    
    # Reload systemd and enable service
    systemctl daemon-reload
    systemctl enable shabakawy.service
    
    print_success "Systemd service created and enabled"
}

# Function to create executable
create_executable() {
    print_step "11" "Creating executable..."
    
    cd /tmp/shabakawy
    
    # Create enhanced executable script
    cat > run << 'EOF'
#!/bin/bash

# Shabakawy Enhanced Launcher
# Network Security Monitor Application

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    print_error "Virtual environment not found. Please run the installer first."
    exit 1
fi

# Check if Python executable exists
PYTHON_EXE="$SCRIPT_DIR/venv/bin/python"
if [ ! -f "$PYTHON_EXE" ]; then
    print_error "Python executable not found in virtual environment."
    exit 1
fi

# Check if run.py exists
if [ ! -f "run.py" ]; then
    print_error "run.py not found in current directory."
    exit 1
fi

print_status "Starting Shabakawy Network Security Monitor..."
print_status "Python executable: $PYTHON_EXE"
print_status "Working directory: $SCRIPT_DIR"

# Activate virtual environment and run
source venv/bin/activate
exec "$PYTHON_EXE" run.py "$@"
EOF
    
    chmod +x run
    
    # Create desktop entry
    cat > shabakawy.desktop << EOF
[Desktop Entry]
Name=Shabakawy
Comment=Network Security Monitor
Exec=$SCRIPT_DIR/run
Icon=$SCRIPT_DIR/assets/icon.png
Terminal=false
Type=Application
Categories=Network;Security;System;
Keywords=network;security;monitor;cybersecurity;
StartupNotify=true
EOF
    
    # Install desktop entry
    if [ -d "/usr/share/applications" ]; then
        cp shabakawy.desktop /usr/share/applications/
        print_success "Desktop entry created"
    fi
    
    print_success "Enhanced executable created successfully"
}

# Function to check installation
check_installation() {
    print_step "12" "Checking installation..."
    
    cd /tmp/shabakawy
    
    # Check if Python dependencies are available
    source venv/bin/activate
    python3 -c "
import sys
try:
    import PyQt5
    import scapy
    import psutil
    import requests
    import selenium
    import matplotlib
    import numpy
    import pandas
    print('All Python dependencies are available')
except ImportError as e:
    print(f'Missing dependency: {e}')
    sys.exit(1)
"
    
    # Check if executable exists
    if [ -f "run" ] && [ -x "run" ]; then
        print_success "Executable file is ready"
    else
        print_error "Executable file not found or not executable"
        return 1
    fi
    
    # Check if service is enabled
    if systemctl is-enabled shabakawy.service &> /dev/null; then
        print_success "Systemd service is enabled"
    else
        print_warning "Systemd service is not enabled"
    fi
    
    print_success "Installation check completed successfully"
}

# Function to display completion message
show_completion() {
    echo
    echo -e "${GREEN}${BOLD}========================================${NC}"
    echo -e "${GREEN}${BOLD}    Shabakawy Installation Complete!   ${NC}"
    echo -e "${GREEN}${BOLD}========================================${NC}"
    echo
    echo -e "Installation completed successfully!"
    echo
    echo -e "To run Shabakawy:"
    echo -e "  ${BLUE}cd /tmp/shabakawy${NC}"
    echo -e "  ${BLUE}./run${NC}"
    echo
    echo -e "Or use the desktop application launcher"
    echo
    echo -e "Configuration file: ${BLUE}/etc/shabakawy/shabakawy.conf${NC}"
    echo -e "Log files: ${BLUE}/var/log/shabakawy/${NC}"
    echo -e "Service status: ${BLUE}systemctl status shabakawy.service${NC}"
    echo
    echo -e "For more information, see the README.md file"
    echo
}

# Function to cleanup temporary files
cleanup() {
    print_status "Cleaning up temporary files..."
    cd /tmp
    rm -rf shabakawy
    print_success "Cleanup completed"
}

# Main installation function
main() {
    print_header "Shabakawy Enhanced Linux Installer v2.0"
    
    # Check if running as root
    check_root
    
    # Detect distribution
    detect_distro
    
    # Check system requirements
    check_system_requirements
    
    # Update packages
    update_packages
    
    # Install Python
    install_python
    
    # Install system dependencies
    install_system_deps
    
    # Create virtual environment
    create_virtual_environment
    
    # Install Python dependencies
    install_python_deps
    
    # Setup firewall
    setup_firewall
    
    # Create configuration
    create_config
    
    # Setup logging
    setup_logging
    
    # Create systemd service
    create_service
    
    # Create executable
    create_executable
    
    # Check installation
    check_installation
    
    # Show completion message
    show_completion
    
    # Cleanup
    cleanup
}

# Handle command line arguments
case "${1:-}" in
    --help|-h)
        echo "Usage: $0 [OPTIONS]"
        echo
        echo "Options:"
        echo "  --help, -h     Show this help message"
        echo "  --check        Check if Shabakawy is installed"
        echo "  --uninstall    Remove Shabakawy installation"
        echo "  --upgrade      Upgrade existing installation"
        echo
        echo "Examples:"
        echo "  sudo $0                    # Install Shabakawy"
        echo "  sudo $0 --check            # Check installation"
        echo "  sudo $0 --uninstall        # Remove Shabakawy"
        echo "  sudo $0 --upgrade          # Upgrade Shabakawy"
        exit 0
        ;;
    --check)
        if [ -d "/tmp/shabakawy" ]; then
            print_success "Shabakawy is installed"
            cd /tmp/shabakawy
            check_installation
        else
            print_warning "Shabakawy is not installed"
            exit 1
        fi
        exit 0
        ;;
    --uninstall)
        print_status "Uninstalling Shabakawy..."
        
        # Stop and disable service
        if systemctl is-active --quiet shabakawy.service; then
            systemctl stop shabakawy.service
        fi
        if systemctl is-enabled --quiet shabakawy.service; then
            systemctl disable shabakawy.service
        fi
        
        # Remove service file
        rm -f /etc/systemd/system/shabakawy.service
        systemctl daemon-reload
        
        # Remove application files
        rm -rf /tmp/shabakawy
        
        # Remove configuration and logs
        rm -rf /etc/shabakawy
        rm -rf /var/log/shabakawy
        rm -f /etc/logrotate.d/shabakawy
        
        # Remove desktop entry
        rm -f /usr/share/applications/shabakawy.desktop
        
        print_success "Shabakawy uninstalled successfully"
        exit 0
        ;;
    --upgrade)
        print_status "Upgrading Shabakawy..."
        # Implementation for upgrade
        print_warning "Upgrade functionality not yet implemented"
        exit 0
        ;;
    "")
        # No arguments, run installation
        main
        ;;
    *)
        print_error "Unknown option: $1"
        echo "Use --help for usage information"
        exit 1
        ;;
esac
