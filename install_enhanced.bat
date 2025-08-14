@echo off
REM Shabakawy Enhanced v3.0.0 Windows Installation Script
REM Professional Network Security Monitor

echo.
echo ================================
echo Shabakawy Enhanced v3.0.0 Installation
echo ================================
echo Professional Network Security Monitor with Modern Web Interface
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Administrator privileges detected
) else (
    echo Warning: This script may require administrator privileges for some operations
    echo.
)

REM Check Windows version
for /f "tokens=4-5 delims=. " %%i in ('ver') do set VERSION=%%i.%%j
echo Detected Windows version: %VERSION%
echo.

REM Check system requirements
echo Checking system requirements...
echo.

REM Check Python
python --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ Python found
    python --version
) else (
    echo ❌ Python not found
    echo Installing Python...
    
    REM Try to install Python using winget
    winget install Python.Python.3.11 >nul 2>&1
    if %errorLevel% == 0 (
        echo ✓ Python installed via winget
    ) else (
        echo ❌ Failed to install Python via winget
        echo Please install Python manually from https://python.org
        echo.
        pause
        exit /b 1
    )
)

REM Check Node.js
node --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ Node.js found
    node --version
) else (
    echo ❌ Node.js not found
    echo Installing Node.js...
    
    REM Try to install Node.js using winget
    winget install OpenJS.NodeJS >nul 2>&1
    if %errorLevel% == 0 (
        echo ✓ Node.js installed via winget
    ) else (
        echo ❌ Failed to install Node.js via winget
        echo Please install Node.js manually from https://nodejs.org
        echo.
        pause
        exit /b 1
    )
)

REM Check npm
npm --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ npm found
    npm --version
) else (
    echo ❌ npm not found
    echo Please ensure npm is properly installed with Node.js
    echo.
    pause
    exit /b 1
)

echo.
echo ✓ System requirements met
echo.

REM Create Python virtual environment
echo Creating Python virtual environment...
if exist venv (
    echo Removing existing virtual environment...
    rmdir /s /q venv
)

python -m venv venv
if %errorLevel% == 0 (
    echo ✓ Virtual environment created
) else (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment and install Python dependencies
echo Installing Python dependencies...
call venv\Scripts\activate.bat
if %errorLevel% == 0 (
    echo ✓ Virtual environment activated
) else (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
python -m pip install --upgrade pip
if %errorLevel% == 0 (
    echo ✓ pip upgraded
) else (
    echo ❌ Failed to upgrade pip
)

REM Install Python dependencies
pip install -r requirements_enhanced.txt
if %errorLevel% == 0 (
    echo ✓ Python dependencies installed
) else (
    echo ❌ Failed to install Python dependencies
    echo.
    pause
    exit /b 1
)

REM Install Node.js dependencies
echo Installing Node.js dependencies...
npm install
if %errorLevel% == 0 (
    echo ✓ Node.js dependencies installed
) else (
    echo ❌ Failed to install Node.js dependencies
    echo.
    pause
    exit /b 1
)

REM Build the application
echo Building application...
npm run build
if %errorLevel% == 0 (
    echo ✓ Application built successfully
) else (
    echo ❌ Failed to build application
    echo.
    pause
    exit /b 1
)

REM Create configuration directory
echo Creating configuration directory...
if not exist "%USERPROFILE%\.shabakawy" (
    mkdir "%USERPROFILE%\.shabakawy"
    echo ✓ Configuration directory created
) else (
    echo ✓ Configuration directory already exists
)

REM Create Windows batch files for running the application
echo Creating Windows launcher scripts...

REM Development launcher
echo @echo off > run_enhanced_dev.bat
echo REM Shabakawy Enhanced v3.0.0 Development Launcher >> run_enhanced_dev.bat
echo echo Starting Shabakawy Enhanced v3.0.0 in development mode... >> run_enhanced_dev.bat
echo echo شبكتك في الحفظ والصون - Your Network in Safety and Protection >> run_enhanced_dev.bat
echo echo. >> run_enhanced_dev.bat
echo call venv\Scripts\activate.bat >> run_enhanced_dev.bat
echo start "Backend Server" cmd /k "python src\backend_server.py" >> run_enhanced_dev.bat
echo timeout /t 3 /nobreak >nul >> run_enhanced_dev.bat
echo start "Frontend Server" cmd /k "npm start" >> run_enhanced_dev.bat
echo echo. >> run_enhanced_dev.bat
echo echo Development servers started! >> run_enhanced_dev.bat
echo echo Backend: http://localhost:5000 >> run_enhanced_dev.bat
echo echo Frontend: http://localhost:3000 >> run_enhanced_dev.bat
echo echo. >> run_enhanced_dev.bat
echo pause >> run_enhanced_dev.bat

REM Production launcher
echo @echo off > run_enhanced.bat
echo REM Shabakawy Enhanced v3.0.0 Production Launcher >> run_enhanced.bat
echo echo Starting Shabakawy Enhanced v3.0.0... >> run_enhanced.bat
echo echo شبكتك في الحفظ والصون - Your Network in Safety and Protection >> run_enhanced.bat
echo echo. >> run_enhanced.bat
echo call venv\Scripts\activate.bat >> run_enhanced.bat
echo start "Backend Server" cmd /k "python src\backend_server.py" >> run_enhanced.bat
echo timeout /t 3 /nobreak >nul >> run_enhanced.bat
echo start "Electron App" cmd /k "npm run electron" >> run_enhanced.bat
echo echo. >> run_enhanced.bat
echo echo Application started! >> run_enhanced.bat
echo echo. >> run_enhanced.bat
echo pause >> run_enhanced.bat

echo ✓ Windows launcher scripts created
echo.

REM Create desktop shortcut
echo Creating desktop shortcut...
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "%USERPROFILE%\Desktop\Shabakawy Enhanced.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%CD%\run_enhanced.bat" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%CD%" >> CreateShortcut.vbs
echo oLink.Description = "Shabakawy Enhanced - Network Security Monitor" >> CreateShortcut.vbs
echo oLink.IconLocation = "%CD%\public\favicon.ico" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs

cscript //nologo CreateShortcut.vbs
if %errorLevel% == 0 (
    echo ✓ Desktop shortcut created
) else (
    echo ❌ Failed to create desktop shortcut
)

REM Clean up VBS file
del CreateShortcut.vbs >nul 2>&1

REM Configure Windows Firewall
echo Configuring Windows Firewall...
netsh advfirewall firewall add rule name="Shabakawy Backend" dir=in action=allow protocol=TCP localport=5000 >nul 2>&1
netsh advfirewall firewall add rule name="Shabakawy Frontend" dir=in action=allow protocol=TCP localport=3000 >nul 2>&1
echo ✓ Firewall rules configured

echo.
echo ================================
echo Installation Complete!
echo ================================
echo.
echo 🚀 Shabakawy Enhanced v3.0.0 has been successfully installed!
echo.
echo 📋 Available launchers:
echo • run_enhanced.bat - Production mode with Electron
echo • run_enhanced_dev.bat - Development mode with web interface
echo.
echo 🌐 Quick Start:
echo 1. Double-click run_enhanced_dev.bat for development
echo 2. Open http://localhost:3000 in your browser
echo 3. Or use run_enhanced.bat for desktop application
echo.
echo 📁 Configuration: %USERPROFILE%\.shabakawy\
echo 📊 Logs: %USERPROFILE%\.shabakawy\shabakawy_backend.log
echo.
echo 🔧 Testing:
echo Run: python test_comprehensive.py
echo.
echo شبكتك في الحفظ والصون - Your Network in Safety and Protection
echo.
pause
