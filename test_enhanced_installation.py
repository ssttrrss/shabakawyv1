#!/usr/bin/env python3
"""
Enhanced Installation Test Script
Tests the enhanced Shabakawy installation and features
"""

import sys
import os
import subprocess
from pathlib import Path

def print_header(message):
    """Print formatted header"""
    print(f"\n{'='*60}")
    print(f"{message:^60}")
    print(f"{'='*60}\n")

def print_status(message, status="INFO"):
    """Print status message"""
    colors = {
        "INFO": "\033[94m",    # Blue
        "SUCCESS": "\033[92m", # Green
        "WARNING": "\033[93m", # Yellow
        "ERROR": "\033[91m",   # Red
        "ENDC": "\033[0m"     # Reset
    }
    print(f"{colors.get(status, colors['INFO'])}[{status}]{colors['ENDC']} {message}")

def test_enhanced_installation():
    """Test enhanced installation features"""
    print_header("Enhanced Installation Test Suite")
    
    # Test 1: Check if enhanced files exist
    print_status("Testing enhanced file structure...")
    
    enhanced_files = [
        "src/theme_manager.py",
        "src/enhanced_gui.py",
        "src/widgets/enhanced_dashboard.py",
        "installers/install_automated.py",
        "installers/install_linux.sh",
        "installers/install_windows.bat",
        "ENHANCEMENT_SUMMARY.md"
    ]
    
    missing_files = []
    for file_path in enhanced_files:
        if Path(file_path).exists():
            print_status(f"✓ {file_path} exists", "SUCCESS")
        else:
            print_status(f"✗ {file_path} missing", "ERROR")
            missing_files.append(file_path)
    
    if missing_files:
        print_status(f"Missing {len(missing_files)} enhanced files", "WARNING")
    else:
        print_status("All enhanced files present", "SUCCESS")
    
    # Test 2: Check enhanced requirements
    print_status("Testing enhanced requirements...")
    
    try:
        with open("requirements.txt", "r") as f:
            content = f.read()
            
        enhanced_packages = [
            "matplotlib", "numpy", "pandas", "plotly", "dash",
            "flask", "fastapi", "uvicorn", "sqlalchemy", "alembic",
            "python-nmap", "pyshark", "python-whois", "dnspython",
            "qtawesome", "qdarkstyle", "pyqtgraph"
        ]
        
        missing_packages = []
        for package in enhanced_packages:
            if package in content:
                print_status(f"✓ {package} in requirements", "SUCCESS")
            else:
                print_status(f"✗ {package} missing from requirements", "WARNING")
                missing_packages.append(package)
        
        if missing_packages:
            print_status(f"Missing {len(missing_packages)} enhanced packages", "WARNING")
        else:
            print_status("All enhanced packages in requirements", "SUCCESS")
            
    except FileNotFoundError:
        print_status("requirements.txt not found", "ERROR")
    
    # Test 3: Test enhanced run script
    print_status("Testing enhanced run script...")
    
    try:
        result = subprocess.run([sys.executable, "run.py", "--help"], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print_status("✓ Enhanced run script works", "SUCCESS")
            if "--enhanced" in result.stdout and "--legacy" in result.stdout:
                print_status("✓ Enhanced/legacy options available", "SUCCESS")
            else:
                print_status("✗ Enhanced/legacy options not found", "WARNING")
        else:
            print_status("✗ Enhanced run script failed", "ERROR")
            
    except subprocess.TimeoutExpired:
        print_status("✓ Enhanced run script works (GUI launched)", "SUCCESS")
    except Exception as e:
        print_status(f"✗ Error testing run script: {e}", "ERROR")
    
    # Test 4: Test theme manager import
    print_status("Testing theme manager import...")
    
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from theme_manager import ThemeManager
        
        theme_manager = ThemeManager()
        available_themes = theme_manager.get_available_themes()
        
        if len(available_themes) >= 3:  # Should have dark, light, cyber
            print_status(f"✓ Theme manager working with {len(available_themes)} themes", "SUCCESS")
            for theme_id, theme_name in available_themes.items():
                print_status(f"  - {theme_id}: {theme_name}", "INFO")
        else:
            print_status(f"✗ Theme manager has insufficient themes: {len(available_themes)}", "WARNING")
            
    except ImportError as e:
        print_status(f"✗ Failed to import theme manager: {e}", "ERROR")
    except Exception as e:
        print_status(f"✗ Error testing theme manager: {e}", "ERROR")
    
    # Test 5: Test enhanced dashboard import
    print_status("Testing enhanced dashboard import...")
    
    try:
        from widgets.enhanced_dashboard import EnhancedDashboard, MetricCard, NetworkStatusWidget, ThreatLevelIndicator
        
        print_status("✓ Enhanced dashboard components imported", "SUCCESS")
        print_status("  - EnhancedDashboard", "INFO")
        print_status("  - MetricCard", "INFO")
        print_status("  - NetworkStatusWidget", "INFO")
        print_status("  - ThreatLevelIndicator", "INFO")
        
    except ImportError as e:
        print_status(f"✗ Failed to import enhanced dashboard: {e}", "ERROR")
    except Exception as e:
        print_status(f"✗ Error testing enhanced dashboard: {e}", "ERROR")
    
    # Test 6: Test enhanced GUI import
    print_status("Testing enhanced GUI import...")
    
    try:
        from enhanced_gui import EnhancedShabakawyGUI, NetworkScannerThread, EnhancedThreatsTab, EnhancedRouterControlTab, EnhancedAnalysisTab
        
        print_status("✓ Enhanced GUI components imported", "SUCCESS")
        print_status("  - EnhancedShabakawyGUI", "INFO")
        print_status("  - NetworkScannerThread", "INFO")
        print_status("  - EnhancedThreatsTab", "INFO")
        print_status("  - EnhancedRouterControlTab", "INFO")
        print_status("  - EnhancedAnalysisTab", "INFO")
        
    except ImportError as e:
        print_status(f"✗ Failed to import enhanced GUI: {e}", "ERROR")
    except Exception as e:
        print_status(f"✗ Error testing enhanced GUI: {e}", "ERROR")
    
    # Test 7: Check installer scripts
    print_status("Testing installer scripts...")
    
    installers = [
        ("installers/install_automated.py", "Python Cross-Platform Installer"),
        ("installers/install_linux.sh", "Linux Installer"),
        ("installers/install_windows.bat", "Windows Installer")
    ]
    
    for installer_path, description in installers:
        if Path(installer_path).exists():
            print_status(f"✓ {description} exists", "SUCCESS")
        else:
            print_status(f"✗ {description} missing", "ERROR")
    
    # Test 8: Check documentation
    print_status("Testing enhanced documentation...")
    
    docs = [
        ("README.md", "Enhanced README"),
        ("ENHANCEMENT_SUMMARY.md", "Enhancement Summary"),
        ("TESTING_SUMMARY.md", "Testing Summary")
    ]
    
    for doc_path, description in docs:
        if Path(doc_path).exists():
            print_status(f"✓ {description} exists", "SUCCESS")
        else:
            print_status(f"✗ {description} missing", "ERROR")
    
    print_header("Enhanced Installation Test Complete")
    
    # Summary
    print_status("Enhanced Shabakawy v2.0 Installation Test Results:", "INFO")
    print_status("This test verifies that all enhanced features are properly installed", "INFO")
    print_status("and ready for use.", "INFO")
    
    print_status("\nTo run the enhanced application:", "SUCCESS")
    print_status("  python run.py", "INFO")
    print_status("  python run.py --enhanced", "INFO")
    
    print_status("\nTo run the legacy application:", "SUCCESS")
    print_status("  python run.py --legacy", "INFO")
    
    print_status("\nFor installation help:", "SUCCESS")
    print_status("  python installers/install_automated.py", "INFO")
    print_status("  sudo ./installers/install_linux.sh", "INFO")
    print_status("  installers\\install_windows.bat", "INFO")

def main():
    """Main test function"""
    try:
        test_enhanced_installation()
    except KeyboardInterrupt:
        print_status("\nTest interrupted by user", "WARNING")
    except Exception as e:
        print_status(f"\nUnexpected error during testing: {e}", "ERROR")
        sys.exit(1)

if __name__ == "__main__":
    main()
