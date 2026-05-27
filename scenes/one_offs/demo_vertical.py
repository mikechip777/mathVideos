"""Quick smoke test using the reference video format."""

from manim_videos.templates import VerticalMathScene


class DemoVertical(VerticalMathScene):
    """Minimal scene to verify title + equation box layout."""

    def construct(self) -> None:
        self.show_format_intro("Demo", r"E = mc^2")
        self.wait(2)
