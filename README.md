# The Gradient: How Mathematics Finds the Steepest Way Up

**Linear Algebra and Calculus (M3) — Internal Assessment (Project Option 1: Animation Video)**

An original 1080p mathematical animation film exploring the gradient vector, partial derivatives, contour orthogonality, and directional derivatives through the worked example $f(x, y) = \frac{x^2 + y^2}{2}$ at $P = (1, 1)$.

---

## Repository Structure

```text
M3-Video/
├── output/
│   └── The_Gradient_M3_Video.mp4   # Final 1080p 30fps H.264/AAC video with burned-in subtitles
├── subtitles/
│   ├── captions.srt                # Synchronized SRT subtitle file
│   └── captions.vtt                # Synchronized WebVTT subtitle file
├── src/
│   ├── config.py                   # Palette, typography, render config
│   ├── narration_script.py         # Scene-aligned narration & caption script
│   ├── generate_audio.py           # Edge TTS narration synthesis & duration measurement
│   ├── generate_subtitles.py       # SRT/VTT generator synced to rendered scene durations
│   ├── timing_helper.py            # Scene timing synchronization helpers
│   ├── tex_helper.py               # LaTeX math helper
│   ├── scene_01.py                 # Scene 1: The Hook
│   ├── scene_02.py                 # Scene 2: What are we looking at?
│   ├── scene_03.py                 # Scene 3: Partial derivatives & gradient assembly
│   ├── scene_04.py                 # Scene 4: Top-down contours & orthogonality
│   ├── scene_05.py                 # Scene 5: Directional derivatives & dot product
│   ├── scene_06.py                 # Scene 6: Takeaways & credits
│   └── build_video.py              # Full Manim + FFmpeg build pipeline
├── audio/
│   ├── timings.json                # Measured segment & scene durations
│   └── segments/                   # Individual TTS audio segments
└── docs/
    ├── storyboard.md               # 6-scene storyboard (Markdown)
    ├── storyboard.pdf              # 6-scene storyboard (PDF for submission)
    ├── math_verification.py        # Independent numerical verification of all equations
    └── viva_notes.md               # Q&A / Viva preparation notes
```

---

## Reproducing the Build

### Prerequisites
- Python 3.12+
- Manim Community Edition (`v0.22.1`)
- FFmpeg (`9.1+`)
- LaTeX (`latex` + `dvisvgm`)
- `edge-tts` (`pip install edge-tts`)

### Commands
1. **Verify all mathematical calculations:**
   ```bash
   python3 docs/math_verification.py
   ```
2. **Generate narration audio & timings:**
   ```bash
   python3 src/generate_audio.py
   ```
3. **Render all 6 scenes at 1080p30, sync subtitles, and assemble final MP4:**
   ```bash
   python3 src/build_video.py --quality h
   ```

---

## Credits & AI Disclosure
- **Course:** Linear Algebra and Calculus (M3) Internal Assessment
- **Animation Engine:** Python & Manim Community Edition
- **Voice-Over Narration:** AI-Generated Neural Voice (`en-US-AriaNeural` via Edge TTS)
- **AI Assistance Disclosure:** AI tools were used to assist with script drafting, Manim/FFmpeg coding, voice-over synthesis, and visual production. All mathematical derivations and code were independently verified.
- **Audio:** Narration only (no background music).
