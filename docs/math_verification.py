"""
Mathematical Verification Script for M3 Animation Video:
"The Gradient: How Mathematics Finds the Steepest Way Up"

Independently verifies all derivatives, gradient vectors, magnitudes,
unit vectors, directional derivatives, and contour orthogonality used
in the animation.
"""

import math


def f(x: float, y: float) -> float:
    return (x**2 + y**2) / 2.0


def df_dx(x: float, y: float) -> float:
    return x


def df_dy(x: float, y: float) -> float:
    return y


def grad_f(x: float, y: float) -> tuple[float, float]:
    return (df_dx(x, y), df_dy(x, y))


def dot(a: tuple[float, float], b: tuple[float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1]


def norm(v: tuple[float, float]) -> float:
    return math.hypot(v[0], v[1])


def main() -> None:
    px, py = 1.0, 1.0
    val = f(px, py)
    assert math.isclose(val, 1.0), f"Expected f(1,1)=1, got {val}"

    g = grad_f(px, py)
    assert g == (1.0, 1.0), f"Expected grad f(1,1)=(1,1), got {g}"

    g_norm = norm(g)
    assert math.isclose(g_norm, math.sqrt(2.0)), f"Expected ||grad||=sqrt(2), got {g_norm}"

    u = (1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0))
    assert math.isclose(norm(u), 1.0), "u must be a unit vector"

    d_u = dot(g, u)
    assert math.isclose(d_u, math.sqrt(2.0)), f"Expected D_u f = sqrt(2), got {d_u}"

    v = (1.0, 0.0)
    assert math.isclose(norm(v), 1.0), "v must be a unit vector"

    d_v = dot(g, v)
    assert math.isclose(d_v, 1.0), f"Expected D_v f = 1, got {d_v}"

    # Verify numerical finite-difference directional derivatives match exact values
    eps = 1e-7
    d_u_num = (f(px + eps * u[0], py + eps * u[1]) - f(px - eps * u[0], py - eps * u[1])) / (2 * eps)
    d_v_num = (f(px + eps * v[0], py + eps * v[1]) - f(px - eps * v[0], py - eps * v[1])) / (2 * eps)
    assert math.isclose(d_u_num, d_u, rel_tol=1e-6)
    assert math.isclose(d_v_num, d_v, rel_tol=1e-6)

    # Verify tangent to contour x^2 + y^2 = 2 at (1,1) is orthogonal to grad f(1,1)
    # Parameterize contour: r(t) = (sqrt(2)*cos(t), sqrt(2)*sin(t)) at t = pi/4
    t = math.pi / 4.0
    tangent = (-math.sqrt(2.0) * math.sin(t), math.sqrt(2.0) * math.cos(t))
    assert math.isclose(dot(g, tangent), 0.0, abs_tol=1e-12), "Gradient must be orthogonal to contour tangent"

    print("All mathematical checks passed:")
    print(f"  f(1,1)        = {val}")
    print(f"  grad f(1,1)   = {g}")
    print(f"  ||grad f||    = {g_norm:.6f} (sqrt(2) = {math.sqrt(2):.6f})")
    print(f"  D_u f(1,1)    = {d_u:.6f} (numerical: {d_u_num:.6f})")
    print(f"  D_v f(1,1)    = {d_v:.6f} (numerical: {d_v_num:.6f})")
    print(f"  grad . tang   = {dot(g, tangent):.2e} (orthogonal)")


if __name__ == "__main__":
    main()
