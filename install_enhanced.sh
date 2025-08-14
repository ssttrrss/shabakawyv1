#!/bin/bash

# Shabakawy Enhanced v3.0.0 Installation Script
# Professional Network Security Monitor with Modern Web Interface

set -e

# Color definitions
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m' # No Color

# Print functions
print_header() {
    echo -e "${CYAN}================================${NC}"
    echo -e "${WHITE}$1${NC}"
    echo -e "${CYAN}================================${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

print_step() {
    echo -e "${PURPLE}→ $1${NC}"
}

# Check if running as root
check_root() {
    if [[ $EUID -eq 0 ]]; then
        print_error "This script should not be run as root"
        print_info "Please run as a regular user with sudo privileges"
        exit 1
    fi
}

# Detect OS
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        if [ -f /etc/os-release ]; then
            . /etc/os-release
            OS=$NAME
            VER=$VERSION_ID
        else
            OS=$(uname -s)
            VER=$(uname -r)
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macOS"
        VER=$(sw_vers -productVersion)
    else
        print_error "Unsupported operating system: $OSTYPE"
        exit 1
    fi
    
    print_info "Detected OS: $OS $VER"
}

# Check system requirements
check_requirements() {
    print_step "Checking system requirements..."
    
    # Check Python
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python3 found: $PYTHON_VERSION"
    else
        print_error "Python3 is required but not installed"
        exit 1
    fi
    
    # Check Node.js
    if command -v node &> /dev/null; then
        NODE_VERSION=$(node --version)
        print_success "Node.js found: $NODE_VERSION"
    else
        print_warning "Node.js not found. Installing..."
        install_nodejs
    fi
    
    # Check npm
    if command -v npm &> /dev/null; then
        NPM_VERSION=$(npm --version)
        print_success "npm found: $NPM_VERSION"
    else
        print_error "npm is required but not installed"
        exit 1
    fi
    
    # Check available memory
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        MEMORY=$(free -m | awk 'NR==2{printf "%.0f", $2/1024}')
        if [ "$MEMORY" -lt 2 ]; then
            print_warning "Low memory detected: ${MEMORY}GB (recommended: 2GB+)"
        else
            print_success "Memory: ${MEMORY}GB"
        fi
    fi
}

# Install Node.js
install_nodejs() {
    print_step "Installing Node.js..."
    
    if [[ "$OS" == "Ubuntu" ]] || [[ "$OS" == "Debian" ]]; then
        curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
        sudo apt-get install -y nodejs
    elif [[ "$OS" == "CentOS" ]] || [[ "$OS" == "Red Hat"* ]]; then
        curl -fsSL https://rpm.nodesource.com/setup_18.x | sudo bash -
        sudo yum install -y nodejs
    elif [[ "$OS" == "Fedora" ]]; then
        sudo dnf install -y nodejs
    elif [[ "$OS" == "Arch"* ]]; then
        sudo pacman -S --noconfirm nodejs npm
    else
        print_error "Unsupported OS for automatic Node.js installation"
        print_info "Please install Node.js manually from https://nodejs.org/"
        exit 1
    fi
    
    print_success "Node.js installed successfully"
}

# Install system dependencies
install_system_deps() {
    print_step "Installing system dependencies..."
    
    if [[ "$OS" == "Ubuntu" ]] || [[ "$OS" == "Debian" ]]; then
        sudo apt-get update
        sudo apt-get install -y \
            build-essential \
            python3-dev \
            python3-pip \
            python3-venv \
            git \
            curl \
            wget \
            unzip \
            libssl-dev \
            libffi-dev \
            libpcap-dev \
            libnetfilter-queue-dev \
            libnfnetlink-dev \
            libnetfilter-queue1 \
            libnfnetlink0
    elif [[ "$OS" == "CentOS" ]] || [[ "$OS" == "Red Hat"* ]]; then
        sudo yum groupinstall -y "Development Tools"
        sudo yum install -y \
            python3-devel \
            python3-pip \
            git \
            curl \
            wget \
            unzip \
            openssl-devel \
            libffi-devel \
            libpcap-devel \
            libnetfilter_queue-devel \
            libnfnetlink-devel
    elif [[ "$OS" == "Fedora" ]]; then
        sudo dnf groupinstall -y "Development Tools"
        sudo dnf install -y \
            python3-devel \
            python3-pip \
            git \
            curl \
            wget \
            unzip \
            openssl-devel \
            libffi-devel \
            libpcap-devel \
            libnetfilter_queue-devel \
            libnfnetlink-devel
    elif [[ "$OS" == "Arch"* ]]; then
        sudo pacman -S --noconfirm \
            base-devel \
            python \
            python-pip \
            git \
            curl \
            wget \
            unzip \
            openssl \
            libffi \
            libpcap \
            iptables-nft
    fi
    
    print_success "System dependencies installed"
}

# Create virtual environment
create_virtual_env() {
    print_step "Creating Python virtual environment..."
    
    if [ -d "venv" ]; then
        print_warning "Virtual environment already exists. Removing..."
        rm -rf venv
    fi
    
    python3 -m venv venv
    source venv/bin/activate
    
    print_success "Virtual environment created and activated"
}

# Install Python dependencies
install_python_deps() {
    print_step "Installing Python dependencies..."
    
    source venv/bin/activate
    
    # Upgrade pip
    pip install --upgrade pip setuptools wheel
    
    # Install enhanced requirements
    pip install -r requirements.txt
    
    # Install additional packages for enhanced version
    pip install \
        flask \
        flask-cors \
        flask-socketio \
        psutil \
        requests \
        python-socketio \
        eventlet
    
    print_success "Python dependencies installed"
}

# Install Node.js dependencies
install_node_deps() {
    print_step "Installing Node.js dependencies..."
    
    # Install dependencies
    npm install
    
    print_success "Node.js dependencies installed"
}

# Build the application
build_app() {
    print_step "Building the application..."
    
    # Build React app
    npm run build
    
    print_success "Application built successfully"
}

# Create desktop shortcut
create_desktop_shortcut() {
    print_step "Creating desktop shortcut..."
    
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        DESKTOP_FILE="$HOME/Desktop/Shabakawy-Enhanced.desktop"
        
        cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Shabakawy Enhanced
Comment=Professional Network Security Monitor
Exec=$PWD/run_enhanced.sh
Icon=$PWD/assets/icon.png
Terminal=false
Categories=Network;Security;System;
Keywords=network;security;monitor;shabakawy;
EOF
        
        chmod +x "$DESKTOP_FILE"
        print_success "Desktop shortcut created"
    fi
}

# Create executable scripts
create_executables() {
    print_step "Creating executable scripts..."
    
    # Create enhanced run script
    cat > run_enhanced.sh << 'EOF'
#!/bin/bash

# Shabakawy Enhanced v3.0.0 Launcher
# Professional Network Security Monitor

cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please run install_enhanced.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if Node.js dependencies are installed
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

# Check if app is built
if [ ! -d "build" ]; then
    echo "Building application..."
    npm run build
fi

# Start the application
echo "Starting Shabakawy Enhanced v3.0.0..."
echo "شبكتك في الحفظ والصون - Your Network in Safety and Protection"
echo ""

# Start Python backend
echo "Starting Python backend server..."
python src/backend_server.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start Electron app
echo "Starting Electron application..."
npm run electron

# Cleanup
echo "Shutting down backend server..."
kill $BACKEND_PID 2>/dev/null || true

echo "Shabakawy Enhanced has been closed."
EOF
    
    chmod +x run_enhanced.sh
    
    # Create development run script
    cat > run_enhanced_dev.sh << 'EOF'
#!/bin/bash

# Shabakawy Enhanced v3.0.0 Development Launcher

cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please run install_enhanced.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if Node.js dependencies are installed
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

echo "Starting Shabakawy Enhanced v3.0.0 in development mode..."
echo "شبكتك في الحفظ والصون - Your Network in Safety and Protection"
echo ""

# Start Python backend
echo "Starting Python backend server..."
python src/backend_server.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start development mode
echo "Starting development server..."
npm run electron-dev

# Cleanup
echo "Shutting down backend server..."
kill $BACKEND_PID 2>/dev/null || true

echo "Development session ended."
EOF
    
    chmod +x run_enhanced_dev.sh
    
    print_success "Executable scripts created"
}

# Setup firewall rules
setup_firewall() {
    print_step "Setting up firewall rules..."
    
    if command -v ufw &> /dev/null; then
        sudo ufw allow 5000/tcp  # Backend API
        sudo ufw allow 3000/tcp  # Development server
        print_success "UFW firewall rules configured"
    elif command -v firewall-cmd &> /dev/null; then
        sudo firewall-cmd --permanent --add-port=5000/tcp
        sudo firewall-cmd --permanent --add-port=3000/tcp
        sudo firewall-cmd --reload
        print_success "Firewalld rules configured"
    else
        print_warning "No firewall manager detected. Please configure manually if needed."
    fi
}

# Create configuration directory
setup_config() {
    print_step "Setting up configuration..."
    
    mkdir -p ~/.shabakawy
    
    # Copy default config if it doesn't exist
    if [ ! -f ~/.shabakawy/shabakawy.conf ]; then
        cp config/shabakawy.conf ~/.shabakawy/ 2>/dev/null || true
    fi
    
    print_success "Configuration directory created"
}

# Test installation
test_installation() {
    print_step "Testing installation..."
    
    # Test Python backend
    source venv/bin/activate
    if python -c "import flask, flask_cors, flask_socketio, psutil, requests" 2>/dev/null; then
        print_success "Python backend dependencies verified"
    else
        print_error "Python backend dependencies test failed"
        return 1
    fi
    
    # Test Node.js dependencies
    if npm list --depth=0 | grep -q "react"; then
        print_success "Node.js dependencies verified"
    else
        print_error "Node.js dependencies test failed"
        return 1
    fi
    
    print_success "Installation test passed"
    return 0
}

# Show completion message
show_completion() {
    print_header "Installation Complete!"
    
    echo -e "${WHITE}Shabakawy Enhanced v3.0.0 has been successfully installed!${NC}"
    echo ""
    echo -e "${CYAN}What's New in v3.0.0:${NC}"
    echo -e "  • Modern React-based web interface"
    echo -e "  • Electron desktop application"
    echo -e "  • Professional dashboard with real-time charts"
    echo -e "  • Enhanced network scanning and monitoring"
    echo -e "  • Advanced security analysis tools"
    echo -e "  • Cross-platform compatibility"
    echo ""
    echo -e "${CYAN}Usage:${NC}"
    echo -e "  • Production: ${GREEN}./run_enhanced.sh${NC}"
    echo -e "  • Development: ${GREEN}./run_enhanced_dev.sh${NC}"
    echo ""
    echo -e "${CYAN}Features:${NC}"
    echo -e "  • Real-time network monitoring"
    echo -e "  • Advanced threat detection"
    echo -e "  • Professional analytics dashboard"
    echo -e "  • Universal router support"
    echo -e "  • Modern, responsive UI/UX"
    echo ""
    echo -e "${CYAN}Documentation:${NC}"
    echo -e "  • README.md - Complete user guide"
    echo -e "  • ENHANCEMENT_SUMMARY.md - Feature overview"
    echo -e "  • PROJECT_STATUS.md - Project status"
    echo ""
    echo -e "${GREEN}شبكتك في الحفظ والصون${NC}"
    echo -e "${GREEN}Your Network in Safety and Protection${NC}"
    echo ""
    echo -e "${YELLOW}Ready to secure your network! 🚀${NC}"
}

# Main installation function
main() {
    print_header "Shabakawy Enhanced v3.0.0 Installation"
    echo -e "${WHITE}Professional Network Security Monitor with Modern Web Interface${NC}"
    echo ""
    
    # Check if not running as root
    check_root
    
    # Detect OS
    detect_os
    
    # Check requirements
    check_requirements
    
    # Install system dependencies
    install_system_deps
    
    # Create virtual environment
    create_virtual_env
    
    # Install Python dependencies
    install_python_deps
    
    # Install Node.js dependencies
    install_node_deps
    
    # Build the application
    build_app
    
    # Create executable scripts
    create_executables
    
    # Setup firewall
    setup_firewall
    
    # Setup configuration
    setup_config
    
    # Test installation
    if test_installation; then
        # Create desktop shortcut
        create_desktop_shortcut
        
        # Show completion message
        show_completion
    else
        print_error "Installation test failed. Please check the errors above."
        exit 1
    fi
}

# Handle command line arguments
case "${1:-}" in
    --help|-h)
        echo "Usage: $0 [OPTIONS]"
        echo ""
        echo "Options:"
        echo "  --help, -h     Show this help message"
        echo "  --check        Check system requirements only"
        echo "  --test         Test existing installation"
        echo ""
        echo "Shabakawy Enhanced v3.0.0 - Professional Network Security Monitor"
        exit 0
        ;;
    --check)
        check_requirements
        exit 0
        ;;
    --test)
        test_installation
        exit $?
        ;;
    "")
        main
        ;;
    *)
        print_error "Unknown option: $1"
        echo "Use --help for usage information"
        exit 1
        ;;
esac
