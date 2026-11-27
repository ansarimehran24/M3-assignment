"""
Timing helper so each Manim scene stays synchronized with `audio/timings.json`.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMINGS_PATH = ROOT / "src" / "timings.json"


def load_timings() -> dict:
    if not TIMINGS_PATH.exists():
        return {"segments": [], "scene_audio_durations": {}}
    return json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))


def get_segment_duration(seg_id: str, default: float = 5.0) -> float:
    data = load_timings()
    for seg in data.get("segments", []):
        if seg["id"] == seg_id:
            return float(seg["total_duration"])
    return default


def get_scene_duration(scene_num: int, default: float = 35.0) -> float:
    data = load_timings()
    return float(data.get("scene_audio_durations", {}).get(str(scene_num), default))


def wait_remaining(scene, target_dur: float, spent: float) -> None:
    rem = target_dur - spent
    if rem > 0.04:
        scene.wait(rem)
