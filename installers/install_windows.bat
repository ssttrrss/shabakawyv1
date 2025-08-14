@echo off
REM Shabakawy Enhanced Windows Installer
REM Automated installation script with comprehensive error handling

setlocal enabledelayedexpansion

REM Set console colors
set "RED=[91m"
set "GREEN=[92m"
set "YELLOW=[93m"
set "BLUE=[94m"
set "PURPLE=[95m"
set "CYAN=[96m"
set "NC=[0m"
set "BOLD=[1m"
set "UNDERLINE=[4m"

REM Get script directory
set "SCRIPT_DIR=%~dp0"
set "PROJECT_ROOT=%SCRIPT_DIR%.."
cd /d "%PROJECT_ROOT%"

REM Function to print colored output
:print_status
echo %BLUE%[INFO]%NC% %~1
goto :eof

:print_success
echo %GREEN%[SUCCESS]%NC% %~1
goto :eof

:print_warning
echo %YELLOW%[WARNING]%NC% %~1
goto :eof

:print_error
echo %RED%[ERROR]%NC% %~1
goto :eof

:print_header
echo.
echo %PURPLE%%BOLD%%UNDERLINE%~1%NC%
echo.
goto :eof

:print_step
echo.
echo %CYAN%%BOLD%Step %~1:%NC% %~2
goto :eof

REM Function to check if running as administrator
:check_admin
net session >nul 2>&1
if %errorLevel% neq 0 (
    call :print_error "This script must be run as Administrator"
    call :print_status "Right-click on the script and select 'Run as administrator'"
    pause
    exit /b 1
)
call :print_success "Running as Administrator"
goto :eof

REM Function to check Windows version
:check_windows_version
call :print_step "1" "Checking Windows version..."
for /f "tokens=4-5 delims=. " %%i in ('ver') do set VERSION=%%i.%%j
if %VERSION% LSS 10.0 (
    call :print_error "Windows 10 or later is required. Current version: %VERSION%"
    exit /b 1
)
call :print_success "Windows version: %VERSION% (✓ Compatible)"
goto :eof

REM Function to check system requirements
:check_system_requirements
call :print_step "2" "Checking system requirements..."

REM Check memory (simplified)
wmic computersystem get TotalPhysicalMemory | findstr /r "^[0-9]" > temp_mem.txt
for /f %%i in (temp_mem.txt) do set MEMORY_BYTES=%%i
del temp_mem.txt
set /a MEMORY_GB=%MEMORY_BYTES:~0,-1%/1024/1024/1024

if %MEMORY_GB% LSS 4 (
    call :print_warning "Recommended: 4GB RAM minimum. Current: %MEMORY_GB%GB"
) else (
    call :print_success "Memory: %MEMORY_GB%GB (✓ Sufficient)"
)

REM Check disk space
for /f "tokens=3" %%i in ('dir C:\ ^| findstr "bytes free"') do set DISK_SPACE=%%i
set DISK_SPACE=%DISK_SPACE:,=%
set /a DISK_SPACE_GB=%DISK_SPACE:~0,-1%/1024/1024

if %DISK_SPACE_GB% LSS 2 (
    call :print_error "Insufficient disk space. Need 2GB, available: %DISK_SPACE_GB%GB"
    exit /b 1
) else (
    call :print_success "Disk space: %DISK_SPACE_GB%GB (✓ Sufficient)"
)

REM Check internet connection
ping -n 1 8.8.8.8 >nul 2>&1
if %errorLevel% equ 0 (
    call :print_success "Internet connection: ✓ Available"
) else (
    call :print_warning "Internet connection: ⚠️ Unavailable (some features may not work)"
)
goto :eof

REM Function to install Chocolatey
:install_chocolatey
call :print_step "3" "Installing Chocolatey package manager..."
if not exist "%ProgramData%\chocolatey\bin\choco.exe" (
    call :print_status "Installing Chocolatey..."
    powershell -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    if %errorLevel% neq 0 (
        call :print_error "Failed to install Chocolatey"
        exit /b 1
    )
    call :print_success "Chocolatey installed successfully"
) else (
    call :print_success "Chocolatey is already installed"
)
goto :eof

REM Function to install system dependencies
:install_system_deps
call :print_step "4" "Installing system dependencies..."

REM Install required packages
set "PACKAGES=git python chromium nmap wireshark"
for %%p in (%PACKAGES%) do (
    call :print_status "Installing %%p..."
    choco install %%p -y --no-progress
    if !errorLevel! neq 0 (
        call :print_warning "Failed to install %%p, continuing..."
    ) else (
        call :print_success "%%p installed successfully"
    )
)
goto :eof

REM Function to check Python installation
:check_python
call :print_step "5" "Checking Python installation..."
python --version >nul 2>&1
if %errorLevel% neq 0 (
    call :print_status "Python not found, installing..."
    choco install python -y --no-progress
    if %errorLevel% neq 0 (
        call :print_error "Failed to install Python"
        exit /b 1
    )
    
    REM Refresh environment variables
    call :refresh_env
)

python --version >nul 2>&1
if %errorLevel% equ 0 (
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
    call :print_success "Python %PYTHON_VERSION% is available"
) else (
    call :print_error "Python installation failed"
    exit /b 1
)
goto :eof

REM Function to refresh environment variables
:refresh_env
call :print_status "Refreshing environment variables..."
call refreshenv
goto :eof

REM Function to create virtual environment
:create_virtual_environment
call :print_step "6" "Creating Python virtual environment..."

REM Remove existing venv if corrupted
if exist "venv" (
    call :print_status "Removing existing virtual environment..."
    rmdir /s /q venv
)

REM Create new venv
python -m venv venv
if %errorLevel% neq 0 (
    call :print_error "Failed to create virtual environment"
    exit /b 1
)

REM Activate venv and upgrade pip
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
if %errorLevel% neq 0 (
    call :print_warning "Failed to upgrade pip, continuing..."
)

call :print_success "Virtual environment created and activated"
goto :eof

REM Function to install Python dependencies
:install_python_deps
call :print_step "7" "Installing Python dependencies..."

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install required packages
set "PACKAGES=PyQt5>=5.15.0 scapy>=2.4.0 psutil>=5.8.0 requests>=2.25.0 selenium>=4.0.0 beautifulsoup4>=4.9.0 lxml>=4.6.0 cryptography>=3.4.0 paramiko>=2.7.0 netifaces>=0.11.0 matplotlib>=3.5.0 numpy>=1.21.0 pandas>=1.3.0 plotly>=5.0.0 dash>=2.0.0 flask>=2.0.0 fastapi>=0.68.0 uvicorn>=0.15.0 sqlalchemy>=1.4.0 alembic>=1.7.0"

for %%p in (%PACKAGES%) do (
    call :print_status "Installing %%p..."
    pip install %%p
    if !errorLevel! neq 0 (
        call :print_warning "Failed to install %%p, continuing..."
    ) else (
        call :print_success "%%p installed successfully"
    )
)

call :print_success "Python dependencies installation completed"
goto :eof

REM Function to setup Windows Firewall
:setup_firewall
call :print_step "8" "Setting up Windows Firewall..."
call :print_status "Adding firewall rules for Shabakawy..."

REM Add outbound rules for common services
netsh advfirewall firewall add rule name="Shabakawy DNS Outbound" dir=out action=allow protocol=UDP localport=any remoteport=53
netsh advfirewall firewall add rule name="Shabakawy HTTP Outbound" dir=out action=allow protocol=TCP localport=any remoteport=80
netsh advfirewall firewall add rule name="Shabakawy HTTPS Outbound" dir=out action=allow protocol=TCP localport=any remoteport=443
netsh advfirewall firewall add rule name="Shabakawy SSH Outbound" dir=out action=allow protocol=TCP localport=any remoteport=22

call :print_success "Firewall rules configured"
goto :eof

REM Function to create configuration
:create_config
call :print_step "9" "Creating configuration..."

REM Create config directory
if not exist "%USERPROFILE%\.shabakawy" mkdir "%USERPROFILE%\.shabakawy"

REM Create enhanced configuration
echo [network] > "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo scan_interval = 30 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo packet_capture_timeout = 60 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo max_devices = 100 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo scan_ports = 22,23,25,53,80,110,143,443,993,995,3306,3389,5432,8080 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo network_segments = 192.168.1.0/24,192.168.2.0/24 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo. >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo [security] >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo ddos_threshold = 1000 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo mitm_detection = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo auto_block = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo arp_monitoring = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo mac_spoofing_detection = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo anomaly_detection = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo custom_rules = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo. >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo [router] >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo default_gateway = 192.168.1.1 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo admin_port = 80 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo timeout = 30 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo username = admin >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo password = >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo supported_models = tp-link,netgear,asus,linksys,d-link,belkin,tenda,huawei >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo. >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo [gui] >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo theme = modern >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo auto_refresh = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo notifications = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo animations = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo dark_mode = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo language = en >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo. >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo [monitoring] >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo log_level = INFO >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo log_rotation = daily >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo log_retention = 30 >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo performance_monitoring = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo resource_usage_alerts = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo. >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo [integration] >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo nmap_integration = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo wireshark_integration = true >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo siem_integration = false >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo webhook_notifications = false >> "%USERPROFILE%\.shabakawy\shabakawy.conf"
echo email_alerts = false >> "%USERPROFILE%\.shabakawy\shabakawy.conf"

call :print_success "Enhanced configuration created at %USERPROFILE%\.shabakawy\shabakawy.conf"
goto :eof

REM Function to create executable scripts
:create_executable_scripts
call :print_step "10" "Creating executable scripts..."

REM Create run.bat
echo @echo off > run.bat
echo cd /d "%%~dp0" >> run.bat
echo call venv\Scripts\activate.bat >> run.bat
echo python run.py %%* >> run.bat
echo pause >> run.bat

REM Create run.ps1
echo Set-Location $PSScriptRoot > run.ps1
echo & ".\venv\Scripts\python.exe" ".\run.py" $args >> run.ps1

REM Create enhanced launcher
echo @echo off > launch_shabakawy.bat
echo title Shabakawy Network Security Monitor >> launch_shabakawy.bat
echo color 0A >> launch_shabakawy.bat
echo echo. >> launch_shabakawy.bat
echo echo %BOLD%===============================================%NC% >> launch_shabakawy.bat
echo echo %BOLD%    Shabakawy Network Security Monitor      %NC% >> launch_shabakawy.bat
echo echo %BOLD%===============================================%NC% >> launch_shabakawy.bat
echo echo. >> launch_shabakawy.bat
echo cd /d "%%~dp0" >> launch_shabakawy.bat
echo if not exist "venv\Scripts\python.exe" ^( >> launch_shabakawy.bat
echo     echo Error: Virtual environment not found. >> launch_shabakawy.bat
echo     echo Please run the installer first. >> launch_shabawaky.bat
echo     pause >> launch_shabakawy.bat
echo     exit /b 1 >> launch_shabakawy.bat
echo ^) >> launch_shabakawy.bat
echo echo Starting Shabakawy... >> launch_shabakawy.bat
echo call venv\Scripts\activate.bat >> launch_shabakawy.bat
echo python run.py %%* >> launch_shabakawy.bat
echo pause >> launch_shabakawy.bat

call :print_success "Executable scripts created successfully"
goto :eof

REM Function to create desktop shortcut
:create_desktop_shortcut
call :print_step "11" "Creating desktop shortcut..."

REM Create .bat file for shortcut
echo @echo off > "%USERPROFILE%\Desktop\Launch Shabakawy.bat"
echo cd /d "%PROJECT_ROOT%" >> "%USERPROFILE%\Desktop\Launch Shabakawy.bat"
echo call venv\Scripts\activate.bat >> "%USERPROFILE%\Desktop\Launch Shabakawy.bat"
echo python run.py >> "%USERPROFILE%\Desktop\Launch Shabakawy.bat"
echo pause >> "%USERPROFILE%\Desktop\Launch Shabakawy.bat"

call :print_success "Desktop shortcut created at %USERPROFILE%\Desktop\Launch Shabakawy.bat"
goto :eof

REM Function to run tests
:run_tests
call :print_step "12" "Running installation tests..."

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Test imports
python -c "import PyQt5, scapy, psutil, requests, selenium; print('All Python dependencies are available')" >nul 2>&1
if %errorLevel% equ 0 (
    call :print_success "All Python dependencies are available"
) else (
    call :print_warning "Some Python dependencies may be missing"
)

REM Check if executable exists
if exist "run.bat" (
    call :print_success "Executable scripts are ready"
) else (
    call :print_error "Executable scripts not found"
    exit /b 1
)

call :print_success "Installation tests completed"
goto :eof

REM Function to show completion message
:show_completion
call :print_header "Installation Complete!"
call :print_success "Shabakawy has been successfully installed!"
call :print_status "To run the application:"
call :print_status "  Double-click 'Launch Shabakawy.bat' on your desktop"
call :print_status "  Or run: %PROJECT_ROOT%\run.bat"
call :print_status "  Or use: %PROJECT_ROOT%\venv\Scripts\python.exe run.py"
call :print_status ""
call :print_status "Configuration file: %USERPROFILE%\.shabakawy\shabakawy.conf"
call :print_status ""
call :print_status "For more information, see the README.md file"
goto :eof

REM Main installation function
:main
call :print_header "Shabakawy Enhanced Windows Installer v2.0"

REM Check if running as administrator
call :check_admin
if %errorLevel% neq 0 exit /b 1

REM Check Windows version
call :check_windows_version
if %errorLevel% neq 0 exit /b 1

REM Check system requirements
call :check_system_requirements
if %errorLevel% neq 0 exit /b 1

REM Install Chocolatey
call :install_chocolatey
if %errorLevel% neq 0 exit /b 1

REM Install system dependencies
call :install_system_deps

REM Check Python installation
call :check_python
if %errorLevel% neq 0 exit /b 1

REM Create virtual environment
call :create_virtual_environment
if %errorLevel% neq 0 exit /b 1

REM Install Python dependencies
call :install_python_deps

REM Setup firewall
call :setup_firewall

REM Create configuration
call :create_config

REM Create executable scripts
call :create_executable_scripts

REM Create desktop shortcut
call :create_desktop_shortcut

REM Run tests
call :run_tests

REM Show completion message
call :show_completion

call :print_success "🎉 Installation completed successfully!"
goto :eof

REM Handle command line arguments
if "%1"=="--help" goto :help
if "%1"=="-h" goto :help
if "%1"=="--check" goto :check
if "%1"=="--uninstall" goto :uninstall
if "%1"=="" goto :main

REM Unknown option
call :print_error "Unknown option: %1"
call :print_status "Use --help for usage information"
exit /b 1

:help
echo Usage: %0 [OPTIONS]
echo.
echo Options:
echo   --help, -h     Show this help message
echo   --check        Check if Shabakawy is installed
echo   --uninstall    Remove Shabakawy installation
echo.
echo Examples:
echo   %0                    # Install Shabakawy
echo   %0 --check            # Check installation
echo   %0 --uninstall        # Remove Shabakawy
exit /b 0

:check
call :print_status "Checking Shabakawy installation..."
if exist "venv\Scripts\python.exe" (
    call :print_success "Shabakawy is installed"
    call :run_tests
) else (
    call :print_warning "Shabakawy is not installed"
    exit /b 1
)
exit /b 0

:uninstall
call :print_status "Uninstalling Shabakawy..."
if exist "venv" rmdir /s /q venv
if exist "run.bat" del run.bat
if exist "run.ps1" del run.ps1
if exist "launch_shabakawy.bat" del launch_shabakawy.bat
if exist "%USERPROFILE%\Desktop\Launch Shabakawy.bat" del "%USERPROFILE%\Desktop\Launch Shabakawy.bat"
if exist "%USERPROFILE%\.shabakawy" rmdir /s /q "%USERPROFILE%\.shabakawy"
call :print_success "Shabakawy uninstalled successfully"
exit /b 0

REM Start main installation
goto :main
