"""Heartlight Loop Maker: turn a still + a few variant images into a looping APNG cinemagraph.

Usage:
  python tools/horde_anim/make_apng.py <folder> [options]

Inputs: by default base.* + key_*.* (a horde_anim.py run); otherwise every image in the folder,
sorted by name, first = the still. Or pass --inputs a.png,b.png,...
Options:
  --mask full | auto:N | rects:x,y,w,h;x,y,w,h | mask.png   what moves (default full)
  --feather PX   soft mask edge (default 12)      --width PX  output width (default 480)
  --steps N      in-between frames per keyframe   --fps N     playback speed (default 16)
  --out NAME     output file (default loop.png)
Needs: Python 3.8+ and Godot 4 on PATH (headless). No Pillow or ffmpeg.
Frame 0 is the full still; later frames are transparent overlays of the moving box (small files).
Older outputs are kept with a _prev suffix (never deleted).
"""
import argparse
import json
import os
import shutil
import struct
import subprocess
import sys
import time
import zlib

SIG = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))
IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")
SKIP = ("_prev", "loop", "sheet", "mask", "frame_")


def chunk(typ, data):
    return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)


def read_chunks(blob):
    if blob[:8] != SIG:
        raise ValueError("not a PNG")
    pos, out = 8, []
    while pos < len(blob):
        ln = struct.unpack(">I", blob[pos:pos + 4])[0]
        typ, data = blob[pos + 4:pos + 8], blob[pos + 8:pos + 8 + ln]
        if zlib.crc32(typ + data) & 0xFFFFFFFF != struct.unpack(">I", blob[pos + 8 + ln:pos + 12 + ln])[0]:
            raise ValueError(f"bad CRC in {typ!r}")
        out.append((typ, data))
        pos += 12 + ln
    return out


def png_parts(path):
    chunks = read_chunks(open(path, "rb").read())
    return next(d for t, d in chunks if t == b"IHDR"), b"".join(d for t, d in chunks if t == b"IDAT")


def keep_old(path):
    """Move an existing file/folder aside instead of deleting it."""
    if not os.path.exists(path):
        return
    base, ext = os.path.splitext(path) if os.path.isfile(path) else (path, "")
    dest = f"{base}_prev{ext}"
    if os.path.exists(dest):
        dest = f"{base}_prev_{time.strftime('%Y%m%d_%H%M%S')}{ext}"
    os.replace(path, dest)


def build_apng(frames, out_path, fps, box, overlay=False):
    ihdr0, _ = png_parts(frames[0])
    w, h = struct.unpack(">II", ihdr0[:8])
    parts = [SIG, chunk(b"IHDR", ihdr0), chunk(b"acTL", struct.pack(">II", len(frames), 0))]
    seq = 0
    for i, f in enumerate(frames):
        ihdr, idat = png_parts(f)
        if ihdr[8:] != ihdr0[8:]:
            raise ValueError(f"{f}: colour format differs from frame 0")
        fw, fh = struct.unpack(">II", ihdr[:8])
        x, y = (0, 0) if i == 0 else (box[0], box[1])
        if x + fw > w or y + fh > h:
            raise ValueError(f"{f}: frame box outside the canvas")
        # full mode: dispose NONE, blend SOURCE (whole frames).
        # mask mode: frame 0 = still; later frames = overlays, blend OVER, dispose PREVIOUS (back to the still)
        dispose, blend = (0, 0) if (overlay is False or i == 0) else (2, 1)
        parts.append(chunk(b"fcTL", struct.pack(">IIIIIHHBB", seq, fw, fh, x, y, 1, fps, dispose, blend)))
        seq += 1
        if i == 0:
            parts.append(chunk(b"IDAT", idat))
        else:
            parts.append(chunk(b"fdAT", struct.pack(">I", seq) + idat))
            seq += 1
    parts.append(chunk(b"IEND", b""))
    tmp = out_path + ".tmp"
    with open(tmp, "wb") as fh_:
        fh_.write(b"".join(parts))
    os.replace(tmp, out_path)
    return w, h


def verify(path):
    chunks = read_chunks(open(path, "rb").read())
    n_frames, plays = struct.unpack(">II", next(d for t, d in chunks if t == b"acTL"))
    fctl = [d for t, d in chunks if t == b"fcTL"]
    seqs = [struct.unpack(">I", d[:4])[0] for t, d in chunks if t in (b"fcTL", b"fdAT")]
    assert chunks[0][0] == b"IHDR" and chunks[-1][0] == b"IEND", "bad chunk order"
    assert len(fctl) == n_frames, "fcTL count != acTL"
    assert seqs == list(range(len(seqs))), "sequence numbers not contiguous"
    return n_frames, plays


def pick_inputs(folder, inputs):
    if inputs:
        return [os.path.abspath(p) for p in inputs.split(",")]
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith(IMG_EXT))
    horde = [f for f in files if f.startswith("base.")] + [f for f in files if f.startswith("key_")]
    chosen = horde if len(horde) >= 2 else [f for f in files if not any(s in f.lower() for s in SKIP)]
    return [os.path.join(folder, f) for f in chosen]


def main():
    ap = argparse.ArgumentParser(description="Heartlight Loop Maker (APNG cinemagraphs)")
    ap.add_argument("folder")
    ap.add_argument("--inputs", default="")
    ap.add_argument("--mask", default="full")
    ap.add_argument("--feather", type=int, default=12)
    ap.add_argument("--width", type=int, default=480)
    ap.add_argument("--steps", type=int, default=8)
    ap.add_argument("--fps", type=int, default=16)
    ap.add_argument("--out", default="loop.png")
    a = ap.parse_args()
    folder = os.path.abspath(a.folder)
    inputs = pick_inputs(folder, a.inputs)
    if len(inputs) < 2:
        sys.exit("need at least 2 images (a still + 1 variant)")
    stem = os.path.splitext(a.out)[0]
    frames_dir = os.path.join(folder, f"frames_{stem}")
    keep_old(frames_dir)
    os.makedirs(frames_dir)
    list_file = os.path.join(frames_dir, "inputs.txt")
    with open(list_file, "w", encoding="utf-8") as fh:
        fh.write("\n".join(p.replace("\\", "/") for p in inputs))
    mask = a.mask
    if os.path.exists(mask):
        mask = os.path.abspath(mask).replace("\\", "/")
    godot = shutil.which("godot") or shutil.which("godot4")
    if not godot:
        sys.exit("Godot 4 not found on PATH")
    r = subprocess.run([godot, "--headless", "-s", os.path.join(HERE, "frames_godot.gd"), "--",
                        list_file.replace("\\", "/"), frames_dir.replace("\\", "/"), str(a.width),
                        str(a.steps), mask, str(a.feather)], capture_output=True, text=True, timeout=1800)
    if r.returncode != 0 or not os.path.exists(os.path.join(frames_dir, "frames.json")):
        sys.exit("Godot failed:\n" + (r.stdout or "")[-600:] + (r.stderr or "")[-800:])
    info = json.load(open(os.path.join(frames_dir, "frames.json"), encoding="utf-8"))
    frames = sorted(os.path.join(frames_dir, f) for f in os.listdir(frames_dir) if f.startswith("frame_"))
    out_path = os.path.join(folder, a.out)
    keep_old(out_path)
    w, h = build_apng(frames, out_path, a.fps, info["box"], overlay=info["mask"] != "full")
    n, plays = verify(out_path)
    print(f"APNG ok: {out_path}\n  {w}x{h}, {n} frames, {a.fps} fps, {n / a.fps:.2f} s loop, "
          f"plays {'forever' if plays == 0 else plays}, moving box {info['box']}, "
          f"{os.path.getsize(out_path) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
