#!/usr/bin/env python3
"""
Shabakawy Automated Installer
Cross-platform installation script that handles all dependencies automatically
"""

import os
import sys
import platform
import subprocess
import shutil
import json
from pathlib import Path

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class AutoInstaller:
    """Automated installer for Shabakawy"""
    
    def __init__(self):
        self.os_type = platform.system().lower()
        self.is_windows = self.os_type == "windows"
        self.is_linux = self.os_type == "linux"
        self.is_macos = self.os_type == "darwin"
        self.project_root = Path(__file__).parent.parent
        self.install_dir = self.project_root / "installed"
        
    def print_status(self, message, color=Colors.OKBLUE):
        """Print colored status message"""
        print(f"{color}[INFO]{Colors.ENDC} {message}")
    
    def print_success(self, message):
        """Print success message"""
        print(f"{Colors.OKGREEN}[SUCCESS]{Colors.ENDC} {message}")
    
    def print_warning(self, message):
        """Print warning message"""
        print(f"{Colors.WARNING}[WARNING]{Colors.ENDC} {message}")
    
    def print_error(self, message):
        """Print error message"""
        print(f"{Colors.FAIL}[ERROR]{Colors.ENDC} {message}")
    
    def print_header(self, message):
        """Print header message"""
        print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
        print(f"{Colors.HEADER}{Colors.BOLD}{message:^60}{Colors.ENDC}")
        print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")
    
    def check_python_version(self):
        """Check if Python version is compatible"""
        self.print_status("Checking Python version...")
        
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            self.print_error(f"Python 3.8+ required. Current version: {version.major}.{version.minor}")
            return False
        
        self.print_success(f"Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    
    def install_system_dependencies_linux(self):
        """Install system dependencies on Linux"""
        if not self.is_linux:
            return True
            
        self.print_status("Installing system dependencies on Linux...")
        
        try:
            # Detect package manager
            if shutil.which("apt"):
                package_manager = "apt"
                packages = [
                    "python3-pip", "python3-venv", "build-essential",
                    "python3-dev", "libpcap-dev", "libffi-dev", "libssl-dev",
                    "libxml2-dev", "libxslt1-dev", "zlib1g-dev", "git",
                    "curl", "wget", "chromium-browser", "chromium-chromedriver"
                ]
            elif shutil.which("dnf"):
                package_manager = "dnf"
                packages = [
                    "python3-pip", "python3-devel", "gcc", "libpcap-devel",
                    "libffi-devel", "openssl-devel", "libxml2-devel",
                    "libxslt-devel", "zlib-devel", "git", "curl", "wget",
                    "chromium", "chromium-headless-chromium"
                ]
            elif shutil.which("pacman"):
                package_manager = "pacman"
                packages = [
                    "python-pip", "base-devel", "python", "libpcap",
                    "libffi", "openssl", "libxml2", "libxslt", "zlib",
                    "git", "curl", "wget", "chromium"
                ]
            else:
                self.print_warning("Unknown package manager, skipping system dependencies")
                return True
            
            # Update package lists
            if package_manager == "apt":
                subprocess.run(["sudo", "apt", "update"], check=True, capture_output=True)
            elif package_manager == "dnf":
                subprocess.run(["sudo", "dnf", "update", "-y"], check=True, capture_output=True)
            elif package_manager == "pacman":
                subprocess.run(["sudo", "pacman", "-Sy"], check=True, capture_output=True)
            
            # Install packages
            for package in packages:
                try:
                    if package_manager == "apt":
                        subprocess.run(["sudo", "apt", "install", "-y", package], 
                                     check=True, capture_output=True)
                    elif package_manager == "dnf":
                        subprocess.run(["sudo", "dnf", "install", "-y", package], 
                                     check=True, capture_output=True)
                    elif package_manager == "pacman":
                        subprocess.run(["sudo", "pacman", "-S", "--noconfirm", package], 
                                     check=True, capture_output=True)
                    self.print_success(f"Installed {package}")
                except subprocess.CalledProcessError:
                    self.print_warning(f"Failed to install {package}, continuing...")
            
            return True
            
        except Exception as e:
            self.print_error(f"Error installing system dependencies: {e}")
            return False
    
    def install_system_dependencies_windows(self):
        """Install system dependencies on Windows"""
        if not self.is_windows:
            return True
            
        self.print_status("Installing system dependencies on Windows...")
        
        try:
            # Check if Chocolatey is installed
            if not shutil.which("choco"):
                self.print_status("Installing Chocolatey package manager...")
                # Install Chocolatey
                powershell_cmd = "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
                subprocess.run(["powershell", "-Command", powershell_cmd], check=True)
            
            # Install required packages
            packages = ["git", "python", "chromium"]
            for package in packages:
                try:
                    subprocess.run(["choco", "install", package, "-y"], check=True, capture_output=True)
                    self.print_success(f"Installed {package}")
                except subprocess.CalledProcessError:
                    self.print_warning(f"Failed to install {package}, continuing...")
            
            return True
            
        except Exception as e:
            self.print_error(f"Error installing system dependencies: {e}")
            return False
    
    def create_virtual_environment(self):
        """Create Python virtual environment"""
        self.print_status("Creating Python virtual environment...")
        
        try:
            venv_path = self.project_root / "venv"
            
            # Remove existing venv if corrupted
            if venv_path.exists():
                shutil.rmtree(venv_path)
            
            # Create new venv
            subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)
            
            # Determine activation script
            if self.is_windows:
                activate_script = venv_path / "Scripts" / "activate.bat"
                python_exe = venv_path / "Scripts" / "python.exe"
                pip_exe = venv_path / "Scripts" / "pip.exe"
            else:
                activate_script = venv_path / "bin" / "activate"
                python_exe = venv_path / "bin" / "python"
                pip_exe = venv_path / "bin" / "pip"
            
            self.print_success(f"Virtual environment created at {venv_path}")
            return str(python_exe), str(pip_exe)
            
        except Exception as e:
            self.print_error(f"Error creating virtual environment: {e}")
            return None, None
    
    def install_python_dependencies(self, python_exe, pip_exe):
        """Install Python dependencies"""
        self.print_status("Installing Python dependencies...")
        
        try:
            # Upgrade pip
            subprocess.run([pip_exe, "install", "--upgrade", "pip"], check=True, capture_output=True)
            
            # Install requirements
            requirements_file = self.project_root / "requirements.txt"
            if requirements_file.exists():
                subprocess.run([pip_exe, "install", "-r", str(requirements_file)], check=True)
                self.print_success("Python dependencies installed from requirements.txt")
            else:
                # Install core packages manually
                packages = [
                    "PyQt5>=5.15.0", "scapy>=2.4.0", "psutil>=5.8.0",
                    "requests>=2.25.0", "selenium>=4.0.0", "beautifulsoup4>=4.9.0",
                    "lxml>=4.6.0", "cryptography>=3.4.0", "paramiko>=2.7.0",
                    "netifaces>=0.11.0"
                ]
                
                for package in packages:
                    try:
                        subprocess.run([pip_exe, "install", package], check=True, capture_output=True)
                        self.print_success(f"Installed {package}")
                    except subprocess.CalledProcessError:
                        self.print_warning(f"Failed to install {package}, continuing...")
            
            return True
            
        except Exception as e:
            self.print_error(f"Error installing Python dependencies: {e}")
            return False
    
    def create_executable_scripts(self, python_exe):
        """Create executable scripts for running the application"""
        self.print_status("Creating executable scripts...")
        
        try:
            # Create run script
            if self.is_windows:
                run_script = self.project_root / "run.bat"
                with open(run_script, 'w') as f:
                    f.write(f'@echo off\n')
                    f.write(f'cd /d "%~dp0"\n')
                    f.write(f'"{python_exe}" run.py\n')
                    f.write(f'pause\n')
                
                # Create PowerShell version
                run_ps = self.project_root / "run.ps1"
                with open(run_ps, 'w') as f:
                    f.write(f'Set-Location $PSScriptRoot\n')
                    f.write(f'& "{python_exe}" run.py\n')
            else:
                run_script = self.project_root / "run"
                with open(run_script, 'w') as f:
                    f.write(f'#!/bin/bash\n')
                    f.write(f'cd "$(dirname "$0")"\n')
                    f.write(f'"{python_exe}" run.py "$@"\n')
                
                # Make executable
                os.chmod(run_script, 0o755)
            
            self.print_success(f"Executable script created: {run_script}")
            return True
            
        except Exception as e:
            self.print_error(f"Error creating executable scripts: {e}")
            return False
    
    def setup_configuration(self):
        """Setup configuration files"""
        self.print_status("Setting up configuration...")
        
        try:
            # Create config directory
            config_dir = Path.home() / ".shabakawy"
            config_dir.mkdir(exist_ok=True)
            
            # Copy config file
            config_source = self.project_root / "config" / "shabakawy.conf"
            config_dest = config_dir / "shabakawy.conf"
            
            if config_source.exists():
                shutil.copy2(config_source, config_dest)
                self.print_success(f"Configuration file created at {config_dest}")
            else:
                # Create default config
                self.create_default_config(config_dest)
            
            return True
            
        except Exception as e:
            self.print_error(f"Error setting up configuration: {e}")
            return False
    
    def create_default_config(self, config_path):
        """Create default configuration file"""
        config_content = """[network]
scan_interval = 30
packet_capture_timeout = 60
max_devices = 100

[security]
ddos_threshold = 1000
mitm_detection = true
auto_block = true

[router]
default_gateway = 192.168.1.1
admin_port = 80
timeout = 30
username = admin
password = 

[gui]
theme = light
auto_refresh = true
notifications = true
"""
        
        with open(config_path, 'w') as f:
            f.write(config_content)
        
        self.print_success(f"Default configuration created at {config_path}")
    
    def create_desktop_shortcut(self):
        """Create desktop shortcut"""
        self.print_status("Creating desktop shortcut...")
        
        try:
            if self.is_windows:
                # Windows desktop shortcut
                desktop = Path.home() / "Desktop"
                shortcut_path = desktop / "Shabakawy.lnk"
                
                # Create .bat file for shortcut
                bat_path = self.project_root / "launch_shabakawy.bat"
                with open(bat_path, 'w') as f:
                    f.write(f'@echo off\n')
                    f.write(f'cd /d "{self.project_root}"\n')
                    f.write(f'"{self.project_root}/venv/Scripts/python.exe" run.py\n')
                
                # Note: Creating actual .lnk files requires additional libraries
                self.print_success(f"Launch script created at {bat_path}")
                
            else:
                # Linux desktop entry
                desktop_dir = Path.home() / ".local" / "share" / "applications"
                desktop_dir.mkdir(parents=True, exist_ok=True)
                
                desktop_entry = desktop_dir / "shabakawy.desktop"
                with open(desktop_entry, 'w') as f:
                    f.write(f"""[Desktop Entry]
Name=Shabakawy
Comment=Network Security Monitor
Exec={self.project_root}/run
Icon={self.project_root}/assets/icon.png
Terminal=false
Type=Application
Categories=Network;Security;System;
""")
                
                self.print_success(f"Desktop entry created at {desktop_entry}")
            
            return True
            
        except Exception as e:
            self.print_warning(f"Could not create desktop shortcut: {e}")
            return True  # Not critical
    
    def run_tests(self, python_exe):
        """Run tests to verify installation"""
        self.print_status("Running installation tests...")
        
        try:
            # Test imports
            test_script = self.project_root / "test_project.py"
            if test_script.exists():
                result = subprocess.run([python_exe, str(test_script)], 
                                     capture_output=True, text=True)
                
                if result.returncode == 0:
                    self.print_success("All tests passed!")
                    return True
                else:
                    self.print_warning("Some tests failed, but installation may still work")
                    return True
            else:
                self.print_warning("Test script not found, skipping tests")
                return True
                
        except Exception as e:
            self.print_warning(f"Could not run tests: {e}")
            return True
    
    def install(self):
        """Main installation process"""
        self.print_header("Shabakawy Automated Installer")
        
        # Check Python version
        if not self.check_python_version():
            return False
        
        # Install system dependencies
        if self.is_linux:
            if not self.install_system_dependencies_linux():
                self.print_warning("System dependencies installation failed, continuing...")
        elif self.is_windows:
            if not self.install_system_dependencies_windows():
                self.print_warning("System dependencies installation failed, continuing...")
        
        # Create virtual environment
        python_exe, pip_exe = self.create_virtual_environment()
        if not python_exe or not pip_exe:
            return False
        
        # Install Python dependencies
        if not self.install_python_dependencies(python_exe, pip_exe):
            return False
        
        # Create executable scripts
        if not self.create_executable_scripts(python_exe):
            return False
        
        # Setup configuration
        if not self.setup_configuration():
            return False
        
        # Create desktop shortcut
        self.create_desktop_shortcut()
        
        # Run tests
        self.run_tests(python_exe)
        
        self.print_header("Installation Complete!")
        self.print_success("Shabakawy has been successfully installed!")
        self.print_status(f"To run the application:")
        
        if self.is_windows:
            self.print_status(f"  Double-click run.bat or run: {self.project_root}/run.bat")
        else:
            self.print_status(f"  Run: {self.project_root}/run")
        
        self.print_status(f"  Or use: {python_exe} run.py")
        
        return True

def main():
    """Main entry point"""
    installer = AutoInstaller()
    
    try:
        success = installer.install()
        if success:
            print(f"\n{Colors.OKGREEN}🎉 Installation completed successfully!{Colors.ENDC}")
            sys.exit(0)
        else:
            print(f"\n{Colors.FAIL}❌ Installation failed!{Colors.ENDC}")
            sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}Installation interrupted by user{Colors.ENDC}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.FAIL}Unexpected error: {e}{Colors.ENDC}")
        sys.exit(1)

if __name__ == "__main__":
    main()
