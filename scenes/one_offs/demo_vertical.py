from manim import FadeOut, MathTex, UP

from manim_videos.templates import VerticalMathScene


class DemoVertical(VerticalMathScene):
    """Smoke-test scene for TikTok layout and rendering."""

    def construct(self) -> None:
        hook = self.show_hook("Math in 60 seconds")
        self.wait(0.5)
        self.play(hook.animate.scale(0.85).to_edge(UP, buff=1.0))
        self.wait(0.3)

        eq = MathTex(r"a^2 + b^2 = c^2")
        eq.scale(1.2)
        self.play(FadeOut(hook), eq.animate.shift([0, -0.5, 0]))
        self.wait(1)

        self.show_caption("Follow for more proofs")
