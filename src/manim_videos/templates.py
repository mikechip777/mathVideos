from manim import FadeIn, Scene, VGroup

from config.tiktok import apply_tiktok_preset
from manim_videos.constants import BG_COLOR
from manim_videos.style import equation_block, standard_axes, title_block


class VerticalMathScene(Scene):
    """
    Base scene matching mainm_sample.mp4 layout:
    black background, title box (top), content (center), equation box (bottom).
    """

    def setup(self) -> None:
        apply_tiktok_preset()
        self.camera.background_color = BG_COLOR

    def show_format_intro(
        self,
        title: str,
        equation_latex: str,
        *,
        run_time: float = 1.0,
    ) -> tuple[VGroup, VGroup]:
        """Reveal title and equation boxes (reference video structure)."""
        title_grp = title_block(title)
        eq_grp = equation_block(equation_latex)
        self.play(FadeIn(title_grp), FadeIn(eq_grp), run_time=run_time)
        return title_grp, eq_grp

    def add_standard_axes(self, **kwargs):
        """Create and add minimalist axes in the center panel."""
        axes, group = standard_axes(**kwargs)
        self.add(group)
        return axes
