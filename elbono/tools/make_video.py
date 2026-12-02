#!/usr/bin/env python3
"""Build a vertical ElBono TikTok video from still scenes.

Usage: make_video.py spec.json out.mp4

spec.json:
{
  "scenes": [{"image": "s1.jpg", "text": "...", "duration": 4}, ...],
  "music": "optional.mp3"   # if absent, a soft synthesized pad is generated
}
Each scene gets a slow zoom (Ken Burns), an Arabic caption, and crossfades.
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, XF = 1080, 1920, 30, 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "fonts", "Cairo.ttf")


def shape(t):
    # Pillow with raqm shapes Arabic and handles RTL itself.
    return t


def wrap(text, font, draw, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(shape(test), font=font, direction="rtl") <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def caption_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 66)
    try:
        font.set_variation_by_name("Bold")
    except Exception:
        pass
    lines = wrap(text, font, d, W - 160)
    lh = 100
    total = lh * len(lines)
    y0 = int(H * 0.70) - total // 2
    pad = 28
    boxw = max(d.textlength(shape(l), font=font, direction="rtl") for l in lines) + pad * 2
    d.rounded_rectangle([(W - boxw) / 2, y0 - pad, (W + boxw) / 2, y0 + total + pad],
                        radius=36, fill=(0, 0, 0, 150))
    for i, l in enumerate(lines):
        s = shape(l)
        tw = d.textlength(s, font=font, direction="rtl")
        x, y = (W - tw) / 2, y0 + i * lh
        d.text((x, y), s, font=font, fill="white", stroke_width=4, stroke_fill="black", direction="rtl")
    # watermark
    wm = ImageFont.truetype(FONT, 40)
    d.text((40, 60), "@elbono.egyptian", font=wm, fill=(255, 255, 255, 170))
    img.save(path)


def synth_pad(path, seconds, sr=44100):
    # Soft piano-like arpeggio over sustained chords (Am - F - C - G), royalty free.
    t = np.arange(int(sr * seconds)) / sr
    out = np.zeros_like(t)
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63],
              [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]
    bar = 3.0
    for b in range(int(seconds / bar) + 1):
        ch = chords[b % 4]
        start = b * bar
        for k, f in enumerate(ch):  # sustained pad
            m = (t >= start) & (t < start + bar + 1)
            tt = t[m] - start
            env = np.minimum(tt / 0.8, 1) * np.exp(-tt / 4)
            out[m] += 0.08 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        for n in range(6):  # arpeggio notes
            f = ch[n % 3] * (2 if n >= 3 else 1)
            ns = start + n * bar / 6
            m = (t >= ns) & (t < ns + 2)
            tt = t[m] - ns
            out[m] += 0.10 * np.exp(-tt * 2.5) * (np.sin(2 * np.pi * f * tt) + 0.2 * np.sin(6 * np.pi * f * tt))
    fade = np.minimum(1, np.minimum(t / 1.0, (seconds - t) / 1.5))
    out = out * fade
    out = out / (np.abs(out).max() + 1e-9) * 0.6
    data = (out * 32767).astype(np.int16)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(data.tobytes())


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def main(spec_path, out):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    tmp = tempfile.mkdtemp()
    clips = []
    for i, sc in enumerate(spec["scenes"]):
        img = os.path.join(base, sc["image"])
        cap = os.path.join(tmp, f"c{i}.png")
        caption_png(sc["text"], cap)
        dur = sc["duration"]
        frames = int(dur * FPS)
        zin = i % 2 == 0
        z = f"min(1+0.0009*on,1.12)" if zin else f"max(1.12-0.0009*on,1)"
        clip = os.path.join(tmp, f"v{i}.mp4")
        run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-i", cap, "-filter_complex",
             f"[0]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
             f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}[bg];"
             f"[bg][1]overlay=0:0,format=yuv420p[v]", "-map", "[v]", "-t", str(dur),
             "-c:v", "libx264", "-preset", "medium", "-crf", "20", clip])
        clips.append((clip, dur))
    # crossfade chain
    inputs, filt, last, offset = [], [], "0:v", 0
    for c, _ in clips:
        inputs += ["-i", c]
    for i in range(1, len(clips)):
        offset += clips[i - 1][1] - XF
        lab = f"x{i}"
        filt.append(f"[{last}][{i}:v]xfade=transition=fade:duration={XF}:offset={offset}[{lab}]")
        last = lab
    total = sum(d for _, d in clips) - XF * (len(clips) - 1)
    music = spec.get("music")
    if music:
        music = os.path.join(base, music)
    else:
        music = os.path.join(tmp, "pad.wav")
        synth_pad(music, total + 1)
    inputs += ["-i", music]
    ai = len(clips)
    filt.append(f"[{ai}:a]atrim=0:{total},afade=t=out:st={total-1.5}:d=1.5[a]")
    run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", f"[{last}]",
         "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", str(total), out])
    print(out, round(total, 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
