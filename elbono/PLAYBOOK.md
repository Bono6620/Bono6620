# ElBono TikTok Playbook

Account: TikTok `elbono.egyptian` (Zernio account id `6b104fdf24403bc843c8ece9`).
Goal set by owner: 100k followers within one month from 2026-12-02, constant engagement.
Baseline 2026-12-02: 3,887 followers, ~400 views/video, completion 2–10%.

## Character
ElBono: 3D animated feature-film cartoon style, curly brown afro, round gold glasses,
full dark beard, warm brown eyes, smartwatch. **Change outfit per video** to fit the topic.
Reference images: `elbono/character/` and in Magnific (Personal project):
- `BhR0Rp0oQR` main (plaid shirt), `aFWXcEYfSh` sheet (yellow shirt),
  `cpJRJWW0eP` sheet (beige shirt), `ksoE8ri16B` sheet (purple chair), `UPE1Eguwny` visemes.
Pass 2 of them as `image` references to `images_generate` (aspectRatio 9:16).
Never use Disney/Pixar names, characters or logos — style only.

## What works (from analysis)
- Emotional Islamic / afterlife / loved-ones-who-passed content performs best.
- Hook in the first 2 seconds (question or "استنى").
- Comment-bait ending ("اكتب في الكومنت ...").
- Keep videos 15–30s (old 60–90s videos had 2–10% completion).
- Avoid fake hashtags (#PaidPartnership, #LIVEIncentiveProgram, #fyyyy).

## Daily routine
1. Check yesterday's analytics (`analytics_get_analytics`), note winners/losers in `elbono/LOG.md`.
2. Research global + Egyptian TikTok trends (WebSearch). Adapt one format/idea to ElBono — inspired, never copied.
3. **Owner wants real animated cartoon with voice — never post still-image slideshows.**
   - Script: Egyptian Arabic, ~20s, ≤250 chars.
   - Voice: ElevenLabs `creative_generate_speech`, voice Sattar `Y65Dz2XsznJl6gZHkXPi`, eleven_v4,
     generations_count=1 (free plan: 10k chars/month). Status result gives word timings for captions.
   - 5 images with Magnific (20 free/day), then animate each with Hugging Face
     `zerogpu-aoti/wan2-2-fp8da-aoti-faster` (input_image = Magnific image URL, 4s, steps 6,
     prompt describing motion + "mouth moving as he speaks" for talking shots).
     Free ZeroGPU quota ≈ 5 clips per rolling 24h → one video per day.
4. Build: `python3 elbono/tools/make_animated.py spec.json out.mp4` (spec: voice, words, clips with
   start/end on the voice timeline). Needs `pip install pillow numpy`; Pillow with raqm renders Arabic.
5. Upload: `media_get_media_presigned_url` → PUT → `posts_create` (tiktok, account id above).
6. Post at 22:30 Cairo (20:30 UTC); Fridays also ~12:30 Cairo.
7. Reply to new comments warmly in Egyptian Arabic.

## Plan limits (2026-12-02)
- Magnific Free: images only (video/voice/music paid-only). Animation via HF Wan 2.2, voice via ElevenLabs.
- HF free ZeroGPU ≈ 5 clips/day; ElevenLabs free 10k chars/month (resets ~2026-12-15).
- TikTok API can't like comments or other videos; only text replies.

## Lip-sync (owner wants it exact, always)
- **Works free (2026-12-03): HF space `Wan-AI/Wan2.2-S2V`** (image + voice → full animated talking character,
  mouth/head/eyebrows/hand move with speech; 512x896 16fps). Run `python3 elbono/tools/run_s2v.py img.png voice.wav out.mp4`
  (needs `pip install gradio_client`; run in background with timeout 7200000; auto-retries dropped connections).
  Downside: public queue ~1–2h per clip at night → submit all shots in parallel early in the day.
  Multi-character stories: one S2V clip per line, each character's own image + ElevenLabs voice, then cut together.
- Tested 2026-12-02: local Wav2Lip on CPU works but smears the cartoon mouth (96px face) — not usable.
- **REJECTED by owner 2026-12-02 — don't post this style:** viseme compositor (still bust, only mouth moves).
  Owner wants full animated character (like the Friday/29-days Wan videos) that speaks like a real person,
  and multi-character stories where other characters talk with ElBono. Kept only as a last-resort tool: `elbono/tools/lipsync_render.py spec.json out.mp4`.
  1. Voice from ElevenLabs → `ffmpeg -i voice.mp3 -ar 16000 -ac 1 voice.wav`.
  2. `rhubarb -r phonetic -f json -o mouth.json voice.wav` (Rhubarb Lip Sync 1.13 Linux release from GitHub).
  3. Spec: sheet `elbono/character/elbono_visemes_cut.png` (background removed; for a new outfit make a new
     viseme sheet in Magnific with `UPE1Eguwny` as reference + `images_remove_background`), background (9:16
     Magnific scene), voice, mouth, words (ElevenLabs timings), optional punch_in ranges.
  4. Can be mixed with Wan 2.2 clips for non-talking B-roll.
- Magnific `video_speak` (OmniHuman 1.5 image+voice → talking cartoon; Lip Sync 2.0/LatentSync for video)
  is the right tool but fails on the Free plan. Once the owner upgrades Magnific: voice from ElevenLabs →
  upload to Magnific → `video_speak` mode `omnihuman` with each scene image (≤15s audio per shot).
