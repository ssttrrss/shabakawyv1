#!/usr/bin/env python3
"""
Enhanced Shabakawy Application Test Script
Tests the enhanced v3.0.0 installation and functionality
"""

import os
import sys
import subprocess
import requests
import time

def print_header(title):
    print(f"\n{'='*50}")
    print(f" {title}")
    print(f"{'='*50}")

def print_success(message):
    print(f"✅ {message}")

def print_error(message):
    print(f"❌ {message}")

def print_info(message):
    print(f"ℹ️ {message}")

def test_file_structure():
    """Test if all enhanced files exist"""
    print_header("Testing Enhanced File Structure")
    
    required_files = [
        'package.json',
        'tailwind.config.js',
        'postcss.config.js',
        'src/App.js',
        'src/index.js',
        'src/index.css',
        'src/context/AppContext.js',
        'src/hooks/useSystemInfo.js',
        'src/components/LoadingScreen.js',
        'src/components/Sidebar.js',
        'src/components/Header.js',
        'src/pages/Dashboard.js',
        'src/pages/NetworkScanner.js',
        'src/pages/RouterControl.js',
        'src/pages/SecurityAnalysis.js',
        'src/pages/Settings.js',
        'src/backend_server.py',
        'electron/main.js',
        'electron/preload.js',
        'public/index.html',
        'run_enhanced.sh',
        'run_enhanced_dev.sh',
        'install_enhanced.sh',
        'requirements_enhanced.txt'
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print_success(f"Found: {file_path}")
        else:
            print_error(f"Missing: {file_path}")
            missing_files.append(file_path)
    
    if missing_files:
        print_error(f"Missing {len(missing_files)} files")
        return False
    else:
        print_success("All enhanced files present")
        return True

def test_dependencies():
    """Test if enhanced dependencies are installed"""
    print_header("Testing Enhanced Dependencies")
    
    # Test Python dependencies
    try:
        import flask
        print_success("Flask installed")
    except ImportError:
        print_error("Flask not installed")
        return False
    
    try:
        import flask_cors
        print_success("Flask-CORS installed")
    except ImportError:
        print_error("Flask-CORS not installed")
        return False
    
    try:
        import flask_socketio
        print_success("Flask-SocketIO installed")
    except ImportError:
        print_error("Flask-SocketIO not installed")
        return False
    
    # Test Node.js dependencies
    if os.path.exists('node_modules'):
        print_success("Node.js dependencies installed")
    else:
        print_error("Node.js dependencies not installed")
        return False
    
    return True

def test_build():
    """Test if the application builds successfully"""
    print_header("Testing Application Build")
    
    if os.path.exists('build'):
        print_success("Application built successfully")
        return True
    else:
        print_info("Build directory not found, building application...")
        try:
            result = subprocess.run(['npm', 'run', 'build'], 
                                  capture_output=True, text=True, timeout=120)
            if result.returncode == 0:
                print_success("Application built successfully")
                return True
            else:
                print_error(f"Build failed: {result.stderr}")
                return False
        except subprocess.TimeoutExpired:
            print_error("Build timed out")
            return False
        except Exception as e:
            print_error(f"Build error: {e}")
            return False

def test_react_server():
    """Test if React development server is accessible"""
    print_header("Testing React Development Server")
    
    try:
        response = requests.get('http://localhost:3000', timeout=10)
        if response.status_code == 200:
            print_success("React development server accessible")
            return True
        else:
            print_error(f"React server returned status: {response.status_code}")
            return False
    except requests.exceptions.RequestException:
        print_info("React development server not running")
        print_info("To start it, run: npm start")
        return False

def test_backend_server():
    """Test if Python backend server is accessible"""
    print_header("Testing Python Backend Server")
    
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=10)
        if response.status_code == 200:
            print_success("Python backend server accessible")
            return True
        else:
            print_error(f"Backend server returned status: {response.status_code}")
            return False
    except requests.exceptions.RequestException:
        print_info("Python backend server not running")
        print_info("To start it: if venv exists, run '. venv/bin/activate && python src/backend_server.py'; otherwise 'python3 src/backend_server.py'")
        return False

def test_executable_scripts():
    """Test if executable scripts are working"""
    print_header("Testing Executable Scripts")
    
    scripts = ['run_enhanced.sh', 'run_enhanced_dev.sh']
    
    for script in scripts:
        if os.path.exists(script):
            if os.access(script, os.X_OK):
                print_success(f"{script} is executable")
            else:
                print_error(f"{script} is not executable")
                return False
        else:
            print_error(f"{script} not found")
            return False
    
    return True

def main():
    """Main test function"""
    print_header("Shabakawy Enhanced v3.0.0 Test Suite")
    print("Testing the enhanced installation and functionality...")
    
    tests = [
        ("File Structure", test_file_structure),
        ("Dependencies", test_dependencies),
        ("Application Build", test_build),
        ("React Server", test_react_server),
        ("Backend Server", test_backend_server),
        ("Executable Scripts", test_executable_scripts)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print_error(f"{test_name} test failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    print_header("Test Results Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print_success("All tests passed! Enhanced Shabakawy is ready to use.")
        print("\n🚀 To run the enhanced application:")
        print("• Development mode: ./run_enhanced_dev.sh")
        print("• Production mode: ./run_enhanced_dev.sh")
        print("• Web interface: Open http://localhost:3000 in your browser")
    else:
        print_error("Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("• Run: ./install_enhanced.sh to reinstall")
        print("• Check: npm install for Node.js dependencies")
        print("• Verify: source venv/bin/activate && pip install -r requirements_enhanced.txt")

if __name__ == "__main__":
    main()
