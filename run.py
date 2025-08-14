#!/usr/bin/env python3
"""
Shabakawy Enhanced Main Entry Point
Network Security Monitor Application with Enhanced GUI
"""

import sys
import os
import argparse

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main entry point for Shabakawy"""
    parser = argparse.ArgumentParser(description="Shabakawy Network Security Monitor")
    parser.add_argument("--enhanced", "-e", action="store_true", 
                       help="Use enhanced GUI (default)")
    parser.add_argument("--legacy", "-l", action="store_true", 
                       help="Use legacy GUI")
    parser.add_argument("--version", "-v", action="version", version="Shabakawy Enhanced v2.0.0")
    
    args = parser.parse_args()
    
    # Default to enhanced GUI unless legacy is specified
    use_enhanced = not args.legacy
    
    try:
        if use_enhanced:
            print("Starting Shabakawy Enhanced GUI...")
            from src.enhanced_gui import main as enhanced_main
            enhanced_main()
        else:
            print("Starting Shabakawy Legacy GUI...")
            from src.gui import main as gui_main
            gui_main()
    except ImportError as e:
        print(f"Error importing required modules: {e}")
        print("Please install required dependencies:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting Shabakawy: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
