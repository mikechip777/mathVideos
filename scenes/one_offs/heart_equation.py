"""Replicates the layout and pacing of media/video_samples/mainm_sample.mp4."""

import numpy as np
from manim import FadeIn, ValueTracker, always_redraw, linear

from manim_videos.style import (
    align_x_axis_to_y,
    equal_aspect_lengths,
    equation_block,
    plot_on_axes,
    standard_axes,
    title_block,
)
from manim_videos.templates import VerticalMathScene

EQUATION_LATEX = (
    r"y = x^{2/3} + 0.9 \cdot \sin(kx) \cdot \sqrt{3 - x^2}"
)
X_MIN, X_MAX = -np.sqrt(3) + 0.02, np.sqrt(3) - 0.02

X_RANGE = (-1.85, 1.85)
Y_RANGE = (-1.6, 2.2)
PLOT_WIDTH = 4.5
PLOT_Y_SCALE = 0.72
PLOT_HEIGHT = equal_aspect_lengths(
    X_RANGE, Y_RANGE, width=PLOT_WIDTH, y_scale=PLOT_Y_SCALE
)[1]
EQUATION_BUFF = 0.5


def heart_curve(x: float, k: float) -> float:
    """Heart curve — uses |x|^(2/3) so y stays inside the axes."""
    envelope = np.sqrt(np.maximum(0.0, 3.0 - x * x))
    return np.abs(x) ** (2 / 3) + 0.9 * np.sin(k * x) * envelope


class HeartEquation(VerticalMathScene):
    """Heart equation video — same structure as mainm_sample.mp4."""

    def construct(self) -> None:
        title_grp = title_block("Heart Equation")
        axes, axes_grp = standard_axes(
            x_range=X_RANGE,
            y_range=Y_RANGE,
            x_length=PLOT_WIDTH,
            y_length=PLOT_HEIGHT,
            content_y=0,
        )
        align_x_axis_to_y(axes_grp, axes, y=0)

        self.play(FadeIn(title_grp), run_time=0.8)
        self.play(FadeIn(axes_grp), run_time=0.6)

        k_tracker = ValueTracker(8)

        def make_graph():
            k = k_tracker.get_value()
            x_step = 0.02 if k < 40 else (0.008 if k < 80 else 0.004)
            return plot_on_axes(
                axes,
                lambda x: heart_curve(x, k),
                x_range=(X_MIN, X_MAX),
                x_step=x_step,
            )

        graph = always_redraw(make_graph)
        self.add(graph)
        self.bring_to_front(graph)

        # Place equation below the full graph (bottom of axes frame)
        eq_grp = equation_block(
            EQUATION_LATEX,
            font_size=30,
            anchor=axes,
            buff=EQUATION_BUFF,
        )
        self.play(FadeIn(eq_grp), run_time=0.5)

        self.play(k_tracker.animate.set_value(120), run_time=14, rate_func=linear)
        self.wait(6)
