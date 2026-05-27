# Math Videos (Manim → TikTok)

Vertical (9:16) math animations for TikTok and short-form video, built with [Manim Community](https://www.manim.community/).

## Requirements

- Python 3.11+
- LaTeX (for `MathTex`)
- FFmpeg
- Cairo / Pango (installed automatically with Manim on most systems)

```bash
# Ubuntu/Debian (system packages)
sudo apt install texlive-latex-base texlive-latex-extra texlive-fonts-extra \
  ffmpeg libcairo2-dev libpango1.0-dev
```

## Setup

```bash
cd /home/miguel/Project/manim-videos
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip setuptools wheel
pip install -e ".[dev]"
```

## Project layout

```
config/          # TikTok preset (1080×1920)
src/manim_videos/  # Shared layout, colors, base scene
scenes/          # One Manim scene per video
notes/           # Scripts, hooks, timing (markdown)
assets/          # Fonts, audio, images
renders/         # Exported videos (gitignored)
scripts/render.py  # Render helper CLI
```

## Render a scene

Preview (fast, low quality):

```bash
source .venv/bin/activate
python scripts/render.py scenes/one_offs/demo_vertical.py DemoVertical -q l
```

High quality:

```bash
python scripts/render.py scenes/one_offs/demo_vertical.py DemoVertical -q h
```

Or use Manim directly (with `PYTHONPATH` set):

```bash
export PYTHONPATH=".:src"
manim render -ql scenes/one_offs/demo_vertical.py DemoVertical
```

## Video format (reference sample)

Layout matches `media/video_samples/mainm_sample.mp4`:

- **Black background**, 9:16 vertical, ~24 s
- **Top:** title in salmon text + pink rounded box
- **Center:** white axes + red plot
- **Bottom:** LaTeX equation + cyan rounded box

See `notes/format_reference.md`. Example scene:

```bash
python scripts/render.py scenes/one_offs/heart_equation.py HeartEquation -q h
```

## Create a new video

1. Add a note in `notes/` (hook, beats, captions).
2. Add a scene in `scenes/` extending `VerticalMathScene`.
3. Use `title_block()`, `standard_axes()`, `equation_block()` from `manim_videos.style`.
4. Render with `scripts/render.py`.

## License

Private project — adjust as needed.
