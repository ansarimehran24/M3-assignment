"""
LaTeX Math rendering helper for Manim.
Uses native MathTex if `latex` + `dvisvgm` are on PATH; otherwise compiles
standalone LaTeX via `tectonic` + `pdf2svg` (cached in `.tex_cache/`) and
loads the resulting vector paths as a crisp Manim SVGMobject.
"""

import hashlib
import shutil
import subprocess
from pathlib import Path

from manim import MathTex, SVGMobject

from config import TEXT_COLOR

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / ".tex_cache"


def _has_native_latex() -> bool:
    return bool(shutil.which("latex") and shutil.which("dvisvgm"))


def _tectonic_bin() -> str:
    return shutil.which("tectonic") or "/opt/homebrew/bin/tectonic"


def _pdf2svg_bin() -> str:
    return shutil.which("pdf2svg") or "/opt/homebrew/bin/pdf2svg"


def math_tex(
    expr: str,
    color: str = TEXT_COLOR,
    scale: float = 1.0,
    height: float | None = None,
):
    """Render a LaTeX math expression as a Manim Mobject."""
    if _has_native_latex():
        mob = MathTex(expr, color=color)
        if height is not None:
            mob.set_height(height)
        elif scale != 1.0:
            mob.scale(scale)
        return mob

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(expr.encode("utf-8")).hexdigest()[:16]
    svg_path = CACHE_DIR / f"{digest}.svg"

    if not svg_path.exists():
        tex_path = CACHE_DIR / f"{digest}.tex"
        pdf_path = CACHE_DIR / f"{digest}.pdf"
        tex_src = (
            "\\documentclass[preview,border=2pt]{standalone}\n"
            "\\usepackage{amsmath,amssymb}\n"
            "\\begin{document}\n"
            f"$\\displaystyle {expr}$\n"
            "\\end{document}\n"
        )
        tex_path.write_text(tex_src, encoding="utf-8")
        subprocess.run(
            [_tectonic_bin(), "--outdir", str(CACHE_DIR), str(tex_path)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        subprocess.run(
            [_pdf2svg_bin(), str(pdf_path), str(svg_path)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )

    mob = SVGMobject(str(svg_path))
    mob.set_fill(color, opacity=1.0)
    mob.set_stroke(color, width=0)
    # Match Manim's default MathTex scale (~0.45 height per line of 12pt)
    mob.scale(0.055 * scale)
    if height is not None:
        mob.set_height(height)
    return mob
