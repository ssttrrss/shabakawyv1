#!/usr/bin/env python3
"""
Shabakawy Project Test Script
Tests basic functionality without requiring GUI
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing module imports...")
    
    try:
        import utils
        print("✓ utils module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import utils: {e}")
        return False
    
    try:
        import network
        print("✓ network module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import network: {e}")
        return False
    
    try:
        import router
        print("✓ router module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import router: {e}")
        return False
    
    try:
        import gui
        print("✓ gui module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import gui: {e}")
        return False
    
    return True

def test_utils():
    """Test utility functions"""
    print("\nTesting utility functions...")
    
    try:
        from utils import get_platform_info, is_linux, is_windows
        
        # Test platform detection
        platform_info = get_platform_info()
        print(f"✓ Platform info: {platform_info['system']} {platform_info['release']}")
        
        # Test OS detection
        if is_linux():
            print("✓ Linux detection working")
        elif is_windows():
            print("✓ Windows detection working")
        else:
            print("✓ OS detection working")
        
        return True
        
    except Exception as e:
        print(f"✗ Utility functions test failed: {e}")
        return False

def test_network_scanner():
    """Test network scanner functionality"""
    print("\nTesting network scanner...")
    
    try:
        from network import NetworkScanner, NetworkDevice, SecurityThreat
        
        # Create a test configuration
        config = {
            "ddos_threshold": "1000",
            "mitm_detection": "true",
            "auto_block": "true"
        }
        
        # Create scanner instance
        scanner = NetworkScanner(config)
        print("✓ NetworkScanner created successfully")
        
        # Test basic methods
        summary = scanner.get_network_summary()
        print(f"✓ Network summary: {summary['total_devices']} devices")
        
        return True
        
    except Exception as e:
        print(f"✗ Network scanner test failed: {e}")
        return False

def test_router_controller():
    """Test router controller functionality"""
    print("\nTesting router controller...")
    
    try:
        from router import RouterController, RouterDevice
        
        # Create a test configuration
        config = {
            "default_gateway": "192.168.1.1",
            "admin_port": "80",
            "timeout": "30"
        }
        
        # Create router controller instance
        router_ctrl = RouterController(config)
        print("✓ RouterController created successfully")
        
        # Test status method
        status = router_ctrl.get_status()
        print(f"✓ Router status: {status['connected']}")
        
        return True
        
    except Exception as e:
        print(f"✗ Router controller test failed: {e}")
        return False

def test_dependencies():
    """Test if required dependencies are available"""
    print("\nTesting dependencies...")
    
    dependencies = [
        ("PyQt5", "GUI framework"),
        ("scapy", "Packet manipulation"),
        ("psutil", "System utilities"),
        ("requests", "HTTP requests"),
        ("selenium", "Browser automation")
    ]
    
    all_available = True
    
    for package, description in dependencies:
        try:
            if package == "PyQt5":
                import PyQt5
            else:
                __import__(package.lower().replace("-", "_"))
            print(f"✓ {package} ({description}) - Available")
        except ImportError:
            print(f"✗ {package} ({description}) - Not available")
            all_available = False
    
    return all_available

def main():
    """Main test function"""
    print("=" * 50)
    print("Shabakawy Project Test Suite")
    print("=" * 50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Utility Functions", test_utils),
        ("Network Scanner", test_network_scanner),
        ("Router Controller", test_router_controller),
        ("Dependencies", test_dependencies)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            if test_func():
                passed += 1
                print(f"✓ {test_name} passed")
            else:
                print(f"✗ {test_name} failed")
        except Exception as e:
            print(f"✗ {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The project is ready to run.")
        print("\nTo run the full application:")
        print("python3 run.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\nTo install missing dependencies:")
        print("pip install -r requirements.txt")
    
    print("=" * 50)
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
