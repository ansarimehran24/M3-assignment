"""
Scene 3 — The landscape has different slopes (1:15 - 2:00)
Traveler at (1,1), cross-section along x (y=1 fixed), cross-section along y (x=1 fixed),
partial derivatives df/dx = x and df/dy = y, assembling into gradient vector [1, 1]^T.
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
    Line3D,
    MathTex,
    ParametricFunction,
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
    LAVENDER,
    MUTED_GRAY,
    SLATE_GRID,
    TEAL,
    TEAL_SUBDUED,
    TEXT_COLOR,
)
from timing_helper import get_segment_duration, wait_remaining


class Scene03Partials(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=62 * DEGREES, theta=-42 * DEGREES, zoom=0.92)

        d1 = get_segment_duration("s03_01", 11.7)
        d2 = get_segment_duration("s03_02", 14.4)
        d3 = get_segment_duration("s03_03", 12.8)
        d4 = get_segment_duration("s03_04", 12.9)
        d5 = get_segment_duration("s03_05", 5.9)

        axes = ThreeDAxes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-2.2, 2.2, 1],
            z_range=[0, 3.5, 1],
            x_length=5.6,
            y_length=5.6,
            z_length=3.2,
            axis_config={"color": SLATE_GRID, "stroke_width": 1.6, "include_tip": True},
        ).shift(RIGHT * 1.45 + DOWN * 0.2)

        surface = Surface(
            lambda u, v: axes.c2p(u, v, (u**2 + v**2) / 2.0),
            u_range=[-1.85, 1.85],
            v_range=[-1.85, 1.85],
            resolution=(26, 26),
            checkerboard_colors=False,
            fill_color=TEAL,
            fill_opacity=0.22,
            stroke_color=TEAL_SUBDUED,
            stroke_width=0.6,
        )

        p_dot = Dot3D(point=axes.c2p(1, 1, 1), radius=0.09, color=TEXT_COLOR)
        hud_title = MathTex(r"P = (1, 1), \quad f(1,1) = 1", color=TEXT_COLOR).scale(0.85)
        hud_title.to_corner(UP + LEFT, buff=0.55).shift(DOWN * 0.25)
        self.add_fixed_in_frame_mobjects(hud_title)

        # Segment 1: Traveler at (1,1)
        self.play(FadeIn(axes, surface, p_dot, hud_title, run_time=1.4))
        wait_remaining(self, d1, 1.4)

        # Segment 2: Hold y = 1 fixed, move along x
        x_slice = ParametricFunction(
            lambda t: axes.c2p(t, 1.0, (t**2 + 1.0) / 2.0),
            t_range=[-1.7, 1.7],
            color=AMBER,
            stroke_width=3.5,
        )
        tx = ValueTracker(0.2)
        traveler_x = always_redraw(
            lambda: Dot3D(
                point=axes.c2p(tx.get_value(), 1.0, (tx.get_value() ** 2 + 1.0) / 2.0),
                radius=0.08,
                color=AMBER,
            )
        )
        # Tangent line at (1, 1, 1) in x direction: (1 + s, 1, 1 + 1*s)
        tan_x = Line3D(
            start=axes.c2p(0.3, 1.0, 0.3),
            end=axes.c2p(1.7, 1.0, 1.7),
            color=AMBER,
            thickness=0.025,
        )
        eq_px = MathTex(
            r"\frac{\partial f}{\partial x} = x \;\implies\; \frac{\partial f}{\partial x}(1,1) = 1",
            color=AMBER,
        ).scale(0.72)
        eq_px.next_to(hud_title, DOWN, aligned_edge=LEFT, buff=0.45)
        self.add_fixed_in_frame_mobjects(eq_px)

        self.play(Create(x_slice, run_time=1.4), FadeIn(traveler_x, run_time=0.5))
        self.play(tx.animate.set_value(1.5), run_time=2.4, rate_func=smooth)
        self.play(tx.animate.set_value(1.0), run_time=1.2, rate_func=smooth)
        self.play(Create(tan_x, run_time=1.0), FadeIn(eq_px, shift=RIGHT * 0.15, run_time=1.0))
        wait_remaining(self, d2, 7.5)

        # Segment 3: Hold x = 1 fixed, move along y
        y_slice = ParametricFunction(
            lambda t: axes.c2p(1.0, t, (1.0 + t**2) / 2.0),
            t_range=[-1.7, 1.7],
            color=LAVENDER,
            stroke_width=3.5,
        )
        ty = ValueTracker(0.2)
        traveler_y = always_redraw(
            lambda: Dot3D(
                point=axes.c2p(1.0, ty.get_value(), (1.0 + ty.get_value() ** 2) / 2.0),
                radius=0.08,
                color=LAVENDER,
            )
        )
        tan_y = Line3D(
            start=axes.c2p(1.0, 0.3, 0.3),
            end=axes.c2p(1.0, 1.7, 1.7),
            color=LAVENDER,
            thickness=0.025,
        )
        eq_py = MathTex(
            r"\frac{\partial f}{\partial y} = y \;\implies\; \frac{\partial f}{\partial y}(1,1) = 1",
            color=LAVENDER,
        ).scale(0.72)
        eq_py.next_to(eq_px, DOWN, aligned_edge=LEFT, buff=0.4)
        self.add_fixed_in_frame_mobjects(eq_py)

        self.play(
            FadeOut(traveler_x, run_time=0.4),
            Create(y_slice, run_time=1.4),
            FadeIn(traveler_y, run_time=0.5),
        )
        self.play(ty.animate.set_value(1.5), run_time=2.2, rate_func=smooth)
        self.play(ty.animate.set_value(1.0), run_time=1.0, rate_func=smooth)
        self.play(Create(tan_y, run_time=1.0), FadeIn(eq_py, shift=RIGHT * 0.15, run_time=1.0))
        wait_remaining(self, d3, 7.5)

        # Segment 4: Assemble partial derivatives into the gradient vector
        eq_grad = MathTex(
            r"\nabla f(x, y) = \begin{bmatrix} \partial f / \partial x \\ \partial f / \partial y \end{bmatrix} = \begin{bmatrix} x \\ y \end{bmatrix}",
            color=TEXT_COLOR,
        ).scale(0.82)
        eq_grad.next_to(eq_py, DOWN, aligned_edge=LEFT, buff=0.5)
        self.add_fixed_in_frame_mobjects(eq_grad)
        self.play(FadeOut(traveler_y, run_time=0.4), FadeIn(eq_grad, shift=UP * 0.15, run_time=1.4))
        wait_remaining(self, d4, 1.8)

        # Segment 5: Evaluate at (1, 1) and show gradient vector on xy-plane
        eq_grad_p = MathTex(
            r"\nabla f(1, 1) = \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            color=AMBER,
        ).scale(0.9)
        eq_grad_p.next_to(eq_grad, DOWN, aligned_edge=LEFT, buff=0.45)
        self.add_fixed_in_frame_mobjects(eq_grad_p)

        grad_vec_3d = Arrow3D(
            start=axes.c2p(1, 1, 0),
            end=axes.c2p(2, 2, 0),
            color=AMBER,
            thickness=0.03,
            height=0.18,
            base_radius=0.06,
        )
        self.play(FadeIn(eq_grad_p, run_time=1.0), FadeIn(grad_vec_3d, run_time=1.2))
        wait_remaining(self, d5, 2.2)

        self.play(
            FadeOut(VGroup(hud_title, eq_px, eq_py, eq_grad, eq_grad_p), run_time=0.7),
            FadeOut(x_slice, y_slice, tan_x, tan_y, grad_vec_3d, p_dot, surface, axes, run_time=0.7),
        )
