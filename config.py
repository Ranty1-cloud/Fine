"""
Visionary Access Control - Configuration Module
Contains all system settings, thresholds, and constants
"""

import os

# ============================================================================
# PATHS
# ============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
REGISTERED_DIR = os.path.join(ASSETS_DIR, "registered")
SAMPLES_DIR = os.path.join(ASSETS_DIR, "samples")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

# Registered biometric files
REGISTERED_IRIS_PATH = os.path.join(REGISTERED_DIR, "registered_iris.jpg")
REGISTERED_FINGERPRINT_PATH = os.path.join(REGISTERED_DIR, "registered_fingerprint.jpg")

# Access log database
ACCESS_LOG_PATH = os.path.join(LOGS_DIR, "access_log.txt")

# ============================================================================
# AUTHENTICATION THRESHOLDS
# ============================================================================
# Iris recognition threshold (0.0 to 1.0, higher = more similar)
IRIS_SIMILARITY_THRESHOLD = 0.65

# Fingerprint matching threshold (minimum good matches required)
FINGERPRINT_MIN_MATCHES = 15
FINGERPRINT_MATCH_THRESHOLD = 0.60  # Percentage of good matches

# ============================================================================
# CAMERA SETTINGS
# ============================================================================
CAMERA_INDEX = 0  # Default webcam
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# ============================================================================
# UI SETTINGS
# ============================================================================
# Window dimensions
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Color scheme (Cyan/Blue holographic theme)
COLOR_PRIMARY = "#00FFFF"  # Cyan
COLOR_SECONDARY = "#0080FF"  # Blue
COLOR_SUCCESS = "#00FF88"  # Green
COLOR_ERROR = "#FF0066"  # Red/Pink
COLOR_BACKGROUND = "#0A0E27"  # Dark blue-black
COLOR_PANEL = "#1A1F3A"  # Dark panel

# Glow effects
GLOW_RADIUS = 20
ANIMATION_DURATION = 300  # milliseconds

# ============================================================================
# IRIS DETECTION SETTINGS
# ============================================================================
# Mediapipe face mesh settings
MEDIAPIPE_MAX_FACES = 1
MEDIAPIPE_MIN_DETECTION_CONFIDENCE = 0.7
MEDIAPIPE_MIN_TRACKING_CONFIDENCE = 0.7

# Iris extraction settings
IRIS_REGION_SIZE = 150  # Size of extracted iris region
IRIS_CIRCLE_COLOR = (0, 255, 255)  # Cyan in BGR
IRIS_CIRCLE_THICKNESS = 2

# ============================================================================
# FINGERPRINT SETTINGS
# ============================================================================
# Feature detection algorithm ('ORB' or 'SIFT')
FINGERPRINT_ALGORITHM = 'ORB'

# ORB settings
ORB_NUM_FEATURES = 500
ORB_SCALE_FACTOR = 1.2
ORB_NUM_LEVELS = 8

# Matching settings
MATCH_RATIO_THRESHOLD = 0.75  # Lowe's ratio test

# ============================================================================
# AUDIO FEEDBACK
# ============================================================================
ENABLE_VOICE_FEEDBACK = True
VOICE_RATE = 150  # Words per minute
VOICE_VOLUME = 0.9  # 0.0 to 1.0

# Voice messages
VOICE_IRIS_DETECTED = "Iris detected. Analyzing pattern."
VOICE_IRIS_VERIFIED = "Iris verified. Proceed to fingerprint scan."
VOICE_IRIS_FAILED = "Iris verification failed. Access denied."
VOICE_FINGERPRINT_VERIFIED = "Fingerprint verified."
VOICE_ACCESS_GRANTED = "Identity confirmed. Welcome, Visionary. System core unlocked."
VOICE_ACCESS_DENIED = "Authentication failed. Access denied."

# ============================================================================
# LOGGING
# ============================================================================
LOG_FORMAT = "[{timestamp}] {status} | Iris: {iris_match}% | Fingerprint: {fp_match}% | User: {user}"
TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"

# ============================================================================
# SYSTEM MESSAGES
# ============================================================================
MSG_WELCOME = "VISIONARY ACCESS CONTROL SYSTEM"
MSG_SUBTITLE = "AI-Powered Biometric Authentication"
MSG_IRIS_SCAN = "Position your face for iris scan..."
MSG_IRIS_SCANNING = "Scanning iris pattern..."
MSG_IRIS_SUCCESS = "Iris Verified ✓"
MSG_IRIS_FAIL = "Iris Verification Failed ✗"
MSG_FINGERPRINT_SCAN = "Place fingerprint for verification..."
MSG_FINGERPRINT_SCANNING = "Analyzing fingerprint..."
MSG_FINGERPRINT_SUCCESS = "Fingerprint Verified ✓"
MSG_FINGERPRINT_FAIL = "Fingerprint Verification Failed ✗"
MSG_ACCESS_GRANTED = "🔓 SYSTEM CORE UNLOCKED"
MSG_ACCESS_DENIED = "🔒 ACCESS DENIED"

# ============================================================================
# DEBUG SETTINGS
# ============================================================================
DEBUG_MODE = True
SHOW_FPS = True
SAVE_DEBUG_IMAGES = False
