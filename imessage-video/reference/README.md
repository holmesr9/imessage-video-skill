# Reference scripts — iMessage / Reddit-story video pipeline

These are the **working, verified** scripts from `videos/heating-pad-chat/`. Copy them into a
new project folder and adapt. They encode every hard-won fix (real measurement, absolute
layout, seek-safe scroll, opaque CTA card, verify loop).

## What each does
- **measure_gen.py** — writes `measure.html` (all bubbles visible, exact final CSS). Set
  `NAME_SENT`, `NAME_RECV`, `AVATAR_RECV`. Reads `audio/timing.json`.
- **measure.cjs** — Playwright loads measure.html, reads real `offsetTop`/`offsetHeight` per
  `.message-row`, writes `layout.json`. Run with `node measure.cjs` (`.cjs` because project
  package.json is `type:module`).
- **build.py** — generates `index.html` from `timing.json` + `layout.json`. Light Reddit-story
  style, bottom-anchored absolute scroll, synced audio, opaque CTA card. Set `NAME_SENT`,
  `NAME_RECV`, `AVATAR_RECV`, and the header title (`Reddit Stories`).
- **preview_check.cjs** — Playwright seeks `window.__timelines.main` to key times and
  screenshots to `verify/` for fast pre-render verification.

## IMPORTANT: paths are hardcoded
Every script has `PROJ = r"C:\Users\holme\skill\videos\heating-pad-chat"` (or the equivalent in
the `.cjs` files). **Find-and-replace that path** to the new project dir before running.

## Order
```bash
# 0. init project, generate audio + timing.json (see SKILL.md Step 2)
python measure_gen.py        # -> measure.html
node   measure.cjs           # -> layout.json
python build.py              # -> index.html
npx hyperframes lint .       # 0 errors
node   preview_check.cjs      # -> verify/*.png  (READ THESE before rendering)
npx hyperframes render . -q draft -o ./renders/video.mp4
ffmpeg -y -ss 82 -i renders/video.mp4 -frames:v 1 verify/final_82s.png -loglevel error
```

## Tuning knobs (build.py)
- `CHAT_AREA_H=1540`, `BOTTOM_MARGIN=40` — where the newest bubble's bottom sits.
- `target_y(i) = (CHAT_AREA_H - BOTTOM_MARGIN) - layout[i].bottom` — the scroll model.
- `cta_start = total - 2.5` — when the subscribe card appears.
- Dark-mode variant: swap `:root` colors, drop avatars, single contact name in header.
