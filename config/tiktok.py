"""TikTok / vertical short-form video preset (9:16)."""

from manim import config

from manim_videos.constants import EXPORT_HEIGHT, EXPORT_WIDTH, TARGET_FPS

# Matches reference sample aspect ratio; export at 1080p for upload quality
TIKTOK_WIDTH = EXPORT_WIDTH
TIKTOK_HEIGHT = EXPORT_HEIGHT
TIKTOK_FRAME_WIDTH = 9
TIKTOK_FRAME_HEIGHT = 16
TIKTOK_FPS = TARGET_FPS

# Reference sample native resolution (576×1024) — use for fast previews if needed
SAMPLE_WIDTH = 576
SAMPLE_HEIGHT = 1024


def apply_tiktok_preset(*, preview: bool = False) -> None:
    """Apply 9:16 resolution and frame geometry for vertical social video."""
    if preview:
        config.pixel_width = SAMPLE_WIDTH
        config.pixel_height = SAMPLE_HEIGHT
    else:
        config.pixel_width = TIKTOK_WIDTH
        config.pixel_height = TIKTOK_HEIGHT
    # Frame must stay 9:16 so circles/text are not stretched (do not derive from -ql pixels)
    config.frame_width = TIKTOK_FRAME_WIDTH
    config.frame_height = TIKTOK_FRAME_HEIGHT
    config.frame_rate = TIKTOK_FPS
