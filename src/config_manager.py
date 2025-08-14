#!/usr/bin/env python3
"""
Shabakawy Configuration Manager
Handles application configuration, settings, and user preferences
"""

import os
import json
import logging
from typing import Dict, Any, Optional
from pathlib import Path

class ConfigManager:
    """Manages Shabakawy application configuration"""
    
    def __init__(self):
        self.config_dir = Path.home() / '.shabakawy'
        self.config_file = self.config_dir / 'shabakawy.conf'
        self.log_file = self.config_dir / 'shabakawy_backend.log'
        
        # Ensure config directory exists
        self.config_dir.mkdir(exist_ok=True)
        
        # Setup logging
        self.setup_logging()
        
        # Load configuration
        self.config = self.load_config()
        
    def setup_logging(self):
        """Setup application logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_file),
                logging.StreamHandler()
            ]
        )
        
    def get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            'network': {
                'scan_interval': 30,
                'packet_capture_timeout': 60,
                'max_devices': 100,
                'auto_scan': True,
                'scan_ports': [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 3306, 5432, 8080]
            },
            'security': {
                'ddos_threshold': 1000,
                'mitm_detection': True,
                'auto_block': True,
                'threat_scanning': True,
                'packet_analysis': True,
                'anomaly_detection': True
            },
            'router': {
                'default_gateway': '192.168.1.1',
                'admin_port': 80,
                'timeout': 30,
                'username': 'admin',
                'password': '',
                'auto_connect': False,
                'supported_models': ['tp-link', 'netgear', 'asus', 'linksys', 'd-link', 'belkin', 'tenda', 'huawei']
            },
            'gui': {
                'theme': 'dark',
                'auto_refresh': True,
                'notifications': True,
                'language': 'en',
                'dashboard_layout': 'default'
            },
            'system': {
                'log_level': 'INFO',
                'max_log_size': 10485760,  # 10MB
                'backup_enabled': True,
                'update_check': True
            }
        }
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    content = f.read().strip()
                    if not content:
                        # Empty file, create default config
                        config = self.get_default_config()
                        self.save_config(config)
                        logging.info("Empty config file, created default configuration")
                        return config
                    
                    try:
                        config = json.loads(content)
                        # Merge with default config to ensure all keys exist
                        default_config = self.get_default_config()
                        merged_config = self.merge_configs(default_config, config)
                        logging.info("Configuration loaded successfully")
                        return merged_config
                    except json.JSONDecodeError as e:
                        logging.error(f"Invalid JSON in config file: {e}")
                        logging.info("Creating new default configuration")
                        config = self.get_default_config()
                        self.save_config(config)
                        return config
            else:
                # Create default config file
                config = self.get_default_config()
                self.save_config(config)
                logging.info("Default configuration created")
                return config
        except Exception as e:
            logging.error(f"Error loading configuration: {e}")
            return self.get_default_config()
    
    def merge_configs(self, default: Dict[str, Any], user: Dict[str, Any]) -> Dict[str, Any]:
        """Merge user config with default config"""
        merged = default.copy()
        
        def deep_merge(d1, d2):
            for key, value in d2.items():
                if key in d1 and isinstance(d1[key], dict) and isinstance(value, dict):
                    deep_merge(d1[key], value)
                else:
                    d1[key] = value
        
        deep_merge(merged, user)
        return merged
    
    def save_config(self, config: Dict[str, Any]) -> bool:
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            logging.info("Configuration saved successfully")
            return True
        except Exception as e:
            logging.error(f"Error saving configuration: {e}")
            return False
    
    def update_config(self, section: str, key: str, value: Any) -> bool:
        """Update a specific configuration value"""
        try:
            if section in self.config and key in self.config[section]:
                self.config[section][key] = value
                return self.save_config(self.config)
            else:
                logging.warning(f"Configuration section '{section}' or key '{key}' not found")
                return False
        except Exception as e:
            logging.error(f"Error updating configuration: {e}")
            return False
    
    def get_config(self, section: str, key: str, default: Any = None) -> Any:
        """Get a configuration value"""
        try:
            return self.config.get(section, {}).get(key, default)
        except Exception as e:
            logging.error(f"Error getting configuration: {e}")
            return default
    
    def get_section(self, section: str) -> Dict[str, Any]:
        """Get a configuration section"""
        try:
            return self.config.get(section, {})
        except Exception as e:
            logging.error(f"Error getting configuration section: {e}")
            return {}
    
    def validate_config(self) -> bool:
        """Validate configuration values"""
        try:
            # Basic validation
            if not isinstance(self.config.get('network', {}).get('scan_interval'), int):
                return False
            if not isinstance(self.config.get('security', {}).get('ddos_threshold'), int):
                return False
            return True
        except Exception as e:
            logging.error(f"Configuration validation error: {e}")
            return False
    
    def reset_to_defaults(self) -> bool:
        """Reset configuration to defaults"""
        try:
            self.config = self.get_default_config()
            return self.save_config(self.config)
        except Exception as e:
            logging.error(f"Error resetting configuration: {e}")
            return False
