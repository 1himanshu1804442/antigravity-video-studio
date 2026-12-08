# Video Editing & Research Workspace

This workspace combines the custom `video-studio` skill, YouTube/short-form editing kit (`ytb-edit-kit`), research partner (`ytb-research-skills`), `hyperframes`, and `grill-me` skills for Antigravity.

## First Run
- If `ffmpeg` or `hyperframes` isn't installed on this machine yet, run `.agents/skills/video-studio/scripts/setup.ps1` (Windows) or `setup.sh` (macOS/Linux).
- If `brand/design.md` does not exist yet, check `brand/style.md` or run `design-system` (or `grill-me`) before custom edits so every video follows your colors, fonts, captions, pacing, and sound rules.
- If `brand/about_me/` is empty, run `about-me` before strategy, scripts, or research reports.

## Core Rules
- Always read `brand/style.md`, `brand/design.md`, and `brand/about_me/` (when present) before visual edits, scripts, or research reports.
- On-screen text must use the creator's exact script words—never paraphrase without asking.
- Never guess unclear targets, timing, or shot choices; ask short interactive option questions instead.
- Save every locked revision rule into `brand/design.md` or `brand/style.md` with the date so mistakes are never repeated.
- Run Python scripts with `python` (not `python3` on Windows). FFmpeg, Node.js, and HyperFrames CLI are required.
- Keep API keys strictly inside `tools/.env` and never print or upload them.

## Folder Structure
```text
.agents/skills/   Installed Antigravity skills (video-studio, editing, research, hyperframes, grill-me)
brand/            style.md, about_me/, design.md, design.json, hook_rubric.md, ideas_doc.md
assets/           Your B-roll, screenshots, screen recordings, GIFs, and memes
sfx/              Your sound effects (click, whoosh, pop, ding, typing)
videos/           One project folder per video you edit
research/         Downloaded reference videos, frames, thumbnails/, and breakdown notes
tools/            Python helpers (transcribe, tighten, captions, gif2mp4, yt, reel_fetch, thumbs, script_check, edit_kit/)
```
