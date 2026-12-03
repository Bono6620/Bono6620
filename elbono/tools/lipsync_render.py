#!/usr/bin/env python3
"""Render a lip-synced ElBono talking video from the viseme sheet + Rhubarb mouth cues.

Usage: lipsync_render.py spec.json out.mp4
spec.json:
{
  "sheet": "sheet_cut.png",          # viseme sheet with background removed (3 cols x 4 rows)
  "background": "room.png",          # 9:16 scene behind ElBono
  "voice": "voice.mp3",
  "mouth": "mouth.json",             # rhubarb -r phonetic -f json output for the voice
  "words": [{"text":..,"start":..,"end":..}, ...],
  "punch_in": [[4.7, 11.3]]          # optional time ranges for a closer camera
}
"""
import json, os, subprocess, sys, tempfile, math
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_video import FONT, synth_pad  # noqa: E402
from make_animated import chunks  # noqa: E402

W, H, FPS = 1080, 1920, 30
CELL_W, CELL_H, CELL_PITCH = 362, 320, 362
NAMES = ["REST", "A", "E", "I", "O", "UW", "MBP", "FV", "L", "SZ", "DTN", "CHSH"]
# Rhubarb shapes -> sheet cells
RHU = {"A": "MBP", "B": "DTN", "C": "E", "D": "A", "E": "O", "F": "UW", "G": "FV", "H": "L", "X": "REST"}


def load_cells(sheet_path):
    sheet = Image.open(sheet_path).convert("RGBA")
    cells = {}
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 3)
        cells[n] = sheet.crop((c * CELL_PITCH, r * CELL_PITCH, c * CELL_PITCH + CELL_W, r * CELL_PITCH + CELL_H))
    # align every cell to REST using the eyes/glasses band so swaps don't jitter
    ref = cv2.cvtColor(np.array(cells["REST"].convert("RGB")), cv2.COLOR_RGB2GRAY)
    tpl = ref[120:200, 90:270]
    out = {}
    for n, im in cells.items():
        g = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY)
        res = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED)
        _, _, _, (mx, my) = cv2.minMaxLoc(res)
        dx, dy = 90 - mx, 120 - my
        canvas = Image.new("RGBA", im.size, (0, 0, 0, 0))
        canvas.alpha_composite(im, (dx, dy)) if dx >= 0 and dy >= 0 else canvas.paste(im, (dx, dy), im)
        out[n] = canvas
    return out


def caption_layer(text):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    size = 80
    font = ImageFont.truetype(FONT, size)
    try:
        font.set_variation_by_name("Bold")
    except Exception:
        pass
    tw = d.textlength(text, font=font, direction="rtl")
    if tw > W - 120:
        font = ImageFont.truetype(FONT, int(size * (W - 120) / tw))
        try:
            font.set_variation_by_name("Bold")
        except Exception:
            pass
        tw = d.textlength(text, font=font, direction="rtl")
    d.text(((W - tw) / 2, int(H * 0.26)), text, font=font, fill="white", stroke_width=6,
           stroke_fill="black", direction="rtl")
    wm = ImageFont.truetype(FONT, 40)
    d.text((40, 60), "@elbono.egyptian", font=wm, fill=(255, 255, 255, 170))
    return img


def main(spec_path, out):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    P = lambda k: os.path.join(base, spec[k])
    cells = load_cells(P("sheet"))
    scale = 3.6
    big = {n: im.resize((int(CELL_W * scale), int(CELL_H * scale)), Image.LANCZOS)
              .filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2)) for n, im in cells.items()}
    bg = Image.open(P("background")).convert("RGB")
    bg = bg.resize((int(W * 1.12), int(H * 1.12)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
    cues = json.load(open(P("mouth")))["mouthCues"]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", P("voice")]).strip())
    total = dur + 0.4
    # loudness envelope for head bob
    pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-i", P("voice"), "-ac", "1", "-ar", "8000",
                                   "-f", "s16le", "-"])
    a = np.abs(np.frombuffer(pcm, np.int16).astype(np.float32)) / 32768
    hop = 8000 // FPS
    env = np.array([a[i * hop:(i + 1) * hop].mean() if i * hop < len(a) else 0 for i in range(int(total * FPS) + 2)])
    env = np.convolve(env, np.ones(5) / 5, "same")
    env = env / (env.max() + 1e-9)
    caps = [(caption_layer(t), s, e) for t, s, e in chunks(spec["words"])]
    punch = spec.get("punch_in", [])

    tmp = tempfile.mkdtemp()
    pad = os.path.join(tmp, "pad.wav")
    synth_pad(pad, total + 1)
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", P("voice"), "-i", pad, "-filter_complex",
                           "[1:a]volume=1.0[v];[2:a]volume=0.12[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                           "-t", f"{total:.2f}", out], stdin=subprocess.PIPE)
    ci = 0
    zoom_cur = 1.0
    for f in range(int(total * FPS)):
        t = f / FPS
        while ci + 1 < len(cues) and cues[ci]["end"] <= t:
            ci += 1
        shape = RHU.get(cues[ci]["value"], "REST") if cues and t < cues[-1]["end"] else "REST"
        # camera: slow push + optional punch-in, eased
        target = 1.18 if any(s <= t <= e for s, e in punch) else 1.0
        zoom_cur += (target - zoom_cur) * 0.15
        cam = (1.0 + 0.05 * t / total) * zoom_cur
        frame = Image.new("RGBA", (W, H))
        bx = int((bg.width - W) / 2 + 12 * math.sin(t * 0.4))
        frame.paste(bg.crop((bx, (bg.height - H) // 2, bx + W, (bg.height - H) // 2 + H)))
        ch = big[shape]
        bob = -10 * env[f] + 3 * math.sin(t * 2.1)
        rot = 1.2 * math.sin(t * 1.3) + 1.5 * (env[f] - 0.5) * math.sin(t * 5)
        chr_ = ch.rotate(rot, resample=Image.BICUBIC, center=(ch.width // 2, ch.height), expand=False)
        cw, chh = int(chr_.width * cam), int(chr_.height * cam)
        chr_ = chr_.resize((cw, chh), Image.BILINEAR)
        x = (W - cw) // 2
        y = H - chh + int(40 * cam) + int(bob)
        frame.alpha_composite(chr_, (x, y)) if x >= 0 else frame.paste(chr_, (x, y), chr_)
        for layer, s, e in caps:
            if s - 0.05 <= t <= e + 0.25:
                frame.alpha_composite(layer)
                break
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    print(out, round(total, 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
