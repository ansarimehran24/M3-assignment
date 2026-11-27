"""
Scene 2 — What are we looking at? (0:35 - 1:15)
Introduce f(x,y) = (x^2 + y^2)/2, show (x,y) on ground plane mapping to z,
highlight P=(1,1) and f(1,1)=1.
"""

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    DashedLine,
    Dot3D,
    FadeIn,
    FadeOut,
    MathTex,
    Surface,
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
    MUTED_GRAY,
    SLATE_GRID,
    TEAL,
    TEAL_SUBDUED,
    TEXT_COLOR,
)
from timing_helper import get_segment_duration, wait_remaining


class Scene02Function(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES, zoom=0.92)

        d1 = get_segment_duration("s02_01", 10.2)
        d2 = get_segment_duration("s02_02", 12.4)
        d3 = get_segment_duration("s02_03", 6.4)
        d4 = get_segment_duration("s02_04", 13.8)

        axes = ThreeDAxes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-2.2, 2.2, 1],
            z_range=[0, 3.5, 1],
            x_length=5.6,
            y_length=5.6,
            z_length=3.2,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.6, "include_tip": True},
        ).shift(RIGHT * 1.4 + DOWN * 0.2)

        x_lbl = MathTex("x", color=MUTED_GRAY).scale(0.75).move_to(axes.c2p(2.45, 0, 0))
        y_lbl = MathTex("y", color=MUTED_GRAY).scale(0.75).move_to(axes.c2p(0, 2.45, 0))
        z_lbl = MathTex("z", color=MUTED_GRAY).scale(0.75).move_to(axes.c2p(0, 0, 3.7))

        surface = Surface(
            lambda u, v: axes.c2p(u, v, (u**2 + v**2) / 2.0),
            u_range=[-1.85, 1.85],
            v_range=[-1.85, 1.85],
            resolution=(26, 26),
            checkerboard_colors=False,
            fill_color=TEAL,
            fill_opacity=0.30,
            stroke_color=TEAL_SUBDUED,
            stroke_width=0.7,
        )

        # Left-side clean mathematical HUD (kept above y = -2.6)
        eq_func = MathTex(r"f(x, y) = \frac{x^2 + y^2}{2}", color=TEXT_COLOR).scale(0.95)
        eq_func.to_corner(UP + LEFT, buff=0.6).shift(DOWN * 0.3)

        # Segment 1: Introduce surface and equation
        self.add_fixed_in_frame_mobjects(eq_func)
        self.play(
            Create(axes, run_time=1.4),
            FadeIn(x_lbl, y_lbl, z_lbl, run_time=1.0),
            FadeIn(eq_func, shift=RIGHT * 0.2, run_time=1.2),
        )
        self.play(Create(surface, run_time=2.4))
        wait_remaining(self, d1, 4.8)

        # Segment 2: Input pair (x, y) on ground plane maps to height z on surface
        tx = ValueTracker(-0.8)
        ty = ValueTracker(0.6)

        dot_xy = always_redraw(
            lambda: Dot3D(
                point=axes.c2p(tx.get_value(), ty.get_value(), 0),
                radius=0.075,
                color=AMBER,
            )
        )
        dot_z = always_redraw(
            lambda: Dot3D(
                point=axes.c2p(
                    tx.get_value(),
                    ty.get_value(),
                    (tx.get_value() ** 2 + ty.get_value() ** 2) / 2.0,
                ),
                radius=0.085,
                color=TEXT_COLOR,
            )
        )
        drop_line = always_redraw(
            lambda: DashedLine(
                axes.c2p(tx.get_value(), ty.get_value(), 0),
                axes.c2p(
                    tx.get_value(),
                    ty.get_value(),
                    (tx.get_value() ** 2 + ty.get_value() ** 2) / 2.0,
                ),
                color=AMBER,
                stroke_width=2.2,
                dash_length=0.09,
            )
        )

        note_map = MathTex(r"(x, y) \;\longmapsto\; z = f(x, y)", color=TEAL).scale(0.8)
        note_map.next_to(eq_func, DOWN, aligned_edge=LEFT, buff=0.45)
        self.add_fixed_in_frame_mobjects(note_map)

        self.play(FadeIn(dot_xy, dot_z, drop_line, note_map, run_time=1.0))
        self.play(tx.animate.set_value(0.9), ty.animate.set_value(-0.9), run_time=3.2, rate_func=smooth)
        self.play(tx.animate.set_value(-0.5), ty.animate.set_value(-1.1), run_time=2.8, rate_func=smooth)
        wait_remaining(self, d2, 7.0)

        # Segment 3: Focus on P = (1, 1)
        self.play(tx.animate.set_value(1.0), ty.animate.set_value(1.0), run_time=2.0, rate_func=smooth)
        p_eq = MathTex(r"P = (1, 1)", color=TEXT_COLOR).scale(0.9)
        p_eq.next_to(note_map, DOWN, aligned_edge=LEFT, buff=0.55)
        self.add_fixed_in_frame_mobjects(p_eq)
        self.play(FadeIn(p_eq, shift=RIGHT * 0.15, run_time=1.0))
        wait_remaining(self, d3, 3.0)

        # Segment 4: Compute f(1, 1) = (1^2 + 1^2)/2 = 1
        eval_eq = MathTex(
            r"f(1, 1) = \frac{1^2 + 1^2}{2} = 1",
            color=AMBER,
        ).scale(0.9)
        eval_eq.next_to(p_eq, DOWN, aligned_edge=LEFT, buff=0.4)
        self.add_fixed_in_frame_mobjects(eval_eq)

        # Subtle dashed guide to z=1 on z-axis
        z_guide = DashedLine(
            axes.c2p(1, 1, 1),
            axes.c2p(0, 0, 1),
            color=TEAL,
            stroke_width=1.8,
            dash_length=0.09,
        )
        self.play(FadeIn(eval_eq, shift=RIGHT * 0.15, run_time=1.4), Create(z_guide, run_time=1.2))
        wait_remaining(self, d4, 2.6)

        self.play(
            FadeOut(VGroup(eq_func, note_map, p_eq, eval_eq), run_time=0.7),
            FadeOut(dot_xy, dot_z, drop_line, z_guide, run_time=0.7),
            FadeOut(surface, axes, x_lbl, y_lbl, z_lbl, run_time=0.7),
        )
