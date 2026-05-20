from manim import FadeIn, Scene, Text, Write

from config.tiktok import apply_tiktok_preset
from manim_videos.constants import (
    ACCENT_COLOR,
    BG_COLOR,
    BODY_FONT_SIZE,
    TITLE_COLOR,
    TITLE_FONT_SIZE,
)
from manim_videos.layout import caption_zone, center_safe, title_zone


class VerticalMathScene(Scene):
    """Base scene with TikTok preset, background, and common helpers."""

    def setup(self) -> None:
        apply_tiktok_preset()
        self.camera.background_color = BG_COLOR

    def show_hook(self, text: str, run_time: float = 1.0) -> Text:
        hook = Text(text, font_size=TITLE_FONT_SIZE, color=ACCENT_COLOR)
        title_zone(hook)
        center_safe(hook)
        self.play(FadeIn(hook), run_time=run_time)
        return hook

    def show_title(self, text: str, run_time: float = 1.0) -> Text:
        title = Text(text, font_size=TITLE_FONT_SIZE, color=TITLE_COLOR)
        title_zone(title)
        center_safe(title)
        self.play(Write(title), run_time=run_time)
        return title

    def show_caption(self, text: str, run_time: float = 0.8) -> Text:
        caption = Text(text, font_size=BODY_FONT_SIZE, color=TITLE_COLOR)
        caption_zone(caption)
        center_safe(caption)
        self.play(FadeIn(caption), run_time=run_time)
        return caption
