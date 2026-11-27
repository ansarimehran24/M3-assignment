"""
Scene 5 — Test different directions (2:55 - 4:10)
Compare unit direction u = (1/sqrt(2))[1, 1]^T (D_u f = sqrt(2))
with unit direction v = [1, 0]^T (D_v f = 1), explain dot product and cos(theta).
"""

import math
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Angle,
    Arrow,
    Axes,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Rectangle,
    Scene,
    Text,
    VGroup,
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


class Scene05Directional(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        d1 = get_segment_duration("s05_01", 10.2)
        d2 = get_segment_duration("s05_02", 8.9)
        d3 = get_segment_duration("s05_03", 14.7)
        d4 = get_segment_duration("s05_04", 8.2)
        d5 = get_segment_duration("s05_05", 8.6)
        d6 = get_segment_duration("s05_06", 9.4)
        d7 = get_segment_duration("s05_07", 14.7)

        # Right-side 2D contour plot
        axes = Axes(
            x_range=[-0.5, 3.0, 1],
            y_range=[-0.5, 3.0, 1],
            x_length=5.4,
            y_length=5.4,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.6, "include_tip": True},
        ).shift(RIGHT * 2.5 + UP * 0.25)

        origin = axes.c2p(0, 0)
        unit = axes.x_length / 3.5

        contours = VGroup()
        for c in (0.5, 1.0, 1.5, 2.0, 2.5):
            r = math.sqrt(2.0 * c) * unit
            circ = Circle(
                radius=r,
                color=TEAL if abs(c - 1.0) < 1e-6 else TEAL_SUBDUED,
                stroke_width=2.4 if abs(c - 1.0) < 1e-6 else 1.2,
                stroke_opacity=0.85 if abs(c - 1.0) < 1e-6 else 0.45,
            ).move_to(origin)
            contours.add(circ)

        p_pt = Dot(axes.c2p(1, 1), radius=0.08, color=TEXT_COLOR)
        p_lbl = MathTex(r"P(1,1)", color=TEXT_COLOR).scale(0.65).next_to(p_pt, DOWN + LEFT, buff=0.1)

        # Faint reference gradient vector [1, 1]^T
        grad_arr = Arrow(
            axes.c2p(1, 1),
            axes.c2p(2, 2),
            buff=0,
            color=AMBER,
            stroke_width=3,
            stroke_opacity=0.45,
            max_tip_length_to_length_ratio=0.18,
        )
        grad_tag = MathTex(r"\nabla f", color=AMBER).scale(0.68).next_to(grad_arr.get_end(), UP + RIGHT, buff=0.08)

        hud_title = Text("Comparing Unit Directions", font=FONT_SANS, font_size=26, weight="BOLD", color=TEXT_COLOR)
        hud_title.to_corner(UP + LEFT, buff=0.55).shift(DOWN * 0.2)

        # Segment 1: Set up contour map and P=(1,1)
        self.play(
            Create(axes, run_time=1.2),
            Create(contours, run_time=1.5),
            FadeIn(p_pt, p_lbl, grad_arr, grad_tag, hud_title, run_time=1.2),
        )
        wait_remaining(self, d1, 2.7)

        # Segment 2: Unit vector u = (1/sqrt(2))[1,1]^T
        inv_s2 = 1.0 / math.sqrt(2.0)
        u_arr = Arrow(
            axes.c2p(1, 1),
            axes.c2p(1 + inv_s2, 1 + inv_s2),
            buff=0,
            color=AMBER,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.22,
        )
        u_lbl = MathTex(r"\mathbf{u}", color=AMBER).scale(0.75).next_to(u_arr.get_end(), UP + LEFT, buff=0.08)
        eq_u = MathTex(
            r"\mathbf{u} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            color=AMBER,
        ).scale(0.68).next_to(hud_title, DOWN, aligned_edge=LEFT, buff=0.28)

        self.play(Create(u_arr, run_time=1.2), FadeIn(u_lbl, eq_u, run_time=1.0))
        wait_remaining(self, d2, 2.2)

        # Segment 3: Directional derivative D_u f(1,1) = sqrt(2)
        eq_du = MathTex(
            r"D_{\mathbf{u}} f(1,1) = \nabla f \cdot \mathbf{u} = \sqrt{2} \approx 1.414",
            color=AMBER,
        ).scale(0.66).next_to(eq_u, DOWN, aligned_edge=LEFT, buff=0.22)

        # Height-gain comparison bar chart on lower-left (strictly below equations, above y=-2.55)
        bar_base_y = -2.38
        bar_x_u = -5.4
        bar_x_v = -3.9
        max_bar_h = 1.05
        bar_u = Rectangle(width=0.52, height=max_bar_h, color=AMBER, fill_color=AMBER, fill_opacity=0.82)
        bar_u.move_to([bar_x_u, bar_base_y + max_bar_h / 2, 0])
        bar_u_val = MathTex(r"\sqrt{2}", color=AMBER).scale(0.58).next_to(bar_u, UP, buff=0.08)
        bar_u_cap = MathTex(r"D_{\mathbf{u}}f", color=TEXT_COLOR).scale(0.56).next_to(bar_u, DOWN, buff=0.1)

        self.play(FadeIn(eq_du, shift=RIGHT * 0.15, run_time=1.2))
        self.play(FadeIn(bar_u, shift=UP * 0.2, run_time=1.2), FadeIn(bar_u_val, bar_u_cap, run_time=0.8))
        wait_remaining(self, d3, 2.4)

        # Segment 4: Alternative unit vector v = [1, 0]^T
        v_arr = Arrow(
            axes.c2p(1, 1),
            axes.c2p(2, 1),
            buff=0,
            color=LAVENDER,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.22,
        )
        v_lbl = MathTex(r"\mathbf{v}", color=LAVENDER).scale(0.75).next_to(v_arr.get_end(), DOWN + RIGHT, buff=0.08)
        eq_v = MathTex(
            r"\mathbf{v} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}",
            color=LAVENDER,
        ).scale(0.68).next_to(eq_du, DOWN, aligned_edge=LEFT, buff=0.26)

        self.play(Create(v_arr, run_time=1.2), FadeIn(v_lbl, eq_v, run_time=1.0))
        wait_remaining(self, d4, 2.2)

        # Segment 5: D_v f(1,1) = 1
        eq_dv = MathTex(
            r"D_{\mathbf{v}} f(1,1) = \nabla f \cdot \mathbf{v} = 1",
            color=LAVENDER,
        ).scale(0.66).next_to(eq_v, DOWN, aligned_edge=LEFT, buff=0.22)

        bar_h_v = max_bar_h * (1.0 / math.sqrt(2.0))
        bar_v = Rectangle(width=0.52, height=bar_h_v, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.82)
        bar_v.move_to([bar_x_v, bar_base_y + bar_h_v / 2, 0])
        bar_v_val = MathTex(r"1", color=LAVENDER).scale(0.58).next_to(bar_v, UP, buff=0.08)
        bar_v_cap = MathTex(r"D_{\mathbf{v}}f", color=TEXT_COLOR).scale(0.56).next_to(bar_v, DOWN, buff=0.1)

        self.play(FadeIn(eq_dv, shift=RIGHT * 0.15, run_time=1.2))
        self.play(FadeIn(bar_v, shift=UP * 0.2, run_time=1.2), FadeIn(bar_v_val, bar_v_cap, run_time=0.8))
        wait_remaining(self, d5, 2.4)

        # Segment 6: Dot product formula & angle theta
        theta_arc = Angle(
            Line(axes.c2p(1, 1), axes.c2p(2, 1)),
            Line(axes.c2p(1, 1), axes.c2p(2, 2)),
            radius=0.45,
            color=TEXT_COLOR,
            stroke_width=2.2,
        )
        theta_lbl = MathTex(r"\theta", color=TEXT_COLOR).scale(0.65).move_to(axes.c2p(1.52, 1.22))
        proj_line = DashedLine(
            axes.c2p(2, 2),
            axes.c2p(2, 1),
            color=MUTED_GRAY,
            stroke_width=1.8,
            dash_length=0.08,
        )
        eq_dot = MathTex(
            r"D_{\mathbf{w}}f = \|\nabla f\|\,\|\mathbf{w}\|\cos\theta",
            color=TEAL,
        ).scale(0.68).next_to(eq_dv, DOWN, aligned_edge=LEFT, buff=0.26)

        self.play(Create(theta_arc, run_time=0.9), FadeIn(theta_lbl, run_time=0.7), Create(proj_line, run_time=0.8))
        self.play(FadeIn(eq_dot, run_time=1.2))
        wait_remaining(self, d6, 2.9)

        # Segment 7: Maximum at theta = 0 => ||grad f(1,1)|| = sqrt(2)
        eq_max = MathTex(
            r"\theta = 0 \implies \max D_{\mathbf{u}} f = \|\nabla f(1,1)\| = \sqrt{2}",
            color=AMBER,
        ).scale(0.72).next_to(bar_v, RIGHT, buff=0.55).align_to(bar_u, DOWN)
        # Keep eq_max cleanly on the right-bottom area? Actually axes is at RIGHT*2.5, so let's place eq_max under axes?
        # Wait: keep above y = -2.6! Let's place eq_max at bottom-right above y=-2.5:
        eq_max.move_to([2.5, -2.35, 0])

        self.play(
            FadeIn(eq_max, shift=UP * 0.15, run_time=1.4),
            u_arr.animate.set_stroke(width=8),
            run_time=1.4,
            rate_func=smooth,
        )
        wait_remaining(self, d7, 1.4)

        self.play(
            FadeOut(
                VGroup(
                    axes, contours, p_pt, p_lbl, grad_arr, grad_tag,
                    u_arr, u_lbl, v_arr, v_lbl, theta_arc, theta_lbl, proj_line,
                    hud_title, eq_u, eq_du, eq_v, eq_dv, eq_dot, eq_max,
                    bar_u, bar_u_val, bar_u_cap, bar_v, bar_v_val, bar_v_cap,
                ),
                run_time=0.8,
            )
        )
