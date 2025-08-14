#!/usr/bin/env python3
"""
Shabakawy Enhanced GUI
Modern, interactive GUI with enhanced features and animations
"""

import sys
import os
import time
import logging
from typing import Dict, List, Optional
from datetime import datetime

try:
    from PyQt5.QtWidgets import (
        QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QPushButton, QTableWidget, QTableWidgetItem, QTextEdit, QLineEdit,
        QComboBox, QSpinBox, QProgressBar, QGroupBox, QGridLayout, QMessageBox,
        QCheckBox, QSlider, QSplitter, QFrame, QScrollArea, QSizePolicy,
        QMenuBar, QMenu, QAction, QStatusBar, QToolBar, QDockWidget, QListWidget,
        QListWidgetItem, QTreeWidget, QTreeWidgetItem, QHeaderView
    )
    from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal, QSize, QPropertyAnimation, QEasingCurve
    from PyQt5.QtGui import QFont, QPalette, QColor, QIcon, QPixmap, QKeySequence
    PYQT5_AVAILABLE = True
except ImportError:
    PYQT5_AVAILABLE = False
    logging.error("PyQt5 not available. GUI will not work.")

# Import local modules
from utils import load_config, get_system_info, get_network_interfaces
from network import NetworkScanner, NetworkDevice, SecurityThreat
from router import RouterController
from theme_manager import ThemeManager
from widgets.enhanced_dashboard import EnhancedDashboard

class NetworkScannerThread(QThread):
    """Thread for running network scanner in background"""
    devices_updated = pyqtSignal(dict)
    threats_updated = pyqtSignal(list)
    status_updated = pyqtSignal(dict)
    
    def __init__(self, scanner: NetworkScanner):
        super().__init__()
        self.scanner = scanner
        self.running = False
    
    def run(self):
        """Main thread loop"""
        self.running = True
        
        def update_callback(devices, threats):
            if self.running:
                self.devices_updated.emit(devices)
                self.threats_updated.emit(threats)
                self.status_updated.emit(self.scanner.get_network_summary())
        
        self.scanner.start_scanning(update_callback)
    
    def stop(self):
        """Stop the scanner thread"""
        self.running = False
        self.scanner.stop_scanning()

class EnhancedThreatsTab(QWidget):
    """Enhanced threats and alerts tab with modern design"""
    
    def __init__(self, scanner: NetworkScanner):
        super().__init__()
        self.scanner = scanner
        self.init_ui()
    
    def init_ui(self):
        """Initialize the threats UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Security Threats & Alerts")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            font-size: 20px; 
            font-weight: bold; 
            color: #2E86AB; 
            margin: 15px 0;
        """)
        layout.addWidget(header)
        
        # Statistics bar
        stats_layout = QHBoxLayout()
        
        self.total_threats_label = QLabel("Total Threats: 0")
        self.total_threats_label.setStyleSheet("font-weight: bold; color: #DC3545; padding: 8px;")
        
        self.active_threats_label = QLabel("Active Threats: 0")
        self.active_threats_label.setStyleSheet("font-weight: bold; color: #FFC107; padding: 8px;")
        
        self.mitigated_threats_label = QLabel("Mitigated: 0")
        self.mitigated_threats_label.setStyleSheet("font-weight: bold; color: #28A745; padding: 8px;")
        
        stats_layout.addWidget(self.total_threats_label)
        stats_layout.addWidget(self.active_threats_label)
        stats_layout.addWidget(self.mitigated_threats_label)
        stats_layout.addStretch()
        
        layout.addLayout(stats_layout)
        
        # Threats Table
        self.threats_table = QTableWidget()
        self.threats_table.setColumnCount(7)
        self.threats_table.setHorizontalHeaderLabels([
            "Time", "Type", "Severity", "Source IP", "Source MAC", "Description", "Status"
        ])
        
        # Set table properties
        self.threats_table.setAlternatingRowColors(True)
        self.threats_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.threats_table.setSortingEnabled(True)
        self.threats_table.setWordWrap(True)
        
        # Style the table
        self.threats_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #ddd;
                background-color: white;
                alternate-background-color: #f9f9f9;
                border: 1px solid #ddd;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #2E86AB;
                color: white;
                padding: 10px;
                border: 1px solid #ddd;
                font-weight: bold;
                border-radius: 4px;
            }
        """)
        
        # Set column widths
        header = self.threats_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Time
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)  # Type
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)  # Severity
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)  # Source IP
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Source MAC
        header.setSectionResizeMode(5, QHeaderView.Stretch)           # Description
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)  # Status
        
        layout.addWidget(self.threats_table)
        
        # Control Buttons
        button_layout = QHBoxLayout()
        
        self.clear_btn = QPushButton("Clear All Threats")
        self.clear_btn.setProperty("class", "warning")
        self.clear_btn.clicked.connect(self.clear_threats)
        
        self.export_btn = QPushButton("Export Threats")
        self.export_btn.setProperty("class", "secondary")
        self.export_btn.clicked.connect(self.export_threats)
        
        self.mitigate_btn = QPushButton("Mitigate Selected")
        self.mitigate_btn.setProperty("class", "success")
        self.mitigate_btn.clicked.connect(self.mitigate_selected)
        
        button_layout.addWidget(self.clear_btn)
        button_layout.addWidget(self.export_btn)
        button_layout.addWidget(self.mitigate_btn)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def update_threats(self, threats: List[SecurityThreat]):
        """Update threats table"""
        self.threats_table.setRowCount(len(threats))
        
        # Update statistics
        total_threats = len(threats)
        active_threats = sum(1 for t in threats if not t.mitigated)
        mitigated_threats = sum(1 for t in threats if t.mitigated)
        
        self.total_threats_label.setText(f"Total Threats: {total_threats}")
        self.active_threats_label.setText(f"Active Threats: {active_threats}")
        self.mitigated_threats_label.setText(f"Mitigated: {mitigated_threats}")
        
        for row, threat in enumerate(threats):
            # Time
            time_item = QTableWidgetItem(threat.timestamp.strftime("%H:%M:%S"))
            self.threats_table.setItem(row, 0, time_item)
            
            # Type
            type_item = QTableWidgetItem(threat.threat_type.upper())
            self.threats_table.setItem(row, 1, type_item)
            
            # Severity
            severity_item = QTableWidgetItem(threat.severity.upper())
            severity_item.setBackground(self.get_severity_color(threat.severity))
            self.threats_table.setItem(row, 2, severity_item)
            
            # Source IP
            ip_item = QTableWidgetItem(threat.source_ip)
            self.threats_table.setItem(row, 3, ip_item)
            
            # Source MAC
            mac_item = QTableWidgetItem(threat.source_mac)
            self.threats_table.setItem(row, 4, mac_item)
            
            # Description
            desc_item = QTableWidgetItem(threat.description)
            self.threats_table.setItem(row, 5, desc_item)
            
            # Status
            status = "Active" if not threat.mitigated else "Mitigated"
            status_item = QTableWidgetItem(status)
            if threat.mitigated:
                status_item.setBackground(QColor(40, 167, 69, 100))
            else:
                status_item.setBackground(QColor(220, 53, 69, 100))
            self.threats_table.setItem(row, 6, status_item)
    
    def get_severity_color(self, severity: str) -> QColor:
        """Get color for threat severity"""
        colors = {
            "low": QColor(255, 193, 7, 100),      # Yellow
            "medium": QColor(253, 126, 20, 100),  # Orange
            "high": QColor(220, 53, 69, 100),     # Red
            "critical": QColor(108, 117, 125, 100) # Dark Gray
        }
        return colors.get(severity.lower(), QColor(255, 255, 255))
    
    def clear_threats(self):
        """Clear all threats"""
        reply = QMessageBox.question(
            self, "Clear Threats", 
            "Are you sure you want to clear all threats?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.scanner.clear_threats()
            self.threats_table.setRowCount(0)
            self.update_threats([])
    
    def export_threats(self):
        """Export threats to file"""
        QMessageBox.information(self, "Export", "Export functionality coming soon!")
    
    def mitigate_selected(self):
        """Mitigate selected threats"""
        current_row = self.threats_table.currentRow()
        if current_row >= 0:
            # Get threat from scanner and mark as mitigated
            threats = self.scanner.get_threats()
            if current_row < len(threats):
                threats[current_row].mitigated = True
                self.update_threats(threats)
                QMessageBox.information(self, "Success", "Threat marked as mitigated")

class EnhancedRouterControlTab(QWidget):
    """Enhanced router control tab with modern design"""
    
    def __init__(self, router: RouterController):
        super().__init__()
        self.router = router
        self.init_ui()
    
    def init_ui(self):
        """Initialize the router control UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Router Control & Management")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            font-size: 20px; 
            font-weight: bold; 
            color: #2E86AB; 
            margin: 15px 0;
        """)
        layout.addWidget(header)
        
        # Connection Section
        conn_group = QGroupBox("Router Connection")
        conn_layout = QGridLayout()
        
        # Router IP
        conn_layout.addWidget(QLabel("Router IP:"), 0, 0)
        self.router_ip_input = QLineEdit("192.168.1.1")
        conn_layout.addWidget(self.router_ip_input, 0, 1)
        
        # Username
        conn_layout.addWidget(QLabel("Username:"), 1, 0)
        self.username_input = QLineEdit("admin")
        conn_layout.addWidget(self.username_input, 1, 1)
        
        # Password
        conn_layout.addWidget(QLabel("Password:"), 2, 0)
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        conn_layout.addWidget(self.password_input, 2, 1)
        
        # Connection Method
        conn_layout.addWidget(QLabel("Method:"), 3, 0)
        self.method_combo = QComboBox()
        self.method_combo.addItems(["HTTP", "Selenium (Chrome)", "Selenium (Firefox)"])
        conn_layout.addWidget(self.method_combo, 3, 1)
        
        # Connect Button
        self.connect_btn = QPushButton("Connect")
        self.connect_btn.setProperty("class", "success")
        self.connect_btn.clicked.connect(self.connect_to_router)
        conn_layout.addWidget(self.connect_btn, 4, 0, 1, 2)
        
        conn_group.setLayout(conn_layout)
        layout.addWidget(conn_group)
        
        # Device Management Section
        device_group = QGroupBox("Device Management")
        device_layout = QVBoxLayout()
        
        # Devices Table
        self.devices_table = QTableWidget()
        self.devices_table.setColumnCount(6)
        self.devices_table.setHorizontalHeaderLabels([
            "Hostname", "IP Address", "MAC Address", "Status", "Data Usage", "Actions"
        ])
        
        # Set table properties
        self.devices_table.setAlternatingRowColors(True)
        self.devices_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.devices_table.setSortingEnabled(True)
        
        # Style the table
        self.devices_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #ddd;
                background-color: white;
                alternate-background-color: #f9f9f9;
                border: 1px solid #ddd;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #2E86AB;
                color: white;
                padding: 10px;
                border: 1px solid #ddd;
                font-weight: bold;
                border-radius: 4px;
            }
        """)
        
        device_layout.addWidget(self.devices_table)
        
        # Device Control Buttons
        device_btn_layout = QHBoxLayout()
        
        self.refresh_devices_btn = QPushButton("Refresh Devices")
        self.refresh_devices_btn.setProperty("class", "secondary")
        self.refresh_devices_btn.clicked.connect(self.refresh_devices)
        
        self.block_device_btn = QPushButton("Block Selected")
        self.block_device_btn.setProperty("class", "warning")
        self.block_device_btn.clicked.connect(self.block_selected_device)
        
        self.unblock_device_btn = QPushButton("Unblock Selected")
        self.unblock_device_btn.setProperty("class", "success")
        self.unblock_device_btn.clicked.connect(self.unblock_selected_device)
        
        device_btn_layout.addWidget(self.refresh_devices_btn)
        device_btn_layout.addWidget(self.block_device_btn)
        device_btn_layout.addWidget(self.unblock_device_btn)
        device_btn_layout.addStretch()
        
        device_layout.addLayout(device_btn_layout)
        device_group.setLayout(device_layout)
        layout.addWidget(device_group)
        
        # Advanced Controls Section
        advanced_group = QGroupBox("Advanced Controls")
        advanced_layout = QGridLayout()
        
        # Wi-Fi Password Change
        advanced_layout.addWidget(QLabel("New Wi-Fi Password:"), 0, 0)
        self.new_password_input = QLineEdit()
        self.new_password_input.setEchoMode(QLineEdit.Password)
        advanced_layout.addWidget(self.new_password_input, 0, 1)
        
        self.change_password_btn = QPushButton("Change Password")
        self.change_password_btn.setProperty("class", "secondary")
        self.change_password_btn.clicked.connect(self.change_wifi_password)
        advanced_layout.addWidget(self.change_password_btn, 1, 0, 1, 2)
        
        # Speed Control
        advanced_layout.addWidget(QLabel("Device MAC:"), 2, 0)
        self.speed_mac_input = QLineEdit()
        advanced_layout.addWidget(self.speed_mac_input, 2, 1)
        
        advanced_layout.addWidget(QLabel("Speed Limit (Mbps):"), 3, 0)
        self.speed_limit_input = QSpinBox()
        self.speed_limit_input.setRange(1, 1000)
        self.speed_limit_input.setValue(100)
        advanced_layout.addWidget(self.speed_limit_input, 3, 1)
        
        self.set_speed_btn = QPushButton("Set Speed Limit")
        self.set_speed_btn.setProperty("class", "secondary")
        self.set_speed_btn.clicked.connect(self.set_speed_limit)
        advanced_layout.addWidget(self.set_speed_btn, 4, 0, 1, 2)
        
        advanced_group.setLayout(advanced_layout)
        layout.addWidget(advanced_group)
        
        self.setLayout(layout)
    
    def connect_to_router(self):
        """Connect to router"""
        try:
            router_ip = self.router_ip_input.text()
            username = self.username_input.text()
            password = self.password_input.text()
            method = self.method_combo.currentText()
            
            if not all([router_ip, username, password]):
                QMessageBox.warning(self, "Error", "Please fill in all fields")
                return
            
            # Update router configuration
            self.router.router_ip = router_ip
            self.router.username = username
            self.router.password = password
            
            # Connect based on method
            if method == "HTTP":
                success = self.router.connect_http()
            elif "Chrome" in method:
                success = self.router.connect_selenium("chrome")
            elif "Firefox" in method:
                success = self.router.connect_selenium("firefox")
            else:
                success = False
            
            if success:
                # Try to login
                if self.router.login():
                    QMessageBox.information(self, "Success", "Connected to router successfully!")
                    self.connect_btn.setText("Connected")
                    self.connect_btn.setEnabled(False)
                    self.refresh_devices()
                else:
                    QMessageBox.warning(self, "Error", "Connected but login failed")
            else:
                QMessageBox.critical(self, "Error", "Failed to connect to router")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Connection error: {str(e)}")
    
    def refresh_devices(self):
        """Refresh connected devices list"""
        try:
            devices = self.router.get_connected_devices()
            self.update_devices_table(devices)
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to refresh devices: {str(e)}")
    
    def update_devices_table(self, devices):
        """Update devices table"""
        self.devices_table.setRowCount(len(devices))
        
        for row, device in enumerate(devices):
            self.devices_table.setItem(row, 0, QTableWidgetItem(device.hostname))
            self.devices_table.setItem(row, 1, QTableWidgetItem(device.ip))
            self.devices_table.setItem(row, 2, QTableWidgetItem(device.mac))
            self.devices_table.setItem(row, 3, QTableWidgetItem(device.status))
            self.devices_table.setItem(row, 4, QTableWidgetItem(f"{device.data_usage} MB"))
            
            # Actions button
            actions_btn = QPushButton("Actions")
            actions_btn.setProperty("class", "secondary")
            actions_btn.clicked.connect(lambda checked, d=device: self.show_device_actions(d))
            self.devices_table.setCellWidget(row, 5, actions_btn)
    
    def show_device_actions(self, device):
        """Show actions for a specific device"""
        QMessageBox.information(self, "Device Actions", f"Actions for {device.hostname} coming soon!")
    
    def block_selected_device(self):
        """Block selected device"""
        current_row = self.devices_table.currentRow()
        if current_row >= 0:
            mac = self.devices_table.item(current_row, 2).text()
            if self.router.block_device(mac):
                QMessageBox.information(self, "Success", f"Device {mac} blocked successfully")
                self.refresh_devices()
            else:
                QMessageBox.warning(self, "Error", f"Failed to block device {mac}")
        else:
            QMessageBox.warning(self, "Error", "Please select a device to block")
    
    def unblock_selected_device(self):
        """Unblock selected device"""
        current_row = self.devices_table.currentRow()
        if current_row >= 0:
            mac = self.devices_table.item(current_row, 2).text()
            if self.router.unblock_device(mac):
                QMessageBox.information(self, "Success", f"Device {mac} unblocked successfully")
                self.refresh_devices()
            else:
                QMessageBox.warning(self, "Error", f"Failed to unblock device {mac}")
        else:
            QMessageBox.warning(self, "Error", "Please select a device to unblock")
    
    def change_wifi_password(self):
        """Change Wi-Fi password"""
        new_password = self.new_password_input.text()
        if not new_password:
            QMessageBox.warning(self, "Error", "Please enter a new password")
            return
        
        if self.router.change_wifi_password(new_password):
            QMessageBox.information(self, "Success", "Wi-Fi password changed successfully!")
            self.new_password_input.clear()
        else:
            QMessageBox.warning(self, "Error", "Failed to change Wi-Fi password")
    
    def set_speed_limit(self):
        """Set speed limit for device"""
        mac = self.speed_mac_input.text()
        speed = self.speed_limit_input.value()
        
        if not mac:
            QMessageBox.warning(self, "Error", "Please enter device MAC address")
            return
        
        if self.router.set_speed_limit(mac, speed):
            QMessageBox.information(self, "Success", f"Speed limit set to {speed} Mbps for {mac}")
        else:
            QMessageBox.warning(self, "Error", f"Failed to set speed limit for {mac}")

class EnhancedAnalysisTab(QWidget):
    """Enhanced analysis tab with modern design and advanced features"""
    
    def __init__(self, scanner: NetworkScanner):
        super().__init__()
        self.scanner = scanner
        self.init_ui()
    
    def init_ui(self):
        """Initialize the analysis UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Advanced Network Analysis")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            font-size: 20px; 
            font-weight: bold; 
            color: #2E86AB; 
            margin: 15px 0;
        """)
        layout.addWidget(header)
        
        # Packet Capture Section
        capture_group = QGroupBox("Packet Capture & Analysis")
        capture_layout = QVBoxLayout()
        
        # Interface Selection
        interface_layout = QHBoxLayout()
        interface_layout.addWidget(QLabel("Network Interface:"))
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Default")
        
        # Get available interfaces
        interfaces = get_network_interfaces()
        for interface in interfaces:
            self.interface_combo.addItem(interface["name"])
        
        interface_layout.addWidget(self.interface_combo)
        interface_layout.addStretch()
        
        capture_layout.addLayout(interface_layout)
        
        # Capture Controls
        capture_btn_layout = QHBoxLayout()
        
        self.start_capture_btn = QPushButton("Start Capture")
        self.start_capture_btn.setProperty("class", "success")
        self.start_capture_btn.clicked.connect(self.start_capture)
        
        self.stop_capture_btn = QPushButton("Stop Capture")
        self.stop_capture_btn.setProperty("class", "error")
        self.stop_capture_btn.clicked.connect(self.stop_capture)
        self.stop_capture_btn.setEnabled(False)
        
        capture_btn_layout.addWidget(self.start_capture_btn)
        capture_btn_layout.addWidget(self.stop_capture_btn)
        capture_btn_layout.addStretch()
        
        capture_layout.addLayout(capture_btn_layout)
        
        # Capture Statistics
        stats_layout = QHBoxLayout()
        
        self.packets_label = QLabel("Packets Captured: 0")
        self.packets_label.setStyleSheet("font-weight: bold; color: #2E86AB; padding: 8px;")
        
        self.threats_label = QLabel("Threats Detected: 0")
        self.threats_label.setStyleSheet("font-weight: bold; color: #DC3545; padding: 8px;")
        
        self.bandwidth_label = QLabel("Bandwidth: 0 Mbps")
        self.bandwidth_label.setStyleSheet("font-weight: bold; color: #28A745; padding: 8px;")
        
        stats_layout.addWidget(self.packets_label)
        stats_layout.addWidget(self.threats_label)
        stats_layout.addWidget(self.bandwidth_label)
        stats_layout.addStretch()
        
        capture_layout.addLayout(stats_layout)
        capture_group.setLayout(capture_layout)
        layout.addWidget(capture_group)
        
        # Analysis Options Section
        analysis_group = QGroupBox("Analysis Options")
        analysis_layout = QVBoxLayout()
        
        # Analysis Options
        options_layout = QHBoxLayout()
        
        self.ddos_check = QCheckBox("DDoS Detection")
        self.ddos_check.setChecked(True)
        
        self.mitm_check = QCheckBox("MITM Detection")
        self.mitm_check.setChecked(True)
        
        self.spoofing_check = QCheckBox("MAC Spoofing Detection")
        self.spoofing_check.setChecked(True)
        
        self.anomaly_check = QCheckBox("Anomaly Detection")
        self.anomaly_check.setChecked(True)
        
        options_layout.addWidget(self.ddos_check)
        options_layout.addWidget(self.mitm_check)
        options_layout.addWidget(self.spoofing_check)
        options_layout.addWidget(self.anomaly_check)
        options_layout.addStretch()
        
        analysis_layout.addLayout(options_layout)
        
        # Analysis Results
        self.analysis_text = QTextEdit()
        self.analysis_text.setReadOnly(True)
        self.analysis_text.setStyleSheet("""
            QTextEdit {
                background-color: #f8f9fa;
                border: 1px solid #ddd;
                font-family: 'Courier New', monospace;
                font-size: 10px;
                border-radius: 4px;
            }
        """)
        analysis_layout.addWidget(self.analysis_text)
        
        analysis_group.setLayout(analysis_layout)
        layout.addWidget(analysis_group)
        
        self.setLayout(layout)
    
    def start_capture(self):
        """Start packet capture"""
        interface = self.interface_combo.currentText()
        if interface == "Default":
            interface = None
        
        if self.scanner.start_packet_capture(interface):
            self.start_capture_btn.setEnabled(False)
            self.stop_capture_btn.setEnabled(True)
            self.analysis_text.append(f"[{datetime.now().strftime('%H:%M:%S')}] Started packet capture on {interface or 'default'} interface")
        else:
            QMessageBox.warning(self, "Error", "Failed to start packet capture")
    
    def stop_capture(self):
        """Stop packet capture"""
        self.scanner.stop_packet_capture()
        self.start_capture_btn.setEnabled(True)
        self.stop_capture_btn.setEnabled(False)
        self.analysis_text.append(f"[{datetime.now().strftime('%H:%M:%S')}] Stopped packet capture")
    
    def update_capture_stats(self, status: Dict):
        """Update capture statistics"""
        self.packets_label.setText(f"Packets Captured: {status.get('packets_captured', 0)}")
        self.threats_label.setText(f"Threats Detected: {status.get('threats_detected', 0)}")
        
        # Calculate bandwidth (simplified)
        bandwidth = status.get('packets_captured', 0) * 0.001  # Rough estimate
        self.bandwidth_label.setText(f"Bandwidth: {bandwidth:.2f} Mbps")

class EnhancedShabakawyGUI(QMainWindow):
    """Enhanced Shabakawy application window with modern design"""
    
    def __init__(self):
        super().__init__()
        
        if not PYQT5_AVAILABLE:
            QMessageBox.critical(None, "Error", "PyQt5 is required but not available!")
            sys.exit(1)
        
        # Load configuration
        self.config = load_config()
        
        # Initialize components
        self.scanner = NetworkScanner(self.config["security"])
        self.router = RouterController(self.config["router"])
        
        # Initialize theme manager
        self.theme_manager = ThemeManager()
        
        # Initialize UI
        self.init_ui()
        self.setup_menu()
        self.setup_status_bar()
        
        # Setup scanner thread
        self.scanner_thread = NetworkScannerThread(self.scanner)
        self.scanner_thread.devices_updated.connect(self.update_devices)
        self.scanner_thread.threats_updated.connect(self.update_threats)
        self.scanner_thread.status_updated.connect(self.update_status)
        
        # Setup update timer
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.periodic_update)
        self.update_timer.start(5000)  # Update every 5 seconds
        
        # Apply theme
        self.theme_manager.apply_theme(self.config["gui"]["theme"])
    
    def init_ui(self):
        """Initialize the main UI"""
        self.setWindowTitle("Shabakawy - Enhanced Network Security Monitor")
        self.setGeometry(100, 100, 1400, 900)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        
        # Create enhanced tabs
        self.dashboard_tab = EnhancedDashboard(self.scanner)
        self.threats_tab = EnhancedThreatsTab(self.scanner)
        self.router_tab = EnhancedRouterControlTab(self.router)
        self.analysis_tab = EnhancedAnalysisTab(self.scanner)
        
        # Add tabs to widget
        self.tab_widget.addTab(self.dashboard_tab, "Dashboard")
        self.tab_widget.addTab(self.threats_tab, "Threats & Alerts")
        self.tab_widget.addTab(self.router_tab, "Router Control")
        self.tab_widget.addTab(self.analysis_tab, "Advanced Analysis")
        
        # Set main layout
        layout = QVBoxLayout()
        layout.addWidget(self.tab_widget)
        central_widget.setLayout(layout)
    
    def setup_menu(self):
        """Setup application menu"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('&File')
        
        exit_action = QAction('&Exit', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.setStatusTip('Exit application')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu('&View')
        
        # Theme submenu
        theme_menu = view_menu.addMenu('&Theme')
        available_themes = self.theme_manager.get_available_themes()
        
        for theme_id, theme_name in available_themes.items():
            theme_action = QAction(theme_name, self)
            theme_action.setCheckable(True)
            theme_action.setChecked(theme_id == self.theme_manager.current_theme)
            theme_action.triggered.connect(lambda checked, tid=theme_id: self.change_theme(tid))
            theme_menu.addAction(theme_action)
        
        # Tools menu
        tools_menu = menubar.addMenu('&Tools')
        
        refresh_action = QAction('&Refresh All', self)
        refresh_action.setShortcut('F5')
        refresh_action.setStatusTip('Refresh all data')
        refresh_action.triggered.connect(self.refresh_all)
        tools_menu.addAction(refresh_action)
        
        # Help menu
        help_menu = menubar.addMenu('&Help')
        
        about_action = QAction('&About', self)
        about_action.setStatusTip('About Shabakawy')
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_status_bar(self):
        """Setup status bar"""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        # Status indicators
        self.status_bar.addPermanentWidget(QLabel("Ready"))
    
    def change_theme(self, theme_name: str):
        """Change application theme"""
        if self.theme_manager.apply_theme(theme_name):
            self.status_bar.showMessage(f"Theme changed to {theme_name}", 3000)
    
    def refresh_all(self):
        """Refresh all data"""
        self.dashboard_tab.refresh_dashboard()
        self.threats_tab.update_threats(self.scanner.get_threats())
        self.router_tab.refresh_devices()
        self.status_bar.showMessage("All data refreshed", 3000)
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(self, "About Shabakawy", 
                         "Shabakawy Enhanced Network Security Monitor\n\n"
                         "Version 2.0\n"
                         "A comprehensive network security monitoring and management tool\n\n"
                         "شبكتك في الحفظ والصون\n"
                         "Your Network in Safety and Protection")
    
    def update_devices(self, devices: Dict):
        """Update devices across all tabs"""
        pass
    
    def update_threats(self, threats: List[SecurityThreat]):
        """Update threats across all tabs"""
        self.threats_tab.update_threats(threats)
    
    def update_status(self, status: Dict):
        """Update status across all tabs"""
        self.dashboard_tab.update_dashboard()
        self.analysis_tab.update_capture_stats(status)
    
    def periodic_update(self):
        """Periodic update function"""
        pass
    
    def run(self):
        """Run the application"""
        self.show()
        
        # Start scanning automatically if configured
        if self.config["gui"]["auto_refresh"] == "true":
            self.dashboard_tab.start_scanning()
    
    def closeEvent(self, event):
        """Handle application close event"""
        try:
            # Stop scanning and cleanup
            if hasattr(self, 'scanner_thread'):
                self.scanner_thread.stop()
                self.scanner_thread.wait()
            
            if hasattr(self, 'router'):
                self.router.disconnect()
            
            event.accept()
        except Exception as e:
            logging.error(f"Error during shutdown: {e}")
            event.accept()

def main():
    """Main entry point for enhanced GUI"""
    if not PYQT5_AVAILABLE:
        print("Error: PyQt5 is required but not available!")
        print("Please install PyQt5: pip install PyQt5")
        sys.exit(1)
    
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Shabakawy Enhanced")
    app.setApplicationVersion("2.0.0")
    app.setOrganizationName("Shabakawy Security")
    
    # Create and show main window
    window = EnhancedShabakawyGUI()
    window.run()
    
    # Start event loop
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
