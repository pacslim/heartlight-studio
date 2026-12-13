# Heartlight Loop Maker (v4, 2026-12-12)

Turn one still picture and a few slightly different versions of it into a looping animated PNG (APNG cinemagraph): only the parts you choose move (a candle flame, rain, hair), and everything else stays exactly the same.

APNG plays in every modern browser and is accepted by platforms that reject video. Platforms reject animated uploads over 10 MB, so the tool shrinks the loop until it fits (default limit 9.5 MB).

## What you need
- Python 3.8 or newer (standard library only: no Pillow, numpy or ffmpeg).
- Godot 4 on PATH (`godot` or `godot4`), used headless to read PNG, JPG and WebP files.

## Quick start
```
python tools/horde_anim/make_apng.py <folder> --mask "rects:0.80,0.30,0.20,0.20" --out loop.png
python tools/horde_anim/apng_preview.py <folder>/loop.png --crop 360,190,120,190 --every 4
```
The folder holds `base.*` (the still) and `key_01.*`, `key_02.*` ... (the variants). Without those names, every picture in the folder is used in name order, first = the still. Or give `--inputs a.png,b.png,c.png`.

## Options (make_apng.py)
| Option | Meaning | Default |
|---|---|---|
| `--mask` | What moves: `full` (whole picture), `rects:x,y,w,h;...` (0-1 fractions), `auto:N` (where variants differ from the still by more than N), or a mask picture (white = moves) | full |
| `--feather` | Soft mask edge in pixels | 12 |
| `--width` | Output width (height keeps the shape) | 480 |
| `--steps` | Frames between two keyframes | 8 |
| `--fps` | Playback speed | 16 |
| `--max-mb` | Size limit; steps, then width, go down until the file fits | 9.5 |
| `--out` | Output file name | loop.png |

Output: the APNG, plus `frames_<name>/` with `sheet.png` (all keyframes side by side), `mask.png` (what moves) and the decoded keyframes. An older output with the same name is kept as `<name>_prev.png`; nothing is deleted.

## Check before you post
`apng_preview.py` replays the loop and saves a strip of snapshots (`<name>_preview.png`). Look at it: the moving part should change, the face and body should stay identical, and there should be no hard edges around the mask.

## How it works (and why it is fast)
1. Godot decodes and resizes the pictures and draws the mask. It writes raw pixel files.
2. Python writes the APNG. Frame 0 is the full still. Each later frame is only the box around the mask: the next keyframe's colour inside the mask (zero outside, which compresses to almost nothing), with an alpha that grows step by step. Frames are drawn over the picture and kept, so the eased crossfade builds up without per-pixel maths in Python. The alpha step is a_k = (t_k - t_(k-1)) / (1 - t_(k-1)).

Measured on the Nyx candle loop (7 keyframes, 480x702, 57 frames): 3.9 s and 4.49 MB. The first version (full frames) made 11.07 MB; the v3 GDScript version ran over 10 minutes.

## Making the keyframes
`horde_anim.py` makes a still plus img2img variants on AI Horde (same seed, low denoise) with `cinemagraph_style.json`. Any other tool works too: what matters is that the camera and the subject do not move between the pictures. If the variants drift (a face changes), use a tight mask: only the masked area is taken from the variants.

## Roadmap
- Inpainting keyframes on AI Horde (mask sent with the request), so variants only ever change the masked area.
- Effects from one still, no new AI keyframes (owner OK'd eye-tricking effects): light flicker/glow pulse (brightness and colour change inside the mask), breathing (small vertical stretch of the chest band), slow push-in and parallax for a fake 3D camera. Camera moves change every pixel, so keep them small to stay under 10 MB.
- Ping-pong mode for sway and flicker; hold frames on the still.
- Godot GUI: drop pictures in, paint the mask with a brush, preview the loop, export.
- Optional palette (8-bit) output for even smaller files.

## Versions
`make_apng_v1_fullcrossfade.py`, `_v2_box.py`, `_v3_overlay.py` and `frames_godot_v1/v2/v3` are kept for rollback.
