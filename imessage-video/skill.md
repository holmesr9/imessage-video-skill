---
name: imessage-video
description: >
  Create an animated iMessage / Reddit-story text-conversation video with AI voice-over.
  Generates a realistic iPhone chat UI (Reddit-story style: header title, sender names,
  avatars) with typing indicators, two distinct TTS voices (Kokoro), a subscribe CTA,
  and perfectly synced audio + text. Uses a measure-then-build-then-verify pipeline so
  bubbles never drift off-screen. Output is an MP4 rendered through HyperFrames.
  Optionally posts to all social platforms via Blotato.
metadata:
  tags: "video, animation, imessage, reddit-story, text-conversation, voice-over, tts, kokoro, hyperframes, blotato"
---

# iMessage / Reddit-Story Conversation Video

Create a realistic phone text-conversation animation with AI voice-over and render to MP4.
Two speakers, alternating bubbles, typing indicators, sender names + avatars, a subscribe
CTA card, and frame-accurate audio/text sync.

## When to use

User wants an animated text/chat conversation video — iMessage-style or Reddit-story-style,
often from Reddit content (r/FederalEmployee posts, AITA, etc.) turned into a script.

Triggers: "iMessage video", "Reddit story video", "text conversation animation",
"turn this Reddit post into a video", "chat animation with voices", "fake text video".

## The hard-won lesson (READ FIRST)

**NEVER estimate bubble heights in code.** Earlier versions guessed heights and the scroll
drifted — messages got cut off or the whole chat scrolled off-screen (blank frames) while the
voice kept talking. The fix that works:

1. **MEASURE** real rendered layout with Playwright (same Chromium HyperFrames renders with).
2. **BUILD** with absolute positions from those real measurements.
3. **VERIFY** by seeking the timeline in Playwright and screenshotting key timestamps BEFORE
   (and after) the full render. Look at the frames. Confirm every flagged timestamp shows the
   active message fully visible.

This measure → build → verify loop is the whole point of the skill. Do not skip it.

## Prerequisites

- **HyperFrames CLI**: `npx hyperframes` (install: `npx skills add heygen-com/hyperframes`)
- **Python 3.10+**, with `pip install kokoro-onnx soundfile`
- **Node + Playwright**: `node -e "require.resolve('playwright')"` should succeed. (Already
  present on this machine; else `npm i -g playwright && npx playwright install chromium`.)
- **ffmpeg** on PATH (for extracting verification frames from the MP4).
- **Kokoro model files**, cached once at `~/.voicebox/models/kokoro-onnx/`:
  - `kokoro-v1_0.onnx` ← https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  - `voices-v1_0.bin` ← https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

## Defaults

- **Speaker names**: Lisa (sent/blue) & Jen (received/gray)
- **Voices**: af_jessica (Lisa) + af_heart (Jen) — both female, similar energy
- **Header title**: "Reddit Stories"
- **Avatar**: "J" (Jen's initial) on received bubbles
- **Theme**: Light (Reddit-story style)

Confirm with the user if they want different names, voices, or title.

## Voices (Kokoro)

Female: af_jessica, af_heart (energetic, good pair), af_nicole, af_bella, af_sarah, af_nova
Male: am_adam, am_michael, am_eric, am_liam; British: bm_george, bm_daniel

## Kokoro API — IMPORTANT

**`kokoro.create()` is SYNCHRONOUS, not async.** Do NOT use `await` with it:
```python
# CORRECT:
samples, sr = kokoro.create(text, voice=voice_id, speed=1.0, lang="en-us")

# WRONG — will throw "object tuple can't be used in 'await' expression":
samples, sr = await kokoro.create(...)
```
Use a plain `def main()` function, not `async def`. No `asyncio.run()` needed.

## Workflow

### Step 0 — Initialize
```bash
PROJECT_DIR="videos/<project-name>"
npx hyperframes init "$PROJECT_DIR" --non-interactive --skip-skills --example=blank
mkdir -p "$PROJECT_DIR/audio" "$PROJECT_DIR/verify"
```

### Step 1 — Write the script
Turn the source content (Reddit post, brief, etc.) into an alternating two-person conversation,
~16-22 messages. First speaker = sent (blue, right). Other = received (gray/avatar, left).
End with 1-2 subscribe-oriented messages. Keep each message to ~1-2 sentences.

### Step 2 — Generate voice-over → `audio/*.wav` + `audio/timing.json`
For each message call `kokoro.create(text, voice=voice_id, speed=1.0, lang="en-us")`, write a
WAV, and record its real duration. Compute timing with TYPING_DUR=1.0s, GAP=0.5s, start
offset 0.2s:
```
t = 0.2
for each message:
    typing_start = t;  t += 1.0
    msg_start    = t;  t += audio_dur + 0.5
total = t + 2.0   # tail for the CTA
```
Save `timing.json` = `{ total, messages:[{id, voice, side, text, audio_dur, typing_start, msg_start}] }`.

### Step 3 — MEASURE real layout (Playwright)
- `measure_gen.py` writes `measure.html`: every message rendered VISIBLE in normal flow, with
  the EXACT same CSS/structure as the final composition (avatar + sender-name + bubble, same
  widths, padding, gap, font). CSS must match or measurements are wrong.
- `measure.cjs` (CommonJS — the project's package.json is `type:module`, so use `.cjs`):
  loads measure.html in chromium, `await document.fonts.ready`, reads each `.message-row`
  `offsetTop` + `offsetHeight`, writes `layout.json` = `[{id, top, height, bottom}]`.
```bash
python measure_gen.py && node measure.cjs
```

### Step 4 — BUILD `index.html` from real measurements
Generate with `build.py`. Key rules:
- **Absolute positioning**: chat-area `top:220 height:1540 overflow:hidden`. `#chat-scroll`
  position:absolute, height = content height. Each message-row + typing indicator is
  `position:absolute; left:36; right:36; top:<measured top>px`.
- **Bottom-anchored scroll (no drift)**: translate `#chat-scroll.y` so the active message's
  measured `bottom` lands at `CHAT_AREA_H - BOTTOM_MARGIN` (1540 - 40 = 1500) on screen:
  `targetY(i) = 1500 - layout[i].bottom`. Container starts at `targetY(0)` so msg 1 sits at the
  bottom (conversation "starts from the bottom and runs up" — the look the user wanted).
- **Sync**: each message's HTML `data-start`, its `<audio data-start>`, and its GSAP appear time
  are ALL the same `msg_start` value. Each message + audio on its own `data-track-index`
  (messages 1..N, audio 21..; no overlap on a track).
- **Seek-safe only**: reveal with `gsap.fromTo(el,{autoAlpha:0,y:24},{autoAlpha:1,y:0,...})`.
  Move scroll with `tl.to("#chat-scroll",{y:targetY,...})`. NEVER use `tl.call()` for layout —
  callbacks don't fire during HyperFrames seek-capture (this was the original blank-frame bug).
- **Typing dots**: `tl.set` visibility on + bounce `tl.to(y:-8,yoyo,repeat)` + `tl.set` off.

### Step 5 — Reddit-story style (light mode)
- Background white `#fff`. Header: two-line nav bar (height 160px) — top line is the brand
  name **"Reddit Stories"** (font 36px bold), bottom line is the **story subtitle** (font 24px,
  color `#8E8E93`, centered, padding 0 120px to avoid the back/menu buttons). Back chevron `‹`
  left + menu `⋯` right, light bottom border. Chat area starts at `top:260px`, height 1500px.
  `.nav-subtitle` must be provided per-video — never use a generic placeholder.
- Received bubble `#E9E9EB` black text + a 56px avatar circle (gradient, initial) on the left;
  sender name above in small gray `#8E8E93`.
- Sent bubble `#007AFF` white text, sender name above-right, no avatar.
- Bubbles: padding 24px 32px, font 34px, radius 32px, one corner squared toward the sender.
- (Dark-mode variant: bg #000, received #3A3A3C, single contact name in header, no avatars.)

### Step 6 — Subscribe CTA (must NOT overlap bubbles)
Render the CTA as an **opaque centered card over a dimming scrim**, appearing at
`cta_start = total - 2.5`:
- `#cta-scrim`: full-stage `rgba(0,0,0,0.55)`, fade in.
- `#cta-card`: centered white rounded card, bold "Please subscribe by clicking below!" + a
  bouncing blue down-arrow, `fromTo(scale:0.9→1, back.out)`.
The opaque card + scrim guarantees no collision with the last message (an earlier version
overlaid the CTA text on the final bubble — that's the bug this fixes).

### Step 7 — Lint
```bash
(cd "$PROJECT_DIR" && npx hyperframes lint .)
```
Mark intentional layering on the scroll container: `data-layout-allow-overflow/overlap/occlusion="true"`.
No Google Fonts `<link>`; use "Inter" (HyperFrames auto-resolves). 0 errors required.

### Step 8 — VERIFY before the full render (fast)
`preview_check.cjs`: load `index.html` in Playwright (1080x1920), `await document.fonts.ready`,
then for each key time `window.__timelines.main.seek(t, false)` and screenshot to `verify/`.
Read the screenshots. Confirm: bottom-anchored start, the active message fully visible at every
checked time (especially any timestamp the user previously flagged), and the CTA card with no
overlap. Fix and repeat before rendering.

### Step 9 — Render + final frame check
```bash
(cd "$PROJECT_DIR" && npx hyperframes render . -q draft -o ./renders/video.mp4)
ffmpeg -y -ss <t> -i renders/video.mp4 -frames:v 1 verify/final_<t>s.png -loglevel error
```
Extract 1-2 frames from the real MP4 and Read them to confirm the render matches the preview.

### Step 10 — Post to social media (Blotato)

After rendering, ask the user if they want to post. If yes:

1. **Upload** the video via `blotato_create_presigned_upload_url` → curl PUT → get `publicUrl`
2. **Post** to each platform using `blotato_create_post` with the `publicUrl` in `mediaUrls`
3. **Poll** any in-progress posts with `blotato_get_post_status` (wait 15-20s between polls)

**Blotato account IDs:**

| Platform   | Account ID | Extra fields                           |
|------------|------------|----------------------------------------|
| TikTok     | `8027`     | privacyLevel, disabled*, isBrandedContent, isYourBrand, isAiGenerated=true |
| Instagram  | `6358`     | mediaType="reel", shareToFeed=true     |
| YouTube    | `41543`    | title (required), privacyStatus="public", shouldNotifySubscribers=true, containsSyntheticMedia=true, isMadeForKids=false. Channel: Fed Life Unfiltered (@fedlifeunfiltered). Playlists: PLJntGCWrn_xQ (OWCP), PLC4pZnXR7Z4A (Retirement), PLGOwx7ahLkqo (Telework/RTO), PLXlVIahWTJ70 (Whistleblower), PLPEEXx1zicYQ (All Stories) |
| Facebook   | `4660`     | pageId="711200048738086" (REQUIRED), mediaType="reel" |
| LinkedIn   | `16783`    | pageId="108458804"                     |

**Platform gotchas:**
- **Instagram: max 5 hashtags per post.** More than 5 will reject the post.
- **Facebook: pageId is REQUIRED** — omitting it fails silently.
- **TikTok: set isAiGenerated=true** for AI-generated content.
- **YouTube: title is required** — keep under 100 chars, descriptive.
- Post to all 5 platforms in parallel (they're independent).
- YouTube and LinkedIn typically publish instantly; TikTok, Instagram, Facebook may take 15-30s.

**Upload workflow:**
```python
# 1. Get presigned URL
result = blotato_create_presigned_upload_url(filename="video.mp4")
# 2. Upload via curl
curl -X PUT "<presignedUrl>" -H "Content-Type: video/mp4" --data-binary "@renders/video.mp4"
# 3. Use publicUrl in all posts' mediaUrls
```

**Post caption template:**
Write a 1-2 sentence hook summarizing the content, add relevant hashtags (max 5 for Instagram,
more OK for other platforms). Include emoji sparingly.

### Report
Give the output path, duration, size, and a timestamped script table. Note voices + style used.
If posted, include a table of platform links.

## Cost per video

- **Claude API**: ~$0.30–$0.50 per video (Sonnet 4.6 pricing)
- **Kokoro TTS**: Free (runs locally)
- **HyperFrames**: Free tier or plan-dependent
- **Blotato**: Covered by subscription
- **Total**: ~$0.30–$0.50 per video

## Reference implementation
The fully working set of scripts lives in `videos/heating-pad-chat/` and `videos/whistleblower-chat/`
and `videos/sick-leave-chat/`:
`gen_audio.py`, `measure_gen.py`, `measure.cjs`, `build.py`, `preview_check.cjs`. Copy these as
the starting template for a new project and swap in the new script + names/title. They already
encode every fix above (real measurement, absolute layout, seek-safe scroll, opaque CTA, verify
loop, sync kokoro API).

## Directory shape
```
videos/<project-name>/
  gen_audio.py
  audio/  msgNN.wav  timing.json
  measure_gen.py  measure.html  measure.cjs  layout.json
  build.py  index.html
  preview_check.cjs  verify/*.png
  renders/video.mp4
```

## Video length guidance

There is no hard limit — length is driven by message count and voice-over duration.

| Messages | Approx. duration | Best for                          |
|----------|------------------|-----------------------------------|
| 12–14    | ~1:15–1:30       | Quick tips, single-point stories  |
| 16–18    | ~1:45–2:15       | Sweet spot for engagement         |
| 20–24    | ~2:30–3:00       | Deeper stories, more back-and-forth |
| 30+      | 4:00+            | Long-form, interview-style        |

**Platform limits:**
- **TikTok**: Max 10 min, but algorithm favors under 90s. 2 min is ideal.
- **Instagram Reels**: Max 15 min, but algorithm favors under 90s.
- **YouTube Shorts**: Max 3 min for Shorts; longer becomes a regular video (still fine).
- **Facebook Reels**: Max 15 min.
- **LinkedIn**: Max 15 min.

**HyperFrames**: Videos under 240s use faster streaming encode. Longer videos still render
but use the non-streaming path (slower, still works).

**Recommendation**: Default to 16–18 messages (~2 minutes). This hits the engagement sweet
spot across all platforms and keeps render times under 2 minutes.

## Customization
- Theme: light (Reddit-story, default) or dark. Aspect 9:16 (default), 16:9, 1:1.
- Header title, two speaker names, two voices — confirm with the user up front.
- Message count unlimited; timing auto-derives from real audio durations.
- Voice speed via `speed` param (0.5-2.0). Emoji supported in text.
