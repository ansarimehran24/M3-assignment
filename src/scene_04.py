"""
Scene 4 — Why the gradient points uphill (2:00 - 2:55)
Transition 3D surface -> top-down contour map of concentric circles,
show gradient perpendicular to contour at P=(1,1), +grad uphill, -grad downhill.
"""

import math
from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Circle,
    Create,
    Dot,
    Dot3D,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    RightAngle,
    Surface,
    Text,
    ThreeDAxes,
    ThreeDScene,
    ValueTracker,
    VGroup,
    always_redraw,
    smooth,
)

from config import (
    AMBER,
    BG_COLOR,
    FONT_SANS,
    LAVENDER,
    MUTED_GRAY,
    SLATE_GRID,
    TEAL,
    TEAL_SUBDUED,
    TEXT_COLOR,
)
from timing_helper import get_segment_duration, wait_remaining


class Scene04Contours(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=62 * DEGREES, theta=-42 * DEGREES, zoom=0.92)

        d1 = get_segment_duration("s04_01", 10.7)
        d2 = get_segment_duration("s04_02", 10.1)
        d3 = get_segment_duration("s04_03", 10.2)
        d4 = get_segment_duration("s04_04", 11.2)
        d5 = get_segment_duration("s04_05", 13.1)

        # Axes shifted right so left HUD has generous negative space
        axes = ThreeDAxes(
            x_range=[-2.6, 2.6, 1],
            y_range=[-2.6, 2.6, 1],
            z_range=[0, 3.5, 1],
            x_length=5.6,
            y_length=5.6,
            z_length=3.2,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.5, "include_tip": False},
        ).shift(RIGHT * 1.9 + UP * 0.25)

        surface = Surface(
            lambda u, v: axes.c2p(u, v, (u**2 + v**2) / 2.0),
            u_range=[-1.9, 1.9],
            v_range=[-1.9, 1.9],
            resolution=(24, 24),
            checkerboard_colors=False,
            fill_color=TEAL,
            fill_opacity=0.28,
            stroke_color=TEAL_SUBDUED,
            stroke_width=0.6,
        )
        p_3d = Dot3D(point=axes.c2p(1, 1, 1), radius=0.085, color=TEXT_COLOR)

        # Segment 1: Transition from 3D view to top-down view
        self.play(FadeIn(axes, surface, p_3d, run_time=1.0))
        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, zoom=1.0, run_time=3.2, rate_func=smooth)
        self.play(FadeOut(surface, run_time=1.2), FadeOut(p_3d, run_time=0.6))
        wait_remaining(self, d1, 5.4)

        # Segment 2: Concentric contour circles x^2 + y^2 = 2c
        # Scale factor from math coords to scene coords on axes
        unit = axes.x_length / 5.2
        origin = axes.c2p(0, 0, 0)

        levels = [0.25, 0.5, 1.0, 1.5, 2.0, 2.5]
        contours = VGroup()
        contour_labels = VGroup()
        for c in levels:
            r_math = math.sqrt(2.0 * c)
            is_target = abs(c - 1.0) < 1e-6
            circ = Circle(
                radius=r_math * unit,
                color=TEAL if is_target else TEAL_SUBDUED,
                stroke_width=2.8 if is_target else 1.4,
                stroke_opacity=0.95 if is_target else 0.55,
            ).move_to(origin)
            contours.add(circ)
            if c in (0.5, 1.0, 2.0):
                lbl = MathTex(f"f={c:g}", color=TEAL if is_target else MUTED_GRAY).scale(0.55)
                lbl.move_to(origin + DOWN * (r_math * unit + 0.16))
                contour_labels.add(lbl)

        hud_title = Text("Top-Down Contour Map", font=FONT_SANS, font_size=26, weight="BOLD", color=TEXT_COLOR)
        hud_title.to_corner(UP + LEFT, buff=0.55).shift(DOWN * 0.25)
        hud_eq = MathTex(r"\frac{x^2 + y^2}{2} = c", color=TEAL).scale(0.85)
        hud_eq.next_to(hud_title, DOWN, aligned_edge=LEFT, buff=0.35)
        self.add_fixed_in_frame_mobjects(hud_title, hud_eq)

        self.play(Create(contours, run_time=2.5), FadeIn(contour_labels, run_time=1.2), FadeIn(hud_title, hud_eq, run_time=1.0))
        wait_remaining(self, d2, 3.7)

        # Segment 3: Point P=(1,1) and gradient vector [1,1]^T
        p_pt = Dot(axes.c2p(1, 1, 0), radius=0.08, color=TEXT_COLOR)
        p_lbl = MathTex(r"P(1,1)", color=TEXT_COLOR).scale(0.68).next_to(p_pt, UP + LEFT, buff=0.12)
        grad_arr = Arrow(
            axes.c2p(1, 1, 0),
            axes.c2p(2, 2, 0),
            buff=0,
            color=AMBER,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.22,
        )
        grad_lbl = MathTex(r"\nabla f(1,1) = \begin{bmatrix} 1 \\ 1 \end{bmatrix}", color=AMBER).scale(0.82)
        grad_lbl.next_to(hud_eq, DOWN, aligned_edge=LEFT, buff=0.45)
        self.add_fixed_in_frame_mobjects(grad_lbl)

        self.play(FadeIn(p_pt, p_lbl, run_time=0.9))
        self.play(Create(grad_arr, run_time=1.4), FadeIn(grad_lbl, run_time=1.0))
        wait_remaining(self, d3, 2.3)

        # Segment 4: Perpendicular to contour tangent; zero change along contour
        # Tangent line at (1,1) has direction (-1, 1)
        tan_line = Line(
            axes.c2p(1 - 0.85, 1 + 0.85, 0),
            axes.c2p(1 + 0.85, 1 - 0.85, 0),
            color=TEXT_COLOR,
            stroke_width=2.2,
        )
        # Right angle between tangent line (towards (0.15, 1.85)) and gradient (towards (2, 2))
        rt_angle = RightAngle(
            Line(axes.c2p(1, 1, 0), axes.c2p(0.15, 1.85, 0)),
            Line(axes.c2p(1, 1, 0), axes.c2p(2, 2, 0)),
            length=0.24,
            color=TEXT_COLOR,
            stroke_width=2.0,
        )
        ortho_eq = MathTex(
            r"\nabla f \perp \text{contour} \;\; (\Delta f = 0 \text{ along curve})",
            color=TEXT_COLOR,
        ).scale(0.68)
        ortho_eq.next_to(grad_lbl, DOWN, aligned_edge=LEFT, buff=0.4)
        self.add_fixed_in_frame_mobjects(ortho_eq)

        # Brief dot sliding along contour to show constant f = 1
        ang = ValueTracker(math.pi / 4)
        slider = always_redraw(
            lambda: Dot(
                axes.c2p(math.sqrt(2) * math.cos(ang.get_value()), math.sqrt(2) * math.sin(ang.get_value()), 0),
                radius=0.065,
                color=TEAL,
            )
        )
        self.play(Create(tan_line, run_time=1.0), Create(rt_angle, run_time=0.8), FadeIn(ortho_eq, run_time=1.0))
        self.play(FadeIn(slider, run_time=0.4))
        self.play(ang.animate.set_value(math.pi / 4 + 0.45), run_time=1.5, rate_func=smooth)
        self.play(ang.animate.set_value(math.pi / 4 - 0.45), run_time=1.5, rate_func=smooth)
        self.play(FadeOut(slider, run_time=0.4))
        wait_remaining(self, d4, 6.6)

        # Segment 5: +grad uphill vs -grad downhill
        neg_grad = Arrow(
            axes.c2p(1, 1, 0),
            axes.c2p(0.25, 0.25, 0),
            buff=0,
            color=LAVENDER,
            stroke_width=4.5,
            max_tip_length_to_length_ratio=0.25,
        )
        uphill_lbl = Text("Uphill (+∇f)", font=FONT_SANS, font_size=18, color=AMBER).next_to(grad_arr.get_end(), UP + RIGHT, buff=0.1)
        downhill_lbl = Text("Downhill (−∇f)", font=FONT_SANS, font_size=18, color=LAVENDER).next_to(neg_grad.get_end(), DOWN + LEFT, buff=0.1)

        self.play(Create(neg_grad, run_time=1.4), FadeIn(uphill_lbl, downhill_lbl, run_time=1.0))
        wait_remaining(self, d5, 2.4)

        self.play(
            FadeOut(VGroup(hud_title, hud_eq, grad_lbl, ortho_eq), run_time=0.7),
            FadeOut(axes, contours, contour_labels, p_pt, p_lbl, grad_arr, neg_grad, tan_line, rt_angle, uphill_lbl, downhill_lbl, run_time=0.7),
        )
