#!/usr/bin/env python3
"""Build an ElBono TikTok video from animated clips + voiceover + synced Arabic captions.

Usage: make_animated.py spec.json out.mp4

spec.json:
{
  "voice": "voice.mp3",
  "words": [{"text": "...", "start": 0.0, "end": 0.4}, ...],   # word timings (ElevenLabs)
  "clips": [{"file": "c1.mp4", "start": 0.0, "end": 4.1}, ...], # where each clip sits on the timeline
  "music_volume": 0.12                                           # soft synthesized pad under the voice
}
Clips shorter than their slot are slowed down smoothly (motion interpolation); longer ones are trimmed.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_video import FONT, synth_pad  # noqa: E402

W, H, FPS = 1080, 1920, 30


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]).strip())


def caption_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 78)
    try:
        font.set_variation_by_name("Bold")
    except Exception:
        pass
    tw = d.textlength(text, font=font, direction="rtl")
    if tw > W - 120:
        font = ImageFont.truetype(FONT, int(78 * (W - 120) / tw))
        try:
            font.set_variation_by_name("Bold")
        except Exception:
            pass
        tw = d.textlength(text, font=font, direction="rtl")
    y = int(H * 0.72)
    d.text(((W - tw) / 2, y), text, font=font, fill="white", stroke_width=6, stroke_fill="black",
           direction="rtl")
    wm = ImageFont.truetype(FONT, 40)
    d.text((40, 60), "@elbono.egyptian", font=wm, fill=(255, 255, 255, 170))
    img.save(path)


def chunks(words, n=4):
    out, cur = [], []
    for w in words:
        end_sentence = w["text"].rstrip().endswith((".", "؟", "?", "!", "،", ":"))
        if end_sentence and not cur and out and len(out[-1]) < n + 1:
            out[-1].append(w)  # don't start a new caption with a sentence's last word
            continue
        cur.append(w)
        if len(cur) >= n or (end_sentence and len(cur) >= 2):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return [(" ".join(x["text"] for x in c).strip(" .،"), c[0]["start"], c[-1]["end"]) for c in out]


def main(spec_path, out):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    tmp = tempfile.mkdtemp()
    voice = os.path.join(base, spec["voice"])
    total = dur(voice) + 0.4
    clips = spec["clips"]
    clips[-1]["end"] = max(clips[-1]["end"], total)
    parts = []
    for i, c in enumerate(clips):
        src = os.path.join(base, c["file"])
        slot = c["end"] - c["start"]
        factor = max(1.0, slot / dur(src))
        p = os.path.join(tmp, f"p{i}.mp4")
        vf = (f"setpts={factor:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,"
              if factor > 1.05 else f"fps={FPS},")
        vf += (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
               f"unsharp=5:5:0.6,format=yuv420p")
        run(["ffmpeg", "-y", "-i", src, "-vf", vf, "-t", f"{slot:.3f}", "-an",
             "-c:v", "libx264", "-preset", "medium", "-crf", "19", p])
        parts.append(p)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmp, "joined.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])

    caps = chunks(spec["words"])
    inputs, filt, last = ["-i", joined], [], "0:v"
    for i, (text, s, e) in enumerate(caps):
        png = os.path.join(tmp, f"cap{i}.png")
        caption_png(text, png)
        inputs += ["-i", png]
        nxt = caps[i + 1][1] if i + 1 < len(caps) else total
        lab = f"o{i}"
        filt.append(f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{s:.2f},{max(e, nxt - 0.02):.2f})'[{lab}]")
        last = lab
    pad = os.path.join(tmp, "pad.wav")
    synth_pad(pad, total + 1)
    vi, mi = len(caps) + 1, len(caps) + 2
    inputs += ["-i", voice, "-i", pad]
    mv = spec.get("music_volume", 0.12)
    filt.append(f"[{vi}:a]volume=1.0[va];[{mi}:a]volume={mv}[ma];"
                f"[va][ma]amix=inputs=2:duration=longest:normalize=0,atrim=0:{total:.2f}[a]")
    run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", f"[{last}]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{total:.2f}", out])
    print(out, round(total, 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
