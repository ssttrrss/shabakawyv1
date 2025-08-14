#!/usr/bin/env python3
"""
Enhanced Dashboard Widget
Modern dashboard with real-time monitoring and interactive elements
"""

import sys
import time
from datetime import datetime
from typing import Dict, List, Optional
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, 
    QPushButton, QProgressBar, QFrame, QGroupBox, QScrollArea,
    QSizePolicy, QSpacerItem
)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, pyqtProperty, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QPixmap, QIcon

class AnimatedWidget(QWidget):
    """Base class for animated widgets"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._opacity = 1.0
        self._scale = 1.0
        
    def get_opacity(self):
        return self._opacity
        
    def set_opacity(self, opacity):
        self._opacity = opacity
        self.update()
        
    def get_scale(self):
        return self._scale
        
    def set_scale(self, scale):
        self._scale = scale
        self.update()
        
    opacity = pyqtProperty(float, get_opacity, set_opacity)
    scale = pyqtProperty(float, get_scale, set_scale)
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setOpacity(self._opacity)
        painter.scale(self._scale, self._scale)
        super().paintEvent(event)

class MetricCard(AnimatedWidget):
    """Individual metric display card with animations"""
    
    def __init__(self, title: str, value: str = "0", unit: str = "", icon: str = "", parent=None):
        super().__init__(parent)
        self.title = title
        self.value = value
        self.unit = unit
        self.icon = icon
        self.animation = None
        
        self.init_ui()
        self.setup_animations()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout()
        
        # Icon and title
        header_layout = QHBoxLayout()
        if self.icon:
            icon_label = QLabel(self.icon)
            icon_label.setFixedSize(24, 24)
            header_layout.addWidget(icon_label)
        
        title_label = QLabel(self.title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #888; font-size: 12px; font-weight: bold;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Value display
        self.value_label = QLabel(self.value)
        self.value_label.setAlignment(Qt.AlignCenter)
        self.value_label.setStyleSheet("color: #2E86AB; font-size: 24px; font-weight: bold;")
        layout.addWidget(self.value_label)
        
        # Unit
        if self.unit:
            unit_label = QLabel(self.unit)
            unit_label.setAlignment(Qt.AlignCenter)
            unit_label.setStyleSheet("color: #666; font-size: 10px;")
            layout.addWidget(unit_label)
        
        self.setLayout(layout)
        self.setFixedSize(150, 120)
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 10px;
            }
            QWidget:hover {
                border-color: #2E86AB;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }
        """)
        
    def setup_animations(self):
        """Setup hover animations"""
        self.enter_animation = QPropertyAnimation(self, b"scale")
        self.enter_animation.setDuration(200)
        self.enter_animation.setStartValue(1.0)
        self.enter_animation.setEndValue(1.05)
        self.enter_animation.setEasingCurve(QEasingCurve.OutCubic)
        
        self.leave_animation = QPropertyAnimation(self, b"scale")
        self.leave_animation.setDuration(200)
        self.leave_animation.setStartValue(1.05)
        self.leave_animation.setEndValue(1.0)
        self.leave_animation.setEasingCurve(QEasingCurve.OutCubic)
        
    def enterEvent(self, event):
        """Handle mouse enter event"""
        self.enter_animation.start()
        super().enterEvent(event)
        
    def leaveEvent(self, event):
        """Handle mouse leave event"""
        self.leave_animation.start()
        super().leaveEvent(event)
        
    def update_value(self, value: str):
        """Update the displayed value with animation"""
        self.value = value
        self.value_label.setText(value)
        
        # Add a subtle animation for value changes
        if hasattr(self, 'update_animation'):
            self.update_animation.stop()
        
        self.update_animation = QPropertyAnimation(self, b"scale")
        self.update_animation.setDuration(150)
        self.update_animation.setStartValue(1.0)
        self.update_animation.setEndValue(1.1)
        self.update_animation.setEasingCurve(QEasingCurve.OutBack)
        self.update_animation.finished.connect(lambda: self.reset_scale())
        self.update_animation.start()
        
    def reset_scale(self):
        """Reset scale to normal"""
        reset_anim = QPropertyAnimation(self, b"scale")
        reset_anim.setDuration(100)
        reset_anim.setStartValue(1.1)
        reset_anim.setEndValue(1.0)
        reset_anim.setEasingCurve(QEasingCurve.OutCubic)
        reset_anim.start()

class NetworkStatusWidget(AnimatedWidget):
    """Network status display with real-time updates"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.status = "disconnected"
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout()
        
        # Status indicator
        self.status_label = QLabel("Network Status")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #333;")
        layout.addWidget(self.status_label)
        
        # Status circle
        self.status_circle = QLabel()
        self.status_circle.setFixedSize(60, 60)
        self.status_circle.setStyleSheet("""
            QLabel {
                border: 3px solid #ddd;
                border-radius: 30px;
                background-color: #f0f0f0;
            }
        """)
        layout.addWidget(self.status_circle, alignment=Qt.AlignCenter)
        
        # Connection info
        self.connection_info = QLabel("Not connected")
        self.connection_info.setAlignment(Qt.AlignCenter)
        self.connection_info.setStyleSheet("color: #666; font-size: 12px;")
        layout.addWidget(self.connection_info)
        
        self.setLayout(layout)
        self.setFixedSize(200, 150)
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        
    def update_status(self, status: str, info: str = ""):
        """Update network status"""
        self.status = status
        
        if status == "connected":
            color = "#28A745"
            text = "Connected"
        elif status == "connecting":
            color = "#FFC107"
            text = "Connecting..."
        elif status == "error":
            color = "#DC3545"
            text = "Connection Error"
        else:
            color = "#6C757D"
            text = "Disconnected"
            
        self.status_circle.setStyleSheet(f"""
            QLabel {{
                border: 3px solid {color};
                border-radius: 30px;
                background-color: {color};
            }}
        """)
        
        self.connection_info.setText(info or text)

class ThreatLevelIndicator(AnimatedWidget):
    """Threat level indicator with color coding and animations"""
    
    threat_level_changed = pyqtSignal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.threat_level = 0
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Threat Level")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 14px; font-weight: bold; color: #333;")
        layout.addWidget(title)
        
        # Threat level display
        self.level_display = QLabel("LOW")
        self.level_display.setAlignment(Qt.AlignCenter)
        self.level_display.setStyleSheet("""
            font-size: 20px; 
            font-weight: bold; 
            color: #28A745;
            padding: 10px;
            border: 2px solid #28A745;
            border-radius: 8px;
            background-color: rgba(40, 167, 69, 0.1);
        """)
        layout.addWidget(self.level_display)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 10)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #ddd;
                border-radius: 4px;
                text-align: center;
                background-color: #f8f9fa;
            }
            QProgressBar::chunk {
                border-radius: 3px;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        self.setLayout(layout)
        self.setFixedSize(200, 150)
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        
    def update_threat_level(self, level: int):
        """Update threat level with animation"""
        if level == self.threat_level:
            return
            
        self.threat_level = level
        self.progress_bar.setValue(level)
        
        # Determine threat level and color
        if level <= 2:
            threat_text = "LOW"
            color = "#28A745"
            bg_color = "rgba(40, 167, 69, 0.1)"
        elif level <= 5:
            threat_text = "MEDIUM"
            color = "#FFC107"
            bg_color = "rgba(255, 193, 7, 0.1)"
        elif level <= 8:
            threat_text = "HIGH"
            color = "#FD7E14"
            bg_color = "rgba(253, 126, 20, 0.1)"
        else:
            threat_text = "CRITICAL"
            color = "#DC3545"
            bg_color = "rgba(220, 53, 69, 0.1)"
            
        # Update display with animation
        self.level_display.setText(threat_text)
        self.level_display.setStyleSheet(f"""
            font-size: 20px; 
            font-weight: bold; 
            color: {color};
            padding: 10px;
            border: 2px solid {color};
            border-radius: 8px;
            background-color: {bg_color};
        """)
        
        # Update progress bar color
        self.progress_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 1px solid #ddd;
                border-radius: 4px;
                text-align: center;
                background-color: #f8f9fa;
            }}
            QProgressBar::chunk {{
                border-radius: 3px;
                background-color: {color};
            }}
        """)
        
        # Emit signal
        self.threat_level_changed.emit(level)
        
        # Add pulse animation for high threat levels
        if level >= 7:
            self.pulse_animation()

class EnhancedDashboard(QWidget):
    """Enhanced dashboard with modern design and real-time updates"""
    
    def __init__(self, scanner, parent=None):
        super().__init__(parent)
        self.scanner = scanner
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_dashboard)
        self.update_timer.start(2000)  # Update every 2 seconds
        
        self.init_ui()
        self.setup_metrics()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Network Security Dashboard")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            font-size: 24px; 
            font-weight: bold; 
            color: #2E86AB; 
            margin: 20px 0;
        """)
        layout.addWidget(header)
        
        # Metrics grid
        self.metrics_layout = QGridLayout()
        layout.addLayout(self.metrics_layout)
        
        # Network status and threat level
        status_layout = QHBoxLayout()
        self.network_status = NetworkStatusWidget()
        self.threat_indicator = ThreatLevelIndicator()
        status_layout.addWidget(self.network_status)
        status_layout.addWidget(self.threat_indicator)
        layout.addLayout(status_layout)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        self.start_scan_btn = QPushButton("Start Scanning")
        self.start_scan_btn.setProperty("class", "success")
        self.start_scan_btn.clicked.connect(self.start_scanning)
        
        self.stop_scan_btn = QPushButton("Stop Scanning")
        self.stop_scan_btn.setProperty("class", "error")
        self.stop_scan_btn.clicked.connect(self.stop_scanning)
        self.stop_scan_btn.setEnabled(False)
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setProperty("class", "secondary")
        self.refresh_btn.clicked.connect(self.refresh_dashboard)
        
        button_layout.addWidget(self.start_scan_btn)
        button_layout.addWidget(self.stop_scan_btn)
        button_layout.addWidget(self.refresh_btn)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
        
    def setup_metrics(self):
        """Setup metric cards"""
        # Network metrics
        self.total_devices_card = MetricCard("Total Devices", "0", "devices", "📱")
        self.online_devices_card = MetricCard("Online Devices", "0", "devices", "🟢")
        self.offline_devices_card = MetricCard("Offline Devices", "0", "devices", "🔴")
        self.blocked_devices_card = MetricCard("Blocked Devices", "0", "devices", "🚫")
        
        # Security metrics
        self.active_threats_card = MetricCard("Active Threats", "0", "threats", "⚠️")
        self.total_threats_card = MetricCard("Total Threats", "0", "threats", "🚨")
        self.packets_captured_card = MetricCard("Packets Captured", "0", "packets", "📦")
        self.devices_blocked_card = MetricCard("Devices Blocked", "0", "devices", "🛡️")
        
        # Add to grid
        metrics = [
            self.total_devices_card, self.online_devices_card,
            self.offline_devices_card, self.blocked_devices_card,
            self.active_threats_card, self.total_threats_card,
            self.packets_captured_card, self.devices_blocked_card
        ]
        
        for i, metric in enumerate(metrics):
            row = i // 4
            col = i % 4
            self.metrics_layout.addWidget(metric, row, col)
            
    def update_dashboard(self):
        """Update dashboard with current data"""
        try:
            # Get network summary
            summary = self.scanner.get_network_summary()
            
            # Update metric cards
            self.total_devices_card.update_value(str(summary.get("total_devices", 0)))
            self.online_devices_card.update_value(str(summary.get("online_devices", 0)))
            self.offline_devices_card.update_value(str(summary.get("offline_devices", 0)))
            self.blocked_devices_card.update_value(str(summary.get("blocked_devices", 0)))
            self.active_threats_card.update_value(str(summary.get("active_threats", 0)))
            self.total_threats_card.update_value(str(summary.get("total_threats", 0)))
            self.packets_captured_card.update_value(str(summary.get("packets_captured", 0)))
            self.devices_blocked_card.update_value(str(summary.get("devices_blocked", 0)))
            
            # Update network status
            scan_status = summary.get("scan_status", "inactive")
            if scan_status == "active":
                self.network_status.update_status("connected", "Scanning active")
            else:
                self.network_status.update_status("disconnected", "Scanner inactive")
                
            # Update threat level (calculate based on active threats)
            active_threats = summary.get("active_threats", 0)
            if active_threats == 0:
                threat_level = 0
            elif active_threats <= 2:
                threat_level = 2
            elif active_threats <= 5:
                threat_level = 5
            elif active_threats <= 10:
                threat_level = 8
            else:
                threat_level = 10
                
            self.threat_indicator.update_threat_level(threat_level)
            
        except Exception as e:
            print(f"Error updating dashboard: {e}")
            
    def start_scanning(self):
        """Start network scanning"""
        try:
            self.scanner.start_scanning()
            self.start_scan_btn.setEnabled(False)
            self.stop_scan_btn.setEnabled(True)
            self.network_status.update_status("connecting", "Starting scan...")
        except Exception as e:
            print(f"Error starting scan: {e}")
            
    def stop_scanning(self):
        """Stop network scanning"""
        try:
            self.scanner.stop_scanning()
            self.start_scan_btn.setEnabled(True)
            self.stop_scan_btn.setEnabled(False)
            self.network_status.update_status("disconnected", "Scanner stopped")
        except Exception as e:
            print(f"Error stopping scan: {e}")
            
    def refresh_dashboard(self):
        """Manually refresh dashboard"""
        self.update_dashboard()
