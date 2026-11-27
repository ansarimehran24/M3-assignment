"""
Render transparent 1920x1080 PNG subtitle overlays from `subtitles/captions.srt`
using Pillow, so FFmpeg can composite crisp styled captions without requiring libass.
"""

import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRT_PATH = ROOT / "subtitles" / "captions.srt"
OVERLAY_DIR = ROOT / "media" / "sub_overlays"

FONT_CANDIDATES = [
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
]


def parse_srt_time(ts: str) -> float:
    h, m, rest = ts.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def load_font(size: int = 34) -> ImageFont.FreeTypeFont:
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            return ImageFont.truetype(p, size=size)
    return ImageFont.load_default()


def parse_srt(srt_text: str) -> list[dict]:
    blocks = re.split(r"\n\s*\n", srt_text.strip())
    cues = []
    for blk in blocks:
        lines = [ln.rstrip() for ln in blk.splitlines() if ln.strip()]
        if len(lines) < 3:
            continue
        t_match = re.match(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})", lines[1])
        if not t_match:
            continue
        cues.append({
            "index": int(lines[0]),
            "start": parse_srt_time(t_match.group(1)),
            "end": parse_srt_time(t_match.group(2)),
            "text": "\n".join(lines[2:]),
        })
    return cues


def render_cue_png(text: str, out_path: Path, font: ImageFont.FreeTypeFont) -> None:
    W, H = 1920, 1080
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    lines = text.split("\n")
    line_spacing = 10
    bboxes = [draw.textbbox((0, 0), ln, font=font) for ln in lines]
    widths = [b[2] - b[0] for b in bboxes]
    heights = [b[3] - b[1] for b in bboxes]

    box_w = max(widths) + 48
    box_h = sum(heights) + line_spacing * (len(lines) - 1) + 28
    bottom_margin = 44

    x0 = (W - box_w) // 2
    y0 = H - bottom_margin - box_h
    x1 = x0 + box_w
    y1 = y0 + box_h

    # Subtle dark translucent rounded pill (#101820 at ~78% opacity)
    draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=(16, 24, 32, 200))

    curr_y = y0 + 14
    for ln, w, h, bb in zip(lines, widths, heights, bboxes):
        tx = (W - w) // 2 - bb[0]
        ty = curr_y - bb[1]
        draw.text((tx, ty), ln, font=font, fill=(242, 240, 230, 255))
        curr_y += h + line_spacing

    img.save(out_path, "PNG")


def main() -> None:
    OVERLAY_DIR.mkdir(parents=True, exist_ok=True)
    cues = parse_srt(SRT_PATH.read_text(encoding="utf-8"))
    font = load_font(32)
    manifest = []
    for cue in cues:
        png_path = OVERLAY_DIR / f"cue_{cue['index']:03d}.png"
        render_cue_png(cue["text"], png_path, font)
        manifest.append({
            "index": cue["index"],
            "start": cue["start"],
            "end": cue["end"],
            "png": str(png_path),
        })
    (OVERLAY_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Rendered {len(manifest)} subtitle overlay PNGs to {OVERLAY_DIR}")


if __name__ == "__main__":
    main()
