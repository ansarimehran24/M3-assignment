"""
Scene 1 — The Hook (0:00 - 0:35)
Dark screen -> single ivory point -> reveal landscape z = f(x,y) ->
candidate paths branching outward -> title: THE GRADIENT.
"""

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow3D,
    Create,
    Dot3D,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Surface,
    Text,
    ThreeDAxes,
    ThreeDScene,
    VGroup,
    smooth,
)
import numpy as np

from config import (
    AMBER,
    BG_COLOR,
    COURSE_LABEL,
    FONT_SANS,
    LAVENDER,
    MUTED_GRAY,
    SLATE_GRID,
    TEAL,
    TEAL_SUBDUED,
    TEXT_COLOR,
    VIDEO_TITLE,
)
from timing_helper import get_segment_duration, wait_remaining


class Scene01Hook(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES, zoom=0.9)

        d1 = get_segment_duration("s01_01", 5.6)
        d2 = get_segment_duration("s01_02", 9.0)
        d3 = get_segment_duration("s01_03", 10.4)
        d4 = get_segment_duration("s01_04", 5.4)

        # Subtle top course header (Opening Frame requirement)
        header = Text(COURSE_LABEL, font=FONT_SANS, font_size=18, color=MUTED_GRAY)
        header.to_edge(UP, buff=0.32)
        self.add_fixed_in_frame_mobjects(header)

        axes = ThreeDAxes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-2.2, 2.2, 1],
            z_range=[0, 3.5, 1],
            x_length=5.6,
            y_length=5.6,
            z_length=3.2,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.5, "include_tip": False},
        ).shift(DOWN * 0.25)

        surface = Surface(
            lambda u, v: axes.c2p(u, v, (u**2 + v**2) / 2.0),
            u_range=[-1.9, 1.9],
            v_range=[-1.9, 1.9],
            resolution=(26, 26),
            checkerboard_colors=False,
            fill_color=TEAL,
            fill_opacity=0.28,
            stroke_color=TEAL_SUBDUED,
            stroke_width=0.7,
        )

        p_surf = Dot3D(point=axes.c2p(1, 1, 1), radius=0.09, color=TEXT_COLOR)
        p_label = MathTex(r"z = f(x, y)", color=TEAL).scale(0.85)
        p_label.to_corner(UP + LEFT, buff=0.55).shift(DOWN * 0.45)

        # Segment 1: Dark screen -> single point -> gradually reveal landscape
        self.play(FadeIn(header, run_time=0.8), FadeIn(p_surf, scale=0.4, run_time=1.2))
        self.play(Create(axes, run_time=1.2), FadeIn(surface, run_time=2.0))
        self.add_fixed_in_frame_mobjects(p_label)
        self.play(FadeIn(p_label, run_time=0.8))
        wait_remaining(self, d1, 4.4)

        # Segment 2: Guiding question while slowly orbiting the point
        self.begin_ambient_camera_rotation(rate=0.08)
        question = Text(
            "Which direction climbs uphill fastest?",
            font=FONT_SANS,
            font_size=26,
            color=TEXT_COLOR,
        ).to_corner(UP + LEFT, buff=0.55).shift(DOWN * 1.15)
        self.add_fixed_in_frame_mobjects(question)
        self.play(FadeIn(question, run_time=1.0))
        wait_remaining(self, d2, 1.0)

        # Segment 3: Candidate paths branching outward with different slopes
        # Tangent vectors on z = (x^2+y^2)/2 at (1,1,1): (dx, dy, dx + dy)
        candidate_dirs = [
            ((-1.0, 1.0), MUTED_GRAY, 0.7),   # Level contour direction (slope 0)
            ((1.0, 0.0), LAVENDER, 0.7),      # Pure x direction (slope 1)
            ((0.0, 1.0), LAVENDER, 0.7),      # Pure y direction (slope 1)
            ((-0.5, -0.5), MUTED_GRAY, 0.6),  # Downhill
            ((0.707, 0.707), AMBER, 0.85),    # Steepest ascent (slope sqrt(2))
        ]
        arrows = VGroup()
        for (dx, dy), col, scale_len in candidate_dirs:
            dz = dx + dy
            start = axes.c2p(1, 1, 1)
            end = axes.c2p(1 + dx * scale_len, 1 + dy * scale_len, 1 + dz * scale_len)
            arr = Arrow3D(start=start, end=end, color=col, thickness=0.022, height=0.14, base_radius=0.05)
            arrows.add(arr)

        for arr in arrows:
            self.play(FadeIn(arr, run_time=0.75))
        wait_remaining(self, d3, 0.75 * len(arrows))

        # Segment 4: Reveal Title — THE GRADIENT
        self.stop_ambient_camera_rotation()
        title = Text(VIDEO_TITLE, font=FONT_SANS, font_size=64, weight="BOLD", color=TEXT_COLOR)
        subtitle = Text(
            "Finding the direction of steepest ascent.",
            font=FONT_SANS,
            font_size=28,
            color=AMBER,
        )
        accent_line = Line(LEFT * 2.2, RIGHT * 2.2, color=TEAL, stroke_width=2.5)
        title_group = VGroup(title, accent_line, subtitle).arrange(DOWN, buff=0.22)
        title_group.move_to(UP * 0.25)

        self.add_fixed_in_frame_mobjects(title_group)
        self.play(
            FadeOut(question, run_time=0.6),
            FadeOut(p_label, run_time=0.6),
            surface.animate.set_opacity(0.14),
            FadeIn(title_group, shift=UP * 0.2, run_time=1.2, rate_func=smooth),
        )
        wait_remaining(self, d4, 1.8)

        # Clean fade out
        self.play(
            FadeOut(title_group, run_time=0.7),
            FadeOut(header, run_time=0.7),
            FadeOut(arrows, run_time=0.7),
            FadeOut(p_surf, run_time=0.7),
            FadeOut(surface, run_time=0.7),
            FadeOut(axes, run_time=0.7),
        )
