"""
End-to-end build pipeline for the M3 Animation Video:
1. Render all 6 Manim scenes (1080p, 30fps)
2. Measure exact scene video durations & pad video ends if audio is longer
3. Generate synchronized SRT & VTT subtitles
4. Render crisp transparent PNG subtitle overlays via Pillow
5. Assemble per-scene audio tracks, normalize loudness (loudnorm),
   composite subtitles, and encode final 1080p H.264/AAC MP4
"""

import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
AUDIO_TIMINGS = SRC / "timings.json"
MEDIA_DIR = ROOT / "media"
OUTPUT_DIR = ROOT / "output"
SUB_DIR = ROOT / "subtitles"

MANIM_BIN = "/opt/homebrew/bin/manim"
MANIM_PYTHON = "/opt/homebrew/Cellar/manim/0.22.1/libexec/bin/python"
PYTHON314 = "/Library/Frameworks/Python.framework/Versions/3.14/bin/python3"
FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"

SCENES = [
    (1, "scene_01.py", "Scene01Hook"),
    (2, "scene_02.py", "Scene02Function"),
    (3, "scene_03.py", "Scene03Partials"),
    (4, "scene_04.py", "Scene04Contours"),
    (5, "scene_05.py", "Scene05Directional"),
    (6, "scene_06.py", "Scene06Conclusion"),
]


def get_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            FFPROBE_BIN,
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def render_scenes(quality: str = "h", only: set[int] | None = None) -> dict[int, Path]:
    q_flag = "-qh" if quality == "h" else "-ql"
    res_folder = "1080p30" if quality == "h" else "480p30"
    rendered: dict[int, Path] = {}
    for num, fname, cls in SCENES:
        if only is None or num in only:
            print(f"\n=== Rendering Scene {num}: {cls} ({q_flag}) ===")
            cmd = [
                MANIM_BIN,
                q_flag,
                "--fps", "30",
                "--disable_caching",
                str(SRC / fname),
                cls,
            ]
            subprocess.run(cmd, cwd=str(ROOT), check=True)
        mp4 = MEDIA_DIR / "videos" / fname.replace(".py", "") / res_folder / f"{cls}.mp4"
        if not mp4.exists():
            matches = list((MEDIA_DIR / "videos" / fname.replace(".py", "")).rglob(f"{cls}.mp4"))
            if not matches:
                raise FileNotFoundError(f"Rendered video not found for {cls}")
            mp4 = matches[0]
        rendered[num] = mp4
    return rendered


def pad_scene_video_if_needed(mp4: Path, target_dur: float, work_dir: Path, num: int) -> Path:
    vid_dur = get_duration(mp4)
    if target_dur - vid_dur <= 0.05:
        return mp4
    pad_sec = target_dur - vid_dur
    padded = work_dir / f"scene_{num}_vpad.mp4"
    subprocess.run(
        [
            FFMPEG_BIN, "-y",
            "-i", str(mp4),
            "-vf", f"tpad=stop_mode=clone:stop_duration={pad_sec:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16",
            "-pix_fmt", "yuv420p", "-r", "30",
            str(padded),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return padded


def build_scene_audio(scene_num: int, target_dur: float, segments: list[dict], work_dir: Path) -> Path:
    sc_segs = [s for s in segments if s["scene"] == scene_num]
    concat_txt = work_dir / f"scene_{scene_num}_audio_list.txt"
    lines = [f"file '{(ROOT / s['audio_file']).as_posix()}'" for s in sc_segs]
    concat_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")

    raw_wav = work_dir / f"scene_{scene_num}_raw.wav"
    padded_wav = work_dir / f"scene_{scene_num}_padded.wav"
    subprocess.run(
        [FFMPEG_BIN, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(raw_wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            FFMPEG_BIN, "-y",
            "-i", str(raw_wav),
            "-af", f"apad=whole_dur={target_dur:.3f}",
            "-t", f"{target_dur:.3f}",
            "-ar", "48000", "-ac", "2",
            str(padded_wav),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return padded_wav


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quality", choices=["h", "l"], default="h", help="h=1080p30, l=480p30")
    parser.add_argument("--skip-render", action="store_true", help="Reuse already rendered scene MP4s")
    parser.add_argument("--only", type=str, default="", help="Comma-separated scene numbers to re-render, e.g. 3,5")
    parser.add_argument("--with-voice", action="store_true", help="Include AI TTS voice-over audio (default: video + subtitles only)")
    args = parser.parse_args()

    only_set = {int(x) for x in args.only.split(",") if x.strip()} if args.only else None
    if args.skip_render:
        only_set = set()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    work_dir = MEDIA_DIR / "build_tmp"
    work_dir.mkdir(parents=True, exist_ok=True)

    rendered = render_scenes(quality=args.quality, only=only_set)

    timings = json.loads(AUDIO_TIMINGS.read_text(encoding="utf-8"))
    segments = timings["segments"]
    audio_scene_durs = timings["scene_audio_durations"]

    # Lock each scene duration to max(video_dur, audio_dur) so zero speech is ever trimmed
    final_scene_videos: dict[int, Path] = {}
    scene_durs = {}
    for num, mp4 in sorted(rendered.items()):
        v_dur = get_duration(mp4)
        a_dur = float(audio_scene_durs[str(num)])
        target = round(max(v_dur, a_dur), 3)
        final_mp4_sc = pad_scene_video_if_needed(mp4, target, work_dir, num)
        final_scene_videos[num] = final_mp4_sc
        actual_dur = round(get_duration(final_mp4_sc), 3)
        scene_durs[f"scene_{num}"] = actual_dur
        print(f"Scene {num}: video={v_dur:.3f}s, audio={a_dur:.3f}s -> locked={actual_dur:.3f}s")

    (MEDIA_DIR / "scene_durations.json").write_text(json.dumps(scene_durs, indent=2), encoding="utf-8")

    # Regenerate synchronized SRT/VTT subtitles and render PNG overlays
    subprocess.run([PYTHON314, str(SRC / "generate_subtitles.py")], check=True)
    subprocess.run([MANIM_PYTHON, str(SRC / "render_subtitle_overlays.py")], check=True)

    v_list = work_dir / "videos.txt"
    v_list.write_text(
        "\n".join(f"file '{final_scene_videos[n].as_posix()}'" for n in sorted(final_scene_videos.keys())) + "\n",
        encoding="utf-8",
    )
    concat_video = work_dir / "concat_video.mp4"

    subprocess.run(
        [FFMPEG_BIN, "-y", "-f", "concat", "-safe", "0", "-i", str(v_list), "-c", "copy", str(concat_video)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Build FFmpeg overlay filter_complex for all subtitle PNGs
    manifest = json.loads((MEDIA_DIR / "sub_overlays" / "manifest.json").read_text(encoding="utf-8"))
    srt_path = SUB_DIR / "captions.srt"
    final_mp4 = OUTPUT_DIR / "The_Gradient_M3_Video.mp4"

    if args.with_voice:
        scene_wavs = [
            build_scene_audio(num, scene_durs[f"scene_{num}"], segments, work_dir)
            for num in sorted(final_scene_videos.keys())
        ]
        a_list = work_dir / "audios.txt"
        a_list.write_text("\n".join(f"file '{w.as_posix()}'" for w in scene_wavs) + "\n", encoding="utf-8")
        concat_audio = work_dir / "concat_audio.wav"
        norm_audio = work_dir / "norm_audio.wav"
        subprocess.run(
            [FFMPEG_BIN, "-y", "-f", "concat", "-safe", "0", "-i", str(a_list), "-c", "copy", str(concat_audio)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-i", str(concat_audio),
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                "-ar", "48000", "-ac", "2",
                str(norm_audio),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        ffmpeg_inputs = ["-i", str(concat_video), "-i", str(norm_audio), "-i", str(srt_path)]
        png_start_idx = 3
        audio_map_args = ["-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
        srt_idx = 2
    else:
        ffmpeg_inputs = ["-i", str(concat_video), "-i", str(srt_path)]
        png_start_idx = 2
        audio_map_args = ["-an"]
        srt_idx = 1

    filter_parts = []
    prev_label = "[0:v]"
    for i, item in enumerate(manifest):
        in_idx = i + png_start_idx
        ffmpeg_inputs.extend(["-i", item["png"]])
        out_label = f"[v{i}]" if i < len(manifest) - 1 else "[vout]"
        filter_parts.append(
            f"{prev_label}[{in_idx}:v]overlay=0:0:enable='between(t,{item['start']:.3f},{item['end']:.3f})'{out_label}"
        )
        prev_label = out_label

    mode_label = "with Voice + Subtitles" if args.with_voice else "Video + Subtitles only (no voice)"
    print(f"\n=== Encoding Final 1080p MP4 ({mode_label}) ===")
    subprocess.run(
        [
            FFMPEG_BIN, "-y",
            *ffmpeg_inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", "[vout]",
            *audio_map_args,
            "-map", f"{srt_idx}:s",
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-r", "30",
            "-c:s", "mov_text",
            "-metadata:s:s:0", "language=eng",
            "-movflags", "+faststart",
            str(final_mp4),
        ],
        check=True,
    )
    final_dur = round(get_duration(final_mp4), 2)
    print(f"\nDONE! Final video: {final_mp4} ({final_dur}s)")


if __name__ == "__main__":
    main()
