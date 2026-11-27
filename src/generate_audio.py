"""
Generate AI voice-over narration segments using Edge TTS (`en-US-AriaNeural`),
measure exact durations via ffprobe, and save timing metadata to `audio/timings.json`.
"""

import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

from narration_script import SEGMENTS

VOICE = "en-US-AriaNeural"
RATE = "-4%"  # Slightly measured documentary pace

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio"
SEG_DIR = AUDIO_DIR / "segments"


def get_duration(path: Path) -> float:
    cmd = [
        "/opt/homebrew/bin/ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


async def synthesize_segment(seg: dict) -> dict:
    raw_mp3 = SEG_DIR / f"{seg['id']}.mp3"
    padded_wav = SEG_DIR / f"{seg['id']}_padded.wav"

    communicate = edge_tts.Communicate(seg["spoken"], VOICE, rate=RATE)
    await communicate.save(str(raw_mp3))

    speech_dur = get_duration(raw_mp3)
    pause = float(seg.get("pause_after", 0.5))

    # Convert to 48kHz stereo WAV and pad with trailing silence
    cmd = [
        "/opt/homebrew/bin/ffmpeg",
        "-y",
        "-i", str(raw_mp3),
        "-af", f"apad=pad_dur={pause}",
        "-ar", "48000",
        "-ac", "2",
        str(padded_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    total_dur = get_duration(padded_wav)

    return {
        "id": seg["id"],
        "scene": seg["scene"],
        "spoken": seg["spoken"],
        "caption": seg["caption"],
        "speech_duration": round(speech_dur, 3),
        "pause_after": round(pause, 3),
        "total_duration": round(total_dur, 3),
        "audio_file": str(padded_wav.relative_to(ROOT)),
    }


async def main() -> None:
    SEG_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    for seg in SEGMENTS:
        print(f"Generating {seg['id']}...")
        info = await synthesize_segment(seg)
        results.append(info)
        print(f"  speech={info['speech_duration']}s, total={info['total_duration']}s")

    # Summarize per-scene durations
    scenes = {}
    for r in results:
        sc = str(r["scene"])
        scenes.setdefault(sc, 0.0)
        scenes[sc] = round(scenes[sc] + r["total_duration"], 3)

    payload = {
        "voice": VOICE,
        "rate": RATE,
        "scene_audio_durations": scenes,
        "total_audio_duration": round(sum(scenes.values()), 3),
        "segments": results,
    }
    out_path = AUDIO_DIR / "timings.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nSaved {out_path} (total audio: {payload['total_audio_duration']}s)")
    for sc, dur in sorted(scenes.items()):
        print(f"  Scene {sc}: {dur}s")


if __name__ == "__main__":
    asyncio.run(main())
