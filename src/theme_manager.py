#!/usr/bin/env python3
"""
Shabakawy Theme Manager
Modern theme system with dark/light modes and custom styling
"""

import os
import json
from typing import Dict, Any, Optional
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QObject, pyqtSignal, QSettings
from PyQt5.QtGui import QPalette, QColor, QFont, QIcon

class ThemeManager(QObject):
    """Manages application themes and styling"""
    
    theme_changed = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.settings = QSettings("Shabakawy", "Theme")
        self.current_theme = self.settings.value("theme", "dark")
        
        # Define modern color schemes
        self.themes = {
            "dark": {
                "name": "Dark Theme",
                "primary": "#2E86AB",
                "secondary": "#A23B72",
                "accent": "#F18F01",
                "success": "#C73E1D",
                "warning": "#F18F01",
                "error": "#C73E1D",
                "background": "#1E1E1E",
                "surface": "#2D2D2D",
                "text": "#FFFFFF",
                "text_secondary": "#B0B0B0",
                "border": "#404040",
                "hover": "#3E3E3E",
                "selection": "#2E86AB",
                "shadow": "#000000"
            },
            "light": {
                "name": "Light Theme",
                "primary": "#2E86AB",
                "secondary": "#A23B72",
                "accent": "#F18F01",
                "success": "#28A745",
                "warning": "#FFC107",
                "error": "#DC3545",
                "background": "#FFFFFF",
                "surface": "#F8F9FA",
                "text": "#212529",
                "text_secondary": "#6C757D",
                "border": "#DEE2E6",
                "hover": "#E9ECEF",
                "selection": "#2E86AB",
                "shadow": "#000000"
            },
            "cyber": {
                "name": "Cyber Theme",
                "primary": "#00FF41",
                "secondary": "#FF0080",
                "accent": "#00FFFF",
                "success": "#00FF41",
                "warning": "#FF8000",
                "error": "#FF0000",
                "background": "#000000",
                "surface": "#0A0A0A",
                "text": "#00FF41",
                "text_secondary": "#00CC33",
                "border": "#00FF41",
                "hover": "#0F0F0F",
                "selection": "#00FF41",
                "shadow": "#00FF41"
            }
        }
        
        # Load custom themes if available
        self.load_custom_themes()
    
    def load_custom_themes(self):
        """Load custom themes from configuration"""
        try:
            config_dir = os.path.expanduser("~/.shabakawy")
            themes_file = os.path.join(config_dir, "themes.json")
            
            if os.path.exists(themes_file):
                with open(themes_file, 'r') as f:
                    custom_themes = json.load(f)
                    self.themes.update(custom_themes)
        except Exception:
            pass
    
    def get_theme(self, theme_name: str = None) -> Dict[str, str]:
        """Get theme colors by name"""
        theme_name = theme_name or self.current_theme
        return self.themes.get(theme_name, self.themes["dark"])
    
    def apply_theme(self, theme_name: str):
        """Apply theme to the application"""
        if theme_name not in self.themes:
            return False
        
        self.current_theme = theme_name
        self.settings.setValue("theme", theme_name)
        
        # Apply theme to QApplication
        app = QApplication.instance()
        if app:
            self.apply_palette(app, theme_name)
            self.apply_stylesheet(app, theme_name)
        
        self.theme_changed.emit(theme_name)
        return True
    
    def apply_palette(self, app: QApplication, theme_name: str):
        """Apply color palette to application"""
        theme = self.get_theme(theme_name)
        
        palette = QPalette()
        
        # Set colors based on theme
        if theme_name == "dark":
            palette.setColor(QPalette.Window, QColor(theme["background"]))
            palette.setColor(QPalette.WindowText, QColor(theme["text"]))
            palette.setColor(QPalette.Base, QColor(theme["surface"]))
            palette.setColor(QPalette.AlternateBase, QColor(theme["hover"]))
            palette.setColor(QPalette.ToolTipBase, QColor(theme["surface"]))
            palette.setColor(QPalette.ToolTipText, QColor(theme["text"]))
            palette.setColor(QPalette.Text, QColor(theme["text"]))
            palette.setColor(QPalette.Button, QColor(theme["surface"]))
            palette.setColor(QPalette.ButtonText, QColor(theme["text"]))
            palette.setColor(QPalette.BrightText, QColor(theme["accent"]))
            palette.setColor(QPalette.Link, QColor(theme["primary"]))
            palette.setColor(QPalette.Highlight, QColor(theme["selection"]))
            palette.setColor(QPalette.HighlightedText, QColor(theme["text"]))
        else:
            # Light theme
            palette.setColor(QPalette.Window, QColor(theme["background"]))
            palette.setColor(QPalette.WindowText, QColor(theme["text"]))
            palette.setColor(QPalette.Base, QColor(theme["surface"]))
            palette.setColor(QPalette.AlternateBase, QColor(theme["hover"]))
            palette.setColor(QPalette.ToolTipBase, QColor(theme["surface"]))
            palette.setColor(QPalette.ToolTipText, QColor(theme["text"]))
            palette.setColor(QPalette.Text, QColor(theme["text"]))
            palette.setColor(QPalette.Button, QColor(theme["surface"]))
            palette.setColor(QPalette.ButtonText, QColor(theme["text"]))
            palette.setColor(QPalette.BrightText, QColor(theme["accent"]))
            palette.setColor(QPalette.Link, QColor(theme["primary"]))
            palette.setColor(QPalette.Highlight, QColor(theme["selection"]))
            palette.setColor(QPalette.HighlightedText, QColor(theme["text"]))
        
        app.setPalette(palette)
    
    def apply_stylesheet(self, app: QApplication, theme_name: str):
        """Apply custom stylesheet to application"""
        theme = self.get_theme(theme_name)
        
        stylesheet = f"""
        /* Main Application */
        QMainWindow {{
            background-color: {theme['background']};
            color: {theme['text']};
        }}
        
        /* Menu Bar */
        QMenuBar {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border-bottom: 1px solid {theme['border']};
        }}
        
        QMenuBar::item {{
            background-color: transparent;
            padding: 8px 12px;
        }}
        
        QMenuBar::item:selected {{
            background-color: {theme['hover']};
        }}
        
        /* Menu */
        QMenu {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border: 1px solid {theme['border']};
            padding: 4px;
        }}
        
        QMenu::item {{
            padding: 8px 24px;
        }}
        
        QMenu::item:selected {{
            background-color: {theme['hover']};
        }}
        
        /* Tab Widget */
        QTabWidget::pane {{
            border: 1px solid {theme['border']};
            background-color: {theme['background']};
        }}
        
        QTabBar::tab {{
            background-color: {theme['surface']};
            color: {theme['text']};
            padding: 12px 20px;
            margin-right: 2px;
            border: 1px solid {theme['border']};
            border-bottom: none;
            border-radius: 6px 6px 0 0;
        }}
        
        QTabBar::tab:selected {{
            background-color: {theme['background']};
            border-bottom: 1px solid {theme['background']};
            color: {theme['primary']};
            font-weight: bold;
        }}
        
        QTabBar::tab:hover {{
            background-color: {theme['hover']};
        }}
        
        /* Buttons */
        QPushButton {{
            background-color: {theme['primary']};
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 12px;
        }}
        
        QPushButton:hover {{
            background-color: {theme['hover']};
            transform: translateY(-1px);
        }}
        
        QPushButton:pressed {{
            background-color: {theme['secondary']};
            transform: translateY(0px);
        }}
        
        QPushButton:disabled {{
            background-color: {theme['border']};
            color: {theme['text_secondary']};
        }}
        
        /* Secondary Button */
        QPushButton[class="secondary"] {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border: 1px solid {theme['border']};
        }}
        
        QPushButton[class="secondary"]:hover {{
            background-color: {theme['hover']};
        }}
        
        /* Success Button */
        QPushButton[class="success"] {{
            background-color: {theme['success']};
        }}
        
        /* Warning Button */
        QPushButton[class="warning"] {{
            background-color: {theme['warning']};
        }}
        
        /* Error Button */
        QPushButton[class="error"] {{
            background-color: {theme['error']};
        }}
        
        /* Input Fields */
        QLineEdit, QTextEdit, QComboBox {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border: 1px solid {theme['border']};
            border-radius: 4px;
            padding: 8px;
            font-size: 12px;
        }}
        
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{
            border: 2px solid {theme['primary']};
        }}
        
        /* Tables */
        QTableWidget {{
            background-color: {theme['background']};
            color: {theme['text']};
            gridline-color: {theme['border']};
            border: 1px solid {theme['border']};
        }}
        
        QTableWidget::item {{
            padding: 8px;
        }}
        
        QTableWidget::item:selected {{
            background-color: {theme['selection']};
            color: white;
        }}
        
        QHeaderView::section {{
            background-color: {theme['surface']};
            color: {theme['text']};
            padding: 8px;
            border: 1px solid {theme['border']};
            font-weight: bold;
        }}
        
        /* Group Boxes */
        QGroupBox {{
            font-weight: bold;
            border: 2px solid {theme['border']};
            border-radius: 6px;
            margin-top: 12px;
            padding-top: 8px;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 8px 0 8px;
            color: {theme['primary']};
        }}
        
        /* Scroll Bars */
        QScrollBar:vertical {{
            background-color: {theme['surface']};
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {theme['border']};
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {theme['hover']};
        }}
        
        /* Progress Bars */
        QProgressBar {{
            border: 1px solid {theme['border']};
            border-radius: 4px;
            text-align: center;
            background-color: {theme['surface']};
        }}
        
        QProgressBar::chunk {{
            background-color: {theme['primary']};
            border-radius: 3px;
        }}
        
        /* Status Bar */
        QStatusBar {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border-top: 1px solid {theme['border']};
        }}
        
        /* Tool Tips */
        QToolTip {{
            background-color: {theme['surface']};
            color: {theme['text']};
            border: 1px solid {theme['border']};
            border-radius: 4px;
            padding: 4px;
        }}
        """
        
        app.setStyleSheet(stylesheet)
    
    def get_available_themes(self) -> Dict[str, str]:
        """Get list of available themes"""
        return {name: theme["name"] for name, theme in self.themes.items()}
    
    def create_custom_theme(self, name: str, colors: Dict[str, str]):
        """Create a custom theme"""
        if name in self.themes:
            return False
        
        self.themes[name] = {
            "name": name.title(),
            **colors
        }
        
        # Save custom theme
        self.save_custom_themes()
        return True
    
    def save_custom_themes(self):
        """Save custom themes to configuration"""
        try:
            config_dir = os.path.expanduser("~/.shabakawy")
            os.makedirs(config_dir, exist_ok=True)
            
            themes_file = os.path.join(config_dir, "themes.json")
            
            # Only save custom themes (not built-in ones)
            custom_themes = {}
            built_in = {"dark", "light", "cyber"}
            
            for name, theme in self.themes.items():
                if name not in built_in:
                    custom_themes[name] = theme
            
            with open(themes_file, 'w') as f:
                json.dump(custom_themes, f, indent=2)
                
        except Exception:
            pass
    
    def get_font(self, size: int = 12, weight: str = "normal") -> QFont:
        """Get themed font"""
        font = QFont("Segoe UI" if os.name == "nt" else "Ubuntu", size)
        
        if weight == "bold":
            font.setBold(True)
        elif weight == "light":
            font.setWeight(QFont.Light)
        
        return font
    
    def get_icon(self, name: str) -> QIcon:
        """Get themed icon"""
        # This would load icons from a resource file
        # For now, return an empty icon
        return QIcon()
