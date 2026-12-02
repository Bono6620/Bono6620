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
3. Write 5 scenes (Egyptian Arabic captions, short), generate 5 images (Magnific free plan: 20 images/day).
4. Build video: `python3 elbono/tools/make_video.py spec.json out.mp4`
   (needs `pip install pillow numpy`; Pillow with raqm renders Arabic).
5. Upload: `media_get_media_presigned_url` → PUT → `posts_create` (tiktok, account id above).
6. Post at 22:00 Cairo (20:00 UTC); Fridays also ~12:30 Cairo.
7. Reply to new comments warmly in Egyptian Arabic.

## Plan limits (2026-12-02)
- Magnific Free: images only. Video generation, voiceover, music are paid-only/zero quota.
  → Videos are animated stills + Arabic captions + synthesized royalty-free pad.
- TikTok API can't like comments or other videos; only text replies.
