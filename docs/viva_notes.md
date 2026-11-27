# Viva & Q&A Preparation Notes

## 1. Core Definitions & Formulas
- **Scalar field:** $f(x, y) = \frac{x^2 + y^2}{2}$ maps each $(x, y) \in \mathbb{R}^2$ to a scalar height $z \in \mathbb{R}$. Its graph is a circular paraboloid opening upward.
- **Partial derivatives:**
  $$\frac{\partial f}{\partial x} = x, \qquad \frac{\partial f}{\partial y} = y$$
  Holding $y$ fixed gives the slope in the $x$-direction; holding $x$ fixed gives the slope in the $y$-direction.
- **Gradient vector:**
  $$\nabla f(x, y) = \begin{bmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{bmatrix} = \begin{bmatrix} x \\ y \end{bmatrix}, \qquad \nabla f(1, 1) = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$
- **Magnitude:**
  $$\|\nabla f(1, 1)\| = \sqrt{1^2 + 1^2} = \sqrt{2} \approx 1.414$$
- **Directional derivative:** For any unit vector $\mathbf{w}$ ($\|\mathbf{w}\| = 1$), since $f$ is differentiable:
  $$D_{\mathbf{w}} f(1, 1) = \nabla f(1, 1) \cdot \mathbf{w} = \|\nabla f(1, 1)\| \, \|\mathbf{w}\| \cos\theta = \sqrt{2} \cos\theta$$
  - Along $\mathbf{u} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ ($\theta = 0$): $D_{\mathbf{u}} f(1,1) = 1\cdot\frac{1}{\sqrt{2}} + 1\cdot\frac{1}{\sqrt{2}} = \sqrt{2}$.
  - Along $\mathbf{v} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ ($\theta = 45^\circ$): $D_{\mathbf{v}} f(1,1) = 1\cdot 1 + 1\cdot 0 = 1$.

## 2. Why is $\nabla f$ Perpendicular to Level Curves?
Suppose $\mathbf{r}(t) = (x(t), y(t))$ is a smooth curve lying on the level set $f(x(t), y(t)) = c$. Differentiating both sides with respect to $t$ via the multivariable chain rule gives:
$$\nabla f(\mathbf{r}(t)) \cdot \mathbf{r}'(t) = 0$$
Thus, at $P=(1,1)$, the tangent vector to the circle $x^2+y^2 = 2$ is $\mathbf{r}'(t) \propto \begin{bmatrix} -1 \\ 1 \end{bmatrix}$, and $\begin{bmatrix} 1 \\ 1 \end{bmatrix} \cdot \begin{bmatrix} -1 \\ 1 \end{bmatrix} = -1 + 1 = 0$.

## 3. Code Architecture Walkthrough (For Viva)
- `src/config.py`: Centralizes the color palette (`#101820`, `#F2F0E6`, `#45B7A5`, `#F2A65A`, `#8D8AC7`), typography, and 1080p/30fps settings.
- `src/tex_helper.py`: Compiles LaTeX expressions cleanly to SVG via `tectonic` + `pdf2svg` (with caching) and loads them as `SVGMobject`s, or uses `MathTex` if `latex`/`dvisvgm` is present.
- `src/narration_script.py` & `src/generate_audio.py`: Synthesizes segment-by-segment voice-over using Edge TTS (`en-US-AriaNeural`), measures exact durations with `ffprobe`, and exports `audio/timings.json`.
- `src/scene_01.py` through `src/scene_06.py`: Modular Manim scenes that read `audio/timings.json` so every animation beat aligns with the voice-over.
- `src/generate_subtitles.py` & `src/build_video.py`: Generates synchronized `.srt`/`.vtt` captions from exact segment & scene durations, normalizes audio (`loudnorm`), concatenates scenes, and burns styled subtitles into the final 1080p MP4.
