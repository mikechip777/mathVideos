"""Distance from a point to a line — replicate PointToLine.mp4 style."""

import numpy as np
from manim import (
    BLUE,
    DOWN,
    DR,
    GREEN,
    LEFT,
    ORANGE,
    RED,
    RIGHT,
    UR,
    WHITE,
    YELLOW,
    Axes,
    Angle,
    Brace,
    Create,
    Dot,
    FadeIn,
    Line,
    MathTex,
    RightAngle,
)

from manim_videos.style import equation_block, title_block
from manim_videos.templates import VerticalMathScene

# Line Ax + By + C = 0  (B != 0)
A, B, C = 1, 2, -1
X0, Y0 = 2.5, 2.0


def line_y(x: float) -> float:
    return (-A * x - C) / B


def perpendicular_foot(x0: float, y0: float) -> tuple[float, float]:
    """Foot of perpendicular from (x0, y0) onto Ax + By + C = 0."""
    num = A * x0 + B * y0 + C
    denom = A**2 + B**2
    xq = x0 - A * num / denom
    yq = y0 - B * num / denom
    return xq, yq


class PointToLine(VerticalMathScene):
    def construct(self) -> None:
        title = title_block("Point to Line Distance")
        self.play(FadeIn(title), run_time=0.8)

        axes = Axes(
            x_range=[-1, 4, 1],
            y_range=[-1, 4, 1],
            x_length=5,
            y_length=5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True},
        )
        axes.move_to([0, 0.8, 0])
        self.play(Create(axes), run_time=1.0)

        # Blue line across the visible window
        x_left, x_right = -0.5, 3.5
        p1 = axes.c2p(x_left, line_y(x_left))
        p2 = axes.c2p(x_right, line_y(x_right))
        blue_line = Line(p1, p2, color=BLUE, stroke_width=3)
        line_label = MathTex(r"Ax+By+C=0", color=WHITE).scale(0.65)
        line_label.next_to(p2, DR, buff=0.15)

        # Point P and perpendicular foot Q (same coordinate system via c2p)
        foot_x, foot_y = perpendicular_foot(X0, Y0)
        P = axes.c2p(X0, Y0)
        Q = axes.c2p(foot_x, foot_y)
        y1 = line_y(X0)
        R = axes.c2p(X0, y1)

        dot_P = Dot(P, color=ORANGE, radius=0.06)
        dot_Q = Dot(Q, color=ORANGE, radius=0.06)
        dot_R = Dot(R, color=ORANGE, radius=0.06)
        lbl_P = MathTex(r"(x_0,y_0)", color=WHITE).scale(0.65).next_to(dot_P, UR, buff=0.12)
        lbl_R = MathTex(r"(x_0,y_1)", color=WHITE).scale(0.65).next_to(dot_R, DOWN, buff=0.12)

        self.play(Create(blue_line), FadeIn(line_label), run_time=1.2)
        self.play(FadeIn(dot_P, lbl_P), run_time=0.6)

        # Perpendicular distance d
        seg_d = Line(P, Q, color=RED, stroke_width=3)
        line_through_Q = Line(Q, Q + (p2 - p1), color=BLUE, stroke_width=0)
        right_angle = RightAngle(
            line_through_Q,
            Line(Q, P),
            length=0.22,
            color=WHITE,
        )
        brace_d = Brace(seg_d, direction=LEFT, color=WHITE)
        lbl_d = brace_d.get_tex("d", buff=0.08)

        self.play(Create(seg_d), Create(right_angle), run_time=1.0)
        self.play(FadeIn(brace_d), FadeIn(lbl_d), run_time=0.8)

        # Vertical segment to (x0, y1) on the line
        seg_v = Line(P, R, color=RED, stroke_width=3)
        angle_theta = Angle(
            Line(R, P),
            Line(R, Q),
            radius=0.35,
            color=WHITE,
        )

        self.play(Create(seg_v), FadeIn(dot_R, lbl_R), Create(angle_theta), run_time=1.2)

        # Slope triangle on the line: legs |B| (horizontal) and |A| (vertical)
        tri_origin = axes.c2p(2.2, line_y(2.2))
        tri_h_end = axes.c2p(2.2 + 0.9, line_y(2.2))
        tri_v_end = axes.c2p(2.2 + 0.9, line_y(2.2) + 0.9 * (-A / B))
        leg_B = Line(tri_origin, tri_h_end, color=GREEN, stroke_width=3)
        leg_A = Line(tri_h_end, tri_v_end, color=YELLOW, stroke_width=3)
        tri_right = RightAngle(leg_B, Line(tri_h_end, tri_v_end), length=0.15, color=WHITE)
        lbl_slope = MathTex(r"\text{Slope}=-\frac{A}{B}", color=WHITE).scale(0.6)
        lbl_slope.next_to(tri_v_end, UR, buff=0.1)
        brace_B = Brace(leg_B, DOWN, color=WHITE).get_tex(r"|B|", buff=0.06)
        brace_A = Brace(leg_A, RIGHT, color=WHITE).get_tex(r"|A|", buff=0.06)

        self.play(Create(leg_B), Create(leg_A), Create(tri_right), run_time=1.2)
        self.play(FadeIn(brace_B), FadeIn(brace_A), FadeIn(lbl_slope), run_time=0.8)

        # Bottom equations
        eq1 = equation_block(r"By = -Ax - C", anchor=axes, buff=0.55)
        self.play(FadeIn(eq1), run_time=0.8)

        eq2 = equation_block(
            r"d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}",
            anchor=eq1,
            buff=0.35,
        )
        self.play(FadeIn(eq2), run_time=0.8)

        self.wait(3)
