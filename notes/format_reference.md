# Video format reference (`mainm_sample.mp4`)

Based on `media/video_samples/mainm_sample.mp4` (@top_maths_5m style).

## Technical specs

| Property | Sample | Our export default |
|----------|--------|-------------------|
| Aspect ratio | 9:16 | 9:16 |
| Resolution | 576×1024 | 1080×1920 |
| FPS | 30 | 30 |
| Duration | ~24 s | ~20–30 s per scene |
| Background | `#000000` | `#000000` |
| Codec | H.264 + AAC | Manim → MP4 |

Use `apply_tiktok_preset(preview=True)` for fast 576×1024 previews.

## Visual layout (top → bottom)

1. **Title box** — serif text, salmon color (`#E8A87C`), **pink** rounded border
2. **Center panel** — white axes (no grid), red plot, `x` / `y` labels
3. **Equation box** — white LaTeX, **cyan** rounded border

TikTok username/logo is added by the platform — do not bake into renders.

## Code mapping

| Element | Module / function |
|---------|-------------------|
| Colors & sizes | `src/manim_videos/constants.py` |
| Title / equation boxes | `title_block()`, `equation_block()` |
| Axes + plot | `standard_axes()`, `plot_on_axes()` |
| Base scene | `VerticalMathScene` |
| Example | `scenes/one_offs/heart_equation.py` |

## Render

```bash
source .venv/bin/activate
python scripts/render.py scenes/one_offs/heart_equation.py HeartEquation -q l
python scripts/render.py scenes/one_offs/heart_equation.py HeartEquation -q h
```

## Checklist for new videos

- [ ] Pure black background
- [ ] Title in pink rounded box at top
- [ ] Main animation in center (axes or geometry)
- [ ] Formula in cyan rounded box at bottom
- [ ] ~24 s total, hook in first 3 s
- [ ] Text readable on phone (large LaTeX)
