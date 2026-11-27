"""
Generate synchronized SRT and VTT subtitles from `audio/timings.json`
and actual rendered scene video durations (from `media/scene_durations.json`
if present, otherwise falling back to audio durations).
Ensures <= 2 lines per subtitle cue and clean line wrapping.
"""

import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO_TIMINGS = ROOT / "src" / "timings.json"
SCENE_DURATIONS = ROOT / "media" / "scene_durations.json"
SUB_DIR = ROOT / "subtitles"


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    hrs = ms // 3_600_000
    ms %= 3_600_000
    mins = ms // 60_000
    ms %= 60_000
    secs = ms // 1000
    ms %= 1000
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def format_vtt_time(seconds: float) -> str:
    return format_srt_time(seconds).replace(",", ".")


def wrap_caption(text: str, width: int = 48) -> str:
    lines = textwrap.wrap(text, width=width)
    if len(lines) <= 2:
        return "\n".join(lines)
    # Re-wrap slightly wider so it fits in 2 lines cleanly
    mid = len(text) // 2
    split_idx = text.rfind(" ", 0, mid + 8)
    if split_idx == -1:
        split_idx = text.find(" ", mid)
    if split_idx != -1:
        return text[:split_idx].strip() + "\n" + text[split_idx:].strip()
    return "\n".join(lines[:2])


def main() -> None:
    SUB_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(AUDIO_TIMINGS.read_text(encoding="utf-8"))
    segments = data["segments"]

    scene_video_durs = {}
    if SCENE_DURATIONS.exists():
        scene_video_durs = json.loads(SCENE_DURATIONS.read_text(encoding="utf-8"))

    # Group segments by scene
    by_scene: dict[int, list[dict]] = {}
    for seg in segments:
        by_scene.setdefault(seg["scene"], []).append(seg)

    cues = []
    scene_offset = 0.0
    for sc in sorted(by_scene.keys()):
        sc_segs = by_scene[sc]
        # Lead-in offset for Scene 1 opening title card if configured in scene_offsets
        lead_in = float(scene_video_durs.get(f"scene_{sc}_lead_in", 0.0))
        t = scene_offset + lead_in
        for seg in sc_segs:
            start = t
            end = t + seg["speech_duration"]
            cues.append({
                "start": start,
                "end": end,
                "text": wrap_caption(seg["caption"]),
            })
            t += seg["total_duration"]

        actual_sc_dur = float(scene_video_durs.get(f"scene_{sc}", t - scene_offset))
        scene_offset += actual_sc_dur

    srt_lines = []
    vtt_lines = ["WEBVTT", ""]
    for idx, cue in enumerate(cues, start=1):
        srt_lines.append(str(idx))
        srt_lines.append(f"{format_srt_time(cue['start'])} --> {format_srt_time(cue['end'])}")
        srt_lines.append(cue["text"])
        srt_lines.append("")

        vtt_lines.append(f"{format_vtt_time(cue['start'])} --> {format_vtt_time(cue['end'])}")
        vtt_lines.append(cue["text"])
        vtt_lines.append("")

    srt_path = SUB_DIR / "captions.srt"
    vtt_path = SUB_DIR / "captions.vtt"
    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
    vtt_path.write_text("\n".join(vtt_lines), encoding="utf-8")
    print(f"Wrote {len(cues)} cues to {srt_path} and {vtt_path}")


if __name__ == "__main__":
    main()
