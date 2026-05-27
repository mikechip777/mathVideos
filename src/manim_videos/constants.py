"""Visual constants matched to media/video_samples/mainm_sample.mp4."""

from manim import BLUE_C, PINK, RED, WHITE

# --- Background (sample uses pure black) ---
BG_COLOR = "#000000"
PAPER_BG_COLOR = "#FCFCF8"
PAPER_LINE_COLOR = "#6F8FB2"
PAPER_MARGIN_COLOR = "#A95F5F"
PAPER_TEXT_COLOR = "#1F1A17"
PAPER_FONT_NAME = "Comic Neue"
PAPER_LINE_SPACING = 0.72
PAPER_TOP_OFFSET = 1.2
PAPER_BOTTOM_PADDING = 0.6
PAPER_MARGIN_X = 1.0
PAPER_DESK_COLOR = "#DDD7CB"
PAPER_SHADOW_COLOR = "#BDB4A4"
PAPER_SHEET_WIDTH_PAD = 0.35
PAPER_SHEET_HEIGHT_PAD = 0.45

# --- Typography ---
TITLE_COLOR = "#E8A87C"  # warm salmon title text
EQUATION_COLOR = WHITE
AXIS_COLOR = WHITE
PLOT_COLOR = RED

# --- Box borders (sample: pink title, cyan equation) ---
TITLE_BOX_COLOR = PINK
EQUATION_BOX_COLOR = BLUE_C

# Font sizes tuned for 9×16 vertical frame
TITLE_FONT_SIZE = 40
EQUATION_FONT_SIZE = 36
AXIS_LABEL_FONT_SIZE = 28

# --- Video (sample: 576×1024 @ 30fps; export at 1080×1920 for upload quality) ---
REFERENCE_WIDTH = 576
REFERENCE_HEIGHT = 1024
EXPORT_WIDTH = 1080
EXPORT_HEIGHT = 1920
TARGET_FPS = 30
TARGET_DURATION_SEC = 24  # sample length ~24s

# --- Layout zones (Manim units, frame 9×16) ---
TITLE_Y = 5.8
CONTENT_Y = 0.8
EQUATION_Y = -5.2

BOX_CORNER_RADIUS = 0.15
BOX_BUFF = 0.22
TITLE_BOX_STROKE = 2.5
EQUATION_BOX_STROKE = 2.5

# Axes sizing for center panel
AXES_WIDTH = 5.5
AXES_HEIGHT = 4.2
AXES_STROKE = 1.5

# TikTok UI safe margins
MARGIN_X = 0.5
MARGIN_TOP = 0.8
MARGIN_BOTTOM = 1.0
