# Animating stills: techniques, free tools, own-tool plan (2026-12-13)

Owner rule: the figure itself must move (head, eyes, hair, hands). No zoom. Light fx on top. 24 fps.
Fact-check status: [T] = tested here today, [W] = web source only, not tested.

## Tested today
| Method | Result |
|---|---|
| ffmpeg masked fx (make_cover.py v3: breathing stretch, local glow, twinkle/motes) [T] | Works, runs locally for free, fast. Motion on the figure is too small: breathing only. |
| Horde img2img variants at denoise 0.4, composited in a mask (horde_keys_from_still.py) [T] | FAIL: the face drifts into another person (tattoos gone, looks younger). Blending would morph the face. Kept as a misfire in anim/severin_keys_v1. |
| LivePortrait, official HF Space (klingteam-liveportrait.hf.space), not signed in [T] | Upload OK; Animate returned "Error". Probably the free shared-GPU (ZeroGPU) quota for users not signed in. Not retried (free-service rule). |

## Techniques that move the figure
1. **Face reenactment: LivePortrait** (MIT license, free) [W]. A still plus a driving video gives a real head turn, blinks, expressions and lip motion, and keeps the identity. Free HF Space (shared-GPU quota, sign-in may be needed); duplicate demos exist (rphrp1985, innoai). Best fit for our portrait covers.
2. **Image-to-video models** [W]: Wan2.2 I2V / Animate (Apache 2.0, free, commercial OK; HF Space / Colab), LTX-2 (open), Kling (free daily credits, watermark), PixVerse, Hailuo, Dreamina/Seedance. Owner HOWTO: still as first and last frame for a loop, 6–15 s, then ffmpeg finishing (A3–A7).
3. **Masked inpainting keyframes** (Horde) [T, partly]: only works at low denoise (≤0.25) plus a tight mask (eyes only = blink, hair only = sway). Use it for small parts, never for the whole head.
4. **Code-only warps (own tool, $0, no AI)** [plan]:
   - Mesh / puppet warp: thin-plate or triangle-mesh warp of the hair and head region (sway, small head tilt), driven by a sine.
   - Blink by swapping the eye region to a closed-eye inpaint patch for 3 frames.
   - Hair and cloth: displacement map plus noise flow (`ffmpeg displace` / geq).
   - Depth parallax: off (no camera moves for now).
5. **Already in our kit:** tools/cover_fx/make_cover.py (fx, breathing, glow); tools/horde_anim (Loop Maker APNG, masks, crossfade); tools/horde_anim/horde_keys_from_still.py (new); imageio-ffmpeg; Godot 4 (has Skeleton2D / Polygon2D mesh deform, so a puppet rig of the still is possible headless).

## Plan for our own free tool kit
- Step 1 (now, $0): add `--blink` and `--sway` to make_cover.py. The blink is a Horde eyes-only inpaint at low denoise; sway is a displace warp on a hair mask. The face stays pixel-identical.
- Step 2: Godot puppet rig. Cut the still into layers (head, hair, body) and animate Polygon2D bones (head tilt ±2°, hair follow-through). Render frames headless and join them with ffmpeg.
- Step 3 (best quality): LivePortrait with a driving clip from a free online source; the owner can also record a 4 s webcam clip. This needs a Hugging Face sign-in (the owner's account, or a new free one with the owner's OK).
- Path C sites (Kling, PixVerse) need an account: the owner's OK is needed to create one.

## Sources
- LivePortrait: https://github.com/KwaiVGI/LivePortrait , https://huggingface.co/spaces/KwaiVGI/LivePortrait
- Wan2.2: https://github.com/Wan-Video/Wan2.2
- Overview 2026: https://www.dreamdrive.ai/learn/cross-platform/image-to-video-which-platform-for-what/
- Owner HOWTO: OneDrive Bureaublad HOWTO_Free_Animated_Video_v1.zip

## Owner rule: chain short clips
If a tool only makes short clips: take the last frame of clip N (`ffmpeg -sseof -0.05 -i clipN.mp4 -frames:v 1 lastN.png`), use it as the start image for clip N+1, then join with `ffmpeg -f concat` (same size/fps). For a loop, the final clip must end on the first still. Check each join for jumps.
