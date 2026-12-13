"""Make a looping APNG from a horde_anim.py run folder (stdlib only + Godot).

Usage:
  python tools/horde_anim/make_apng.py <run_dir> [--width 360] [--steps 8] [--fps 16] [--out NAME.png]

1. Godot (headless) decodes base.webp + key_*.webp, resizes, writes eased
   crossfade frames as PNG into <run_dir>/frames_png/ (+ sheet.png).
2. This script joins the PNG frames into one APNG (acTL/fcTL/fdAT), loops forever.
3. It re-reads the APNG and checks chunk CRCs, frame count and sequence numbers.
No Pillow or ffmpeg needed. Existing output is kept as <name>_prev.png.
"""
import argparse
import os
import shutil
import struct
import subprocess
import sys
import zlib

SIG = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))


def chunk(typ, data):
    return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)


def read_chunks(blob):
    if blob[:8] != SIG:
        raise ValueError("not a PNG")
    pos, out = 8, []
    while pos < len(blob):
        ln = struct.unpack(">I", blob[pos:pos + 4])[0]
        typ = blob[pos + 4:pos + 8]
        data = blob[pos + 8:pos + 8 + ln]
        crc = struct.unpack(">I", blob[pos + 8 + ln:pos + 12 + ln])[0]
        if zlib.crc32(typ + data) & 0xFFFFFFFF != crc:
            raise ValueError(f"bad CRC in {typ!r}")
        out.append((typ, data))
        pos += 12 + ln
    return out


def png_parts(path):
    chunks = read_chunks(open(path, "rb").read())
    ihdr = next(d for t, d in chunks if t == b"IHDR")
    idat = b"".join(d for t, d in chunks if t == b"IDAT")
    return ihdr, idat


def build_apng(frames, out_path, fps):
    ihdr0, _ = png_parts(frames[0])
    w, h = struct.unpack(">II", ihdr0[:8])
    parts = [SIG, chunk(b"IHDR", ihdr0), chunk(b"acTL", struct.pack(">II", len(frames), 0))]
    seq = 0
    for i, f in enumerate(frames):
        ihdr, idat = png_parts(f)
        if ihdr != ihdr0:
            raise ValueError(f"{f}: header differs from frame 0")
        parts.append(chunk(b"fcTL", struct.pack(">IIIIIHHBB", seq, w, h, 0, 0, 1, fps, 0, 0)))
        seq += 1
        if i == 0:
            parts.append(chunk(b"IDAT", idat))
        else:
            parts.append(chunk(b"fdAT", struct.pack(">I", seq) + idat))
            seq += 1
    parts.append(chunk(b"IEND", b""))
    tmp = out_path + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(b"".join(parts))
    os.replace(tmp, out_path)
    return w, h


def verify(path):
    chunks = read_chunks(open(path, "rb").read())
    actl = next(d for t, d in chunks if t == b"acTL")
    n_frames, plays = struct.unpack(">II", actl)
    fctl = [d for t, d in chunks if t == b"fcTL"]
    seqs = [struct.unpack(">I", d[:4])[0] for t, d in chunks if t in (b"fcTL", b"fdAT")]
    assert len(fctl) == n_frames, "fcTL count != acTL"
    assert seqs == list(range(len(seqs))), "sequence numbers not contiguous"
    assert chunks[0][0] == b"IHDR" and chunks[-1][0] == b"IEND"
    delay = struct.unpack(">HH", fctl[0][20:24])
    return n_frames, plays, delay


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--width", type=int, default=360)
    ap.add_argument("--steps", type=int, default=8)
    ap.add_argument("--fps", type=int, default=16)
    ap.add_argument("--out", default="loop.apng.png")
    a = ap.parse_args()
    run_dir = os.path.abspath(a.run_dir)
    frames_dir = os.path.join(run_dir, "frames_png")
    if os.path.isdir(frames_dir):
        prev = frames_dir + "_prev"
        if os.path.isdir(prev):
            shutil.rmtree(prev)  # only our own generated frames from the run before last
        os.replace(frames_dir, prev)
    godot = shutil.which("godot") or shutil.which("godot4")
    if not godot:
        sys.exit("Godot not found on PATH")
    script = os.path.join(HERE, "frames_godot.gd")
    r = subprocess.run([godot, "--headless", "-s", script, "--", run_dir.replace("\\", "/"),
                        frames_dir.replace("\\", "/"), str(a.width), str(a.steps)],
                       capture_output=True, text=True, timeout=900)
    print((r.stdout or "").strip()[-400:])
    if r.returncode != 0:
        sys.exit("Godot failed: " + (r.stderr or "")[-800:])
    frames = sorted(os.path.join(frames_dir, f) for f in os.listdir(frames_dir) if f.startswith("frame_"))
    if not frames:
        sys.exit("no frames written")
    out_path = os.path.join(run_dir, a.out)
    if os.path.exists(out_path):
        base, ext = os.path.splitext(out_path)
        os.replace(out_path, base + "_prev" + ext)
    w, h = build_apng(frames, out_path, a.fps)
    n, plays, delay = verify(out_path)
    secs = n / a.fps
    print(f"APNG ok: {out_path}  {w}x{h}  {n} frames  {a.fps} fps  {secs:.2f} s loop  "
          f"plays={plays or 'forever'}  delay={delay[0]}/{delay[1]}  {os.path.getsize(out_path)/1e6:.2f} MB")


if __name__ == "__main__":
    main()
