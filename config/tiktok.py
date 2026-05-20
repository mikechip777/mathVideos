"""TikTok / vertical short-form video preset (9:16)."""

from manim import config

TIKTOK_WIDTH = 1080
TIKTOK_HEIGHT = 1920
TIKTOK_FRAME_WIDTH = 9
TIKTOK_FRAME_HEIGHT = 16
TIKTOK_FPS = 30


def apply_tiktok_preset() -> None:
    """Apply 9:16 resolution and frame geometry for vertical social video."""
    config.pixel_width = TIKTOK_WIDTH
    config.pixel_height = TIKTOK_HEIGHT
    config.frame_width = TIKTOK_FRAME_WIDTH
    config.frame_height = TIKTOK_FRAME_HEIGHT
    config.frame_rate = TIKTOK_FPS
