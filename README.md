# iMessage Video Skill for Claude Code

A Claude Code skill that creates animated iMessage / Reddit-story text-conversation videos with AI voice-over.

## Features

- Realistic iPhone chat UI (Reddit-story style)
- Two speakers with typing indicators and avatars
- AI voice-over using Kokoro TTS (runs locally, free)
- Subscribe CTA card at the end
- Frame-accurate audio/text sync
- Auto-post to TikTok, Instagram, YouTube, Facebook, LinkedIn via Blotato
- Measure-then-build-then-verify pipeline (no scroll drift)

## Installation

Copy the `imessage-video` folder into your Claude Code skills directory:

```bash
# macOS/Linux
cp -r imessage-video ~/.claude/skills/

# Windows
xcopy /E imessage-video %USERPROFILE%\.claude\skills\imessage-video\
```

Then restart your Claude Code session. The skill will be available as `/imessage-video`.

## Prerequisites

- [HyperFrames CLI](https://hyperframes.heygen.com): `npx skills add heygen-com/hyperframes`
- Python 3.10+ with `pip install kokoro-onnx soundfile`
- Node.js + Playwright
- ffmpeg on PATH
- Kokoro model files (see skill.md for download links)

## Usage

```
/imessage-video <paste Reddit post or content here>
```

The skill will turn the content into a two-person conversation, generate voice-over, render an MP4, and optionally post to social media.

## Cost

~$0.30-$0.50 per video in Claude API costs. TTS and rendering are free/local.
