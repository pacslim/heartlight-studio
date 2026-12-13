"""Animated 9:16 cover loop from one still: camera drift (zoom in/out + pan),
light pulse, and a real moving layer (rain | twinkle | motes). Seamless 6 s loop.
Usage: python make_cover.py in.webp out.mp4 --fx rain|twinkle|motes [--light 0.04]
Keeps an older out file as <name>_prev.mp4."""
import argparse, os, shutil, subprocess, imageio_ffmpeg
p = argparse.ArgumentParser(); p.add_argument("inp"); p.add_argument("out")
p.add_argument("--fx", default="rain"); p.add_argument("--light", type=float, default=0.04)
a = p.parse_args()
FF = imageio_ffmpeg.get_ffmpeg_exe(); W, H, N, FPS = 720, 1280, 180, 30
if os.path.exists(a.out): shutil.copy(a.out, a.out.replace(".mp4", "_prev.mp4"))
cam = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
       f"zoompan=z='1.07+0.05*sin(2*PI*on/{N})':x='iw/2-iw/zoom/2+30*sin(2*PI*on/{N})':"
       f"y='ih/2-ih/zoom/2-20*cos(2*PI*on/{N})':d=1:s={W}x{H}:fps={FPS},"
       f"eq=brightness='{a.light}*sin(2*PI*t/3)':eval=frame")
if a.fx == "rain":   # stretched noise = streaks, scrolled down = falling rain
    layer = (f"color=black:s={W}x{H//16}:r={FPS},format=gray,geq=lum='if(lt(random(1),0.012),200,0)',trim=end_frame=1,loop=-1:1:0,"
             f"scale={W}:{H}:flags=bilinear,"
             f"scroll=v=-{1/ N * 6}:h=0.003,boxblur=1:1,format=gray")
    mode = "screen"
elif a.fx == "twinkle":  # sparse points that fade in/out = city lights
    layer = (f"color=black:s={W//4}x{H//4}:r={FPS},format=gray,geq=lum='if(lt(random(1),0.002),255,0)',tmix=frames=10,eq=contrast=3,scale={W}:{H}:flags=bicubic,"
             f"boxblur=2:1,format=gray")
    mode = "screen"
else:  # motes: soft glowing dust drifting up
    layer = (f"color=black:s={W//8}x{H//8}:r={FPS},format=gray,geq=lum='if(lt(random(1),0.006),255,0)',trim=end_frame=1,loop=-1:1:0,scale={W}:{H}:flags=bicubic,boxblur=3:1,eq=brightness=0.1:contrast=2,"
             f"scroll=v={1/N * 2}:h=0.0015,eq=gamma=1.5,format=gray")
    mode = "screen"
fc = (f"[0:v]{cam},format=gbrp[b];{layer},format=gbrp,lutrgb=r=val*0.9:g=val*0.95:b=val[l];"
      f"[b][l]blend=all_mode={mode}:all_opacity=0.55,format=yuv420p,trim=end_frame={N}")
subprocess.run([FF, "-v", "error", "-y", "-loop", "1", "-i", a.inp, "-filter_complex", fc,
                "-frames:v", str(N), "-c:v", "libx264", "-crf", "20", "-preset", "slow",
                "-movflags", "+faststart", "-an", a.out], check=True)
print(a.out, os.path.getsize(a.out) // 1024, "KB")
