"""
Configuration settings and constants for the LinkedIn Translator application.
Defines UI appearance, colour palettes, window dimensions, supported translation
modes, and application metadata.
"""

# ==========================================
# Application Metadata
# ==========================================
APP_NAME = "LinkedIn Translator"
APP_SUBTITLE = "Turning everyday moments into extraordinary milestones."
APP_TAGLINE = "Because every little thing deserves a LinkedIn announcement. 🚀"
APP_VERSION = "1.0.0"

# ==========================================
# Window Dimensions
# ==========================================
WINDOW_WIDTH = 1120
WINDOW_HEIGHT = 740
MIN_WINDOW_WIDTH = 940
MIN_WINDOW_HEIGHT = 620

# ==========================================
# Color Palette (LinkedIn-inspired modern styling)
# ==========================================
# LinkedIn official blue branding: #0A66C2, hover #004182
COLOR_PRIMARY_BLUE = "#0A66C2"
COLOR_PRIMARY_HOVER = "#004182"

# Secondary / Accent Colors
COLOR_ACCENT_ORANGE = "#E7A33E"
COLOR_SUCCESS_GREEN = "#057642"
COLOR_SUCCESS_HOVER = "#03542E"
COLOR_MUTED_GRAY = "#666666"

# Card and Surface Backgrounds for Light & Dark Modes
COLOR_FRAME_LIGHT = "#F4F6F8"
COLOR_FRAME_DARK = "#1E232A"

COLOR_TEXTBOX_LIGHT = "#FFFFFF"
COLOR_TEXTBOX_DARK = "#15191E"

COLOR_BORDER_LIGHT = "#D0D7DE"
COLOR_BORDER_DARK = "#30363D"

COLOR_TEXT_PRIMARY_LIGHT = "#191919"
COLOR_TEXT_PRIMARY_DARK = "#EAEAEA"

COLOR_TEXT_MUTED_LIGHT = "#5E5E5E"
COLOR_TEXT_MUTED_DARK = "#8D96A0"

# ==========================================
# Translation Modes
# ==========================================
MODE_CLASSIC = "Classic LinkedIn"
MODE_OVERENTHUSIASTIC = "Overenthusiastic LinkedIn"
MODE_JARGON = "Corporate Jargon Overload"
MODE_HUMBLE_BRAG = "Humble Brag"
MODE_INSPIRATIONAL = "Inspirational Story"
MODE_CEO = "CEO Mode"
MODE_MAX_CRINGE = "Maximum Cringe"

AVAILABLE_MODES = [
    MODE_CLASSIC,
    MODE_OVERENTHUSIASTIC,
    MODE_JARGON,
    MODE_HUMBLE_BRAG,
    MODE_INSPIRATIONAL,
    MODE_CEO,
    MODE_MAX_CRINGE,
]

DEFAULT_MODE = MODE_CLASSIC

# ==========================================
# Input Presets & Examples
# ==========================================
DEFAULT_INPUT_PLACEHOLDER = "I ate food today."

SAMPLE_INPUTS = [
    "I ate food today.",
    "I woke up at 10 AM.",
    "I submitted my assignment.",
    "I drank a glass of water.",
    "I took a 20-minute nap.",
    "I sent an email.",
    "I walked my dog.",
    "I fixed a typo in code.",
    "I washed the dishes.",
    "I did absolutely nothing today.",
]

# Validation limits
MAX_INPUT_LENGTH = 1500

