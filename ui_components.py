"""
Visionary Access Control - UI Components Module
Futuristic PyQt5 widgets and visual effects
"""

from PyQt5.QtWidgets import (QWidget, QLabel, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QProgressBar, QFrame)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, pyqtProperty, QRect
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QPen, QLinearGradient, QBrush
import config


class GlowLabel(QLabel):
    """Label with glowing text effect"""
    
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.glow_intensity = 0
        self.setAlignment(Qt.AlignCenter)
        self.update_style()
    
    def update_style(self):
        """Update label style with glow effect"""
        self.setStyleSheet(f"""
            QLabel {{
                color: {config.COLOR_PRIMARY};
                background: transparent;
                font-weight: bold;
                text-shadow: 0 0 {self.glow_intensity}px {config.COLOR_PRIMARY};
            }}
        """)
    
    def set_glow(self, intensity):
        """Set glow intensity"""
        self.glow_intensity = intensity
        self.update_style()
    
    def pulse_glow(self):
        """Animate glow pulsing"""
        self.animation = QPropertyAnimation(self, b"glow")
        self.animation.setDuration(1000)
        self.animation.setStartValue(5)
        self.animation.setEndValue(20)
        self.animation.setEasingCurve(QEasingCurve.InOutSine)
        self.animation.setLoopCount(-1)  # Infinite loop
        self.animation.start()
    
    @pyqtProperty(int)
    def glow(self):
        return self.glow_intensity
    
    @glow.setter
    def glow(self, value):
        self.set_glow(value)


class HolographicPanel(QFrame):
    """Panel with holographic border effect"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.border_color = QColor(config.COLOR_PRIMARY)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {config.COLOR_PANEL};
                border: 2px solid {config.COLOR_PRIMARY};
                border-radius: 10px;
                padding: 20px;
            }}
        """)
    
    def paintEvent(self, event):
        """Custom paint event for glowing border"""
        super().paintEvent(event)
        
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw glowing border
        for i in range(3):
            alpha = 100 - (i * 30)
            pen = QPen(QColor(0, 255, 255, alpha))
            pen.setWidth(2 + i)
            painter.setPen(pen)
            
            rect = self.rect().adjusted(i, i, -i, -i)
            painter.drawRoundedRect(rect, 10, 10)


class StatusIndicator(QWidget):
    """Animated status indicator with icon and text"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.status = "idle"  # idle, scanning, success, error
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        # Icon label
        self.icon_label = GlowLabel("●")
        self.icon_label.setFont(QFont("Arial", 48))
        
        # Status text
        self.status_label = GlowLabel("Ready")
        self.status_label.setFont(QFont("Arial", 16))
        
        layout.addWidget(self.icon_label)
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
        self.update_status("idle")
    
    def update_status(self, status, text=""):
        """Update status indicator"""
        self.status = status
        
        if status == "idle":
            self.icon_label.setText("●")
            self.icon_label.setStyleSheet(f"color: {config.COLOR_SECONDARY};")
            self.status_label.setText(text or "Ready")
            self.status_label.setStyleSheet(f"color: {config.COLOR_SECONDARY};")
        
        elif status == "scanning":
            self.icon_label.setText("◉")
            self.icon_label.setStyleSheet(f"color: {config.COLOR_PRIMARY};")
            self.status_label.setText(text or "Scanning...")
            self.status_label.setStyleSheet(f"color: {config.COLOR_PRIMARY};")
            self.icon_label.pulse_glow()
        
        elif status == "success":
            self.icon_label.setText("✓")
            self.icon_label.setStyleSheet(f"color: {config.COLOR_SUCCESS};")
            self.status_label.setText(text or "Verified")
            self.status_label.setStyleSheet(f"color: {config.COLOR_SUCCESS};")
        
        elif status == "error":
            self.icon_label.setText("✗")
            self.icon_label.setStyleSheet(f"color: {config.COLOR_ERROR};")
            self.status_label.setText(text or "Failed")
            self.status_label.setStyleSheet(f"color: {config.COLOR_ERROR};")


class ProgressIndicator(QWidget):
    """Circular progress indicator with percentage"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.progress = 0
        self.label_text = ""
        self.setMinimumSize(200, 200)
    
    def set_progress(self, value, label=""):
        """Set progress value (0-100)"""
        self.progress = max(0, min(100, value))
        self.label_text = label
        self.update()
    
    def paintEvent(self, event):
        """Custom paint for circular progress"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Calculate dimensions
        width = self.width()
        height = self.height()
        size = min(width, height) - 20
        x = (width - size) // 2
        y = (height - size) // 2
        
        # Draw background circle
        pen = QPen(QColor(config.COLOR_PANEL))
        pen.setWidth(10)
        painter.setPen(pen)
        painter.drawEllipse(x, y, size, size)
        
        # Draw progress arc
        pen = QPen(QColor(config.COLOR_PRIMARY))
        pen.setWidth(10)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        
        span_angle = int(self.progress * 360 / 100)
        painter.drawArc(x, y, size, size, 90 * 16, -span_angle * 16)
        
        # Draw percentage text
        painter.setPen(QColor(config.COLOR_PRIMARY))
        font = QFont("Arial", 24, QFont.Bold)
        painter.setFont(font)
        painter.drawText(QRect(x, y, size, size), Qt.AlignCenter, 
                        f"{int(self.progress)}%")
        
        # Draw label
        if self.label_text:
            painter.setPen(QColor(config.COLOR_SECONDARY))
            font = QFont("Arial", 12)
            painter.setFont(font)
            painter.drawText(QRect(x, y + size + 10, size, 30), 
                           Qt.AlignCenter, self.label_text)


class AnimatedButton(QPushButton):
    """Button with hover and click animations"""
    
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setMinimumHeight(50)
        self.setFont(QFont("Arial", 14, QFont.Bold))
        self.setCursor(Qt.PointingHandCursor)
        self.update_style()
    
    def update_style(self):
        """Update button style"""
        self.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 {config.COLOR_PRIMARY},
                    stop:1 {config.COLOR_SECONDARY}
                );
                color: {config.COLOR_BACKGROUND};
                border: 2px solid {config.COLOR_PRIMARY};
                border-radius: 25px;
                padding: 10px 30px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 {config.COLOR_SECONDARY},
                    stop:1 {config.COLOR_PRIMARY}
                );
                border: 2px solid {config.COLOR_SUCCESS};
            }}
            QPushButton:pressed {{
                background: {config.COLOR_PANEL};
                color: {config.COLOR_PRIMARY};
            }}
            QPushButton:disabled {{
                background: {config.COLOR_PANEL};
                color: {config.COLOR_SECONDARY};
                border: 2px solid {config.COLOR_PANEL};
            }}
        """)


class AccessLogWidget(QWidget):
    """Widget to display access logs"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout()
        
        # Title
        title = GlowLabel("ACCESS LOG")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(title)
        
        # Log panel
        self.log_panel = HolographicPanel()
        log_layout = QVBoxLayout()
        
        self.log_label = QLabel("No access attempts recorded")
        self.log_label.setStyleSheet(f"""
            QLabel {{
                color: {config.COLOR_SECONDARY};
                font-family: 'Courier New', monospace;
                font-size: 11px;
                padding: 10px;
            }}
        """)
        self.log_label.setWordWrap(True)
        self.log_label.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        
        log_layout.addWidget(self.log_label)
        self.log_panel.setLayout(log_layout)
        
        layout.addWidget(self.log_panel)
        self.setLayout(layout)
        
        self.logs = []
    
    def add_log(self, log_entry):
        """Add a log entry"""
        self.logs.append(log_entry)
        
        # Keep only last 10 logs
        if len(self.logs) > 10:
            self.logs = self.logs[-10:]
        
        # Update display
        log_text = "\n".join(self.logs)
        self.log_label.setText(log_text)
    
    def clear_logs(self):
        """Clear all logs"""
        self.logs = []
        self.log_label.setText("No access attempts recorded")


class BiometricDisplay(QWidget):
    """Widget to display biometric scan visualization"""
    
    def __init__(self, title="", parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        # Title
        self.title_label = GlowLabel(title)
        self.title_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(self.title_label)
        
        # Display frame
        self.display_frame = QLabel()
        self.display_frame.setMinimumSize(400, 300)
        self.display_frame.setMaximumSize(400, 300)
        self.display_frame.setStyleSheet(f"""
            QLabel {{
                background-color: {config.COLOR_PANEL};
                border: 2px solid {config.COLOR_PRIMARY};
                border-radius: 5px;
            }}
        """)
        self.display_frame.setAlignment(Qt.AlignCenter)
        self.display_frame.setScaledContents(True)
        
        layout.addWidget(self.display_frame)
        
        # Status label
        self.status_label = GlowLabel("Waiting...")
        self.status_label.setFont(QFont("Arial", 10))
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
    
    def set_image(self, qimage):
        """Set display image"""
        from PyQt5.QtGui import QPixmap
        pixmap = QPixmap.fromImage(qimage)
        self.display_frame.setPixmap(pixmap)
    
    def set_status(self, status):
        """Set status text"""
        self.status_label.setText(status)
    
    def clear(self):
        """Clear display"""
        self.display_frame.clear()
        self.status_label.setText("Waiting...")
