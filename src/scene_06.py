"""
Scene 6 — Conclusion and credits (4:10 - 4:45+)
Return to contour map + gradient vector, display 3 takeaways one at a time,
end card (THE GRADIENT / The direction of greatest change), and readable credits.
"""

import math
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Axes,
    Circle,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Scene,
    Text,
    VGroup,
    smooth,
)

from config import (
    AMBER,
    BG_COLOR,
    COURSE_LABEL,
    FONT_SANS,
    MUTED_GRAY,
    SLATE_GRID,
    TEAL,
    TEAL_SUBDUED,
    TEXT_COLOR,
    VIDEO_TITLE,
)
from timing_helper import get_segment_duration, wait_remaining


class Scene06Conclusion(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        d1 = get_segment_duration("s06_01", 4.1)
        d2 = get_segment_duration("s06_02", 6.4)
        d3 = get_segment_duration("s06_03", 7.2)
        d4 = get_segment_duration("s06_04", 11.0)

        # Calm contour map on right
        axes = Axes(
            x_range=[-0.5, 2.8, 1],
            y_range=[-0.5, 2.8, 1],
            x_length=4.8,
            y_length=4.8,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.4, "include_tip": False},
        ).shift(RIGHT * 3.1 + UP * 0.25)

        origin = axes.c2p(0, 0)
        unit = axes.x_length / 3.3
        contours = VGroup()
        for c in (0.5, 1.0, 1.5, 2.0):
            circ = Circle(
                radius=math.sqrt(2.0 * c) * unit,
                color=TEAL if abs(c - 1.0) < 1e-6 else TEAL_SUBDUED,
                stroke_width=2.2 if abs(c - 1.0) < 1e-6 else 1.2,
                stroke_opacity=0.8 if abs(c - 1.0) < 1e-6 else 0.45,
            ).move_to(origin)
            contours.add(circ)

        p_pt = Dot(axes.c2p(1, 1), radius=0.075, color=TEXT_COLOR)
        grad_arr = Arrow(
            axes.c2p(1, 1),
            axes.c2p(2, 2),
            buff=0,
            color=AMBER,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.2,
        )
        grad_lbl = MathTex(r"\nabla f(1,1)", color=AMBER).scale(0.72).next_to(grad_arr.get_end(), UP + RIGHT, buff=0.08)

        # Left-side summary title
        summary_hdr = Text("Key Takeaways", font=FONT_SANS, font_size=34, weight="BOLD", color=TEXT_COLOR)
        summary_hdr.to_corner(UP + LEFT, buff=0.65).shift(DOWN * 0.25)

        # Segment 1: Return to contour map & summary header
        self.play(
            FadeIn(axes, contours, p_pt, grad_arr, grad_lbl, run_time=1.4),
            FadeIn(summary_hdr, shift=RIGHT * 0.2, run_time=1.0),
        )
        wait_remaining(self, d1, 1.4)

        # Segment 2: Takeaway 1
        t1 = VGroup(
            Text("1. Combines partial derivatives", font=FONT_SANS, font_size=24, color=TEAL),
            MathTex(r"\nabla f(x,y) = \begin{bmatrix} \partial f/\partial x \\ \partial f/\partial y \end{bmatrix}", color=TEXT_COLOR).scale(0.75),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        t1.next_to(summary_hdr, DOWN, aligned_edge=LEFT, buff=0.45)
        self.play(FadeIn(t1, shift=RIGHT * 0.15, run_time=1.2))
        wait_remaining(self, d2, 1.2)

        # Segment 3: Takeaway 2
        t2 = VGroup(
            Text("2. Points in steepest ascent", font=FONT_SANS, font_size=24, color=AMBER),
            Text("Perpendicular to contour lines toward higher values.", font=FONT_SANS, font_size=18, color=MUTED_GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        t2.next_to(t1, DOWN, aligned_edge=LEFT, buff=0.42)
        self.play(FadeIn(t2, shift=RIGHT * 0.15, run_time=1.2))
        wait_remaining(self, d3, 1.2)

        # Segment 4: Takeaway 3
        t3 = VGroup(
            Text("3. Magnitude is max slope", font=FONT_SANS, font_size=24, color=TEXT_COLOR),
            MathTex(r"\max D_{\mathbf{u}}f(1,1) = \|\nabla f(1,1)\| = \sqrt{2}", color=AMBER).scale(0.75),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        t3.next_to(t2, DOWN, aligned_edge=LEFT, buff=0.42)
        self.play(FadeIn(t3, shift=RIGHT * 0.15, run_time=1.2))
        wait_remaining(self, d4, 1.2)

        # End Card: THE GRADIENT — The direction of greatest change.
        self.play(
            FadeOut(VGroup(axes, contours, p_pt, grad_arr, grad_lbl, summary_hdr, t1, t2, t3), run_time=0.9)
        )

        end_title = Text(VIDEO_TITLE, font=FONT_SANS, font_size=62, weight="BOLD", color=TEXT_COLOR)
        end_line = Line(LEFT * 2.2, RIGHT * 2.2, color=TEAL, stroke_width=2.5)
        end_sub = Text("The direction of greatest change.", font=FONT_SANS, font_size=28, color=AMBER)
        end_card = VGroup(end_title, end_line, end_sub).arrange(DOWN, buff=0.22)
        self.play(FadeIn(end_card, shift=UP * 0.15, run_time=1.0, rate_func=smooth))
        self.wait(2.2)
        self.play(FadeOut(end_card, run_time=0.8))

        # Credits Frame (leave enough time to read)
        cred_hdr = Text("CREDITS & DISCLOSURE", font=FONT_SANS, font_size=24, weight="BOLD", color=TEAL)
        cred_rule = Line(LEFT * 2.8, RIGHT * 2.8, color=SLATE_GRID, stroke_width=1.8)
        cred_lines = VGroup(
            Text(f"Course: {COURSE_LABEL}", font=FONT_SANS, font_size=20, color=TEXT_COLOR),
            Text("Animation: Python 3 & Manim Community Edition", font=FONT_SANS, font_size=20, color=TEXT_COLOR),
            Text("Narration: AI-Generated Voice (Edge TTS — en-US-AriaNeural)", font=FONT_SANS, font_size=20, color=TEXT_COLOR),
            Text("AI Assistance: Scripting, coding, narration, and visual production", font=FONT_SANS, font_size=20, color=MUTED_GRAY),
            Text("Sources: Standard Multivariable Calculus & Linear Algebra Concepts", font=FONT_SANS, font_size=20, color=MUTED_GRAY),
            Text("Audio Track: Narration only (no background music)", font=FONT_SANS, font_size=18, color=MUTED_GRAY),
        ).arrange(DOWN, buff=0.24)
        credits_group = VGroup(cred_hdr, cred_rule, cred_lines).arrange(DOWN, buff=0.35)

        self.play(FadeIn(credits_group, run_time=1.0))
        self.wait(6.0)
        self.play(FadeOut(credits_group, run_time=0.8))
