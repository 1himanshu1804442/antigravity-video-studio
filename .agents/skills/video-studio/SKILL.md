---
name: video-studio
description: >-
  End-to-end AI video editing and 3D animation studio for Antigravity using HyperFrames, FFmpeg, Edge-TTS, Whisper word-timing, and Three.js. Use when setting up a new machine, editing talking-head/50-50 split Reels with motion graphics, generating "In This Town" blocky 3D animated Reels, or studying reference YouTube/Instagram videos.
---

# Antigravity Video Studio

Complete code-to-video editing, research, and 3D animation workflow for Antigravity—replaces timeline dragging with deterministic HTML/GSAP/Three.js timelines rendered locally to MP4 via HyperFrames and FFmpeg.

## 1. One-Command Machine Setup (New Laptop / Friend's Setup)

Run the bootstrap script matching the OS before building or rendering:

- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .agents/skills/video-studio/scripts/setup.ps1
  ```
- **macOS / Linux**:
  ```bash
  bash .agents/skills/video-studio/scripts/setup.sh
  ```

The setup script installs/verifies:
1. **FFmpeg / FFprobe** (`Gyan.FFmpeg` on Windows via `winget`, `ffmpeg` on macOS via `brew`)
2. **HyperFrames CLI** (`npm install -g hyperframes`) + Chromium headless shell (`hyperframes browser ensure`)
3. **Python 3.10+ packages**: `faster-whisper`, `numpy`, `Pillow`, `google-api-python-client`, `yt-dlp`, `edge-tts`
4. Runs `hyperframes doctor --json` and Python import verification so you know the machine is ready to render immediately.

> **Verify setup manually anytime:**
> `ffmpeg -version`, `hyperframes doctor --json`, and `python -c "import faster_whisper, edge_tts, yt_dlp, PIL, numpy; print('OK')"`

---

## 2. Choose a Workflow

### Workflow A: 50/50 Split-Screen & Motion-Graphics Reel (Locked Brand Style)
Follow [references/locked-style.md](./references/locked-style.md) (and `brand/style.md` / `brand/design.md` if customized):
1. Scaffold or copy starter template: `hyperframes init videos/<slug> --skip-skills --skill=hyperframes` (or copy `.agents/skills/video-studio/examples/split-reel/`).
2. Prepare audio:
   - If you have voiceover audio, run `python tools/transcribe.py <voice>` and `python tools/tighten.py`, or run `python .agents/skills/video-studio/scripts/gen_tts_captions.py` for TTS + tightened audio + synced captions.
   - Generate clean beat + SFX WAVs if `sfx/` is empty:
     ```powershell
     python .agents/skills/video-studio/scripts/gen_sfx_beat.py --out-dir videos/<slug>/assets --duration 15.5
     ```
3. Build modular scenes in `compositions/` (50/50 split hook, 3-step connected cards, dark animated bar chart with one accent highlight, white highlighted rule/news card) keeping text inside the 9:16 Reels safe zone (`x: 120–888`, `y: 288–1248`, `>= 28px` font size).
4. Validate & render (see Section 3).

### Workflow B: "In This Town" Blocky 3D Animated Reel (Three.js + HyperFrames)
Follow the viral 3D faceless storytelling format detailed in [references/locked-style.md](./references/locked-style.md):
1. Copy the starter template `.agents/skills/video-studio/examples/in-this-town-3d/` into `videos/<slug>/` (includes local `lib/three.module.min.js` and `lib/RoundedBoxGeometry.js`, zero external CDN lag).
2. Generate fast, deadpan voiceover + FFmpeg silence tightening + Whisper word-synced captions:
   ```powershell
   python .agents/skills/video-studio/scripts/gen_tts_captions.py `
     --text "In this town, ..." `
     --out-dir videos/<slug> `
     --voice en-US-AndrewNeural --rate "+18%" --pitch "+6Hz"
   ```
   Review generated `assets/words.json` and fix any Whisper homophone spellings by exact word index before building final `captions.html`.
3. Synthesize matching beat + boing/whoosh/pop SFX:
   ```powershell
   python .agents/skills/video-studio/scripts/gen_sfx_beat.py --out-dir videos/<slug>/assets --duration 16.0
   ```
4. Customize the Three.js deterministic `renderAt(t)` choreography (driven strictly by `hf-seek`, seeded PRNG `mulberry32`, never `Math.random()` or `requestAnimationFrame`), and match `data-duration` on `#root` + audio tracks.
5. Validate & render (see Section 3).

### Workflow C: Study Any Reference YouTube Video or Instagram Reel
- **Instagram / TikTok Reel**: `python tools/reel_fetch.py "<url>"` -> inspect `video.mp4`, `audio.mp3`, `meta.json`, and `frames/` directly.
- **YouTube Video**: `python tools/yt.py watch "<url>"` (or `yt-dlp --js-runtimes node`) -> inspect video/audio directly, then save approved takeaways to `brand/style.md` or `brand/design.md` with the date.
- Also consult [references/workflows-and-sources.md](./references/workflows-and-sources.md) for HyperFrames vs. Remotion guidance and spatial safe-zone best practices.

---

## 3. Mandatory Verification Loop (Never Skip Before Render)

Run inside `videos/<slug>/`:
1. **Lint & Safe-Zone Check**:
   ```powershell
   hyperframes check --safe-zone reels --json
   ```
   Fix any errors (e.g., `outside_safe_zone`, overlapping GSAP tweens, missing `isolation: isolate` on negative z-index, or text under 28px). Mark full-bleed 3D `<canvas>` with `data-layout-allow-overflow="true"`.
2. **Visual Snapshot Check**:
   ```powershell
   hyperframes snapshot --at "0,1.5,4.0,7.5,11.0,14.5" --json
   ```
   Read `contact-sheet.jpg` with `read_file` to catch clipped heads, crowded caption gaps, or off-center cards before spending time rendering.
3. **Final Render & Playback Check**:
   ```powershell
   hyperframes render . -o renders/output_v01.mp4
   ```
   Inspect `renders/output_v01.mp4` (`read_file`) to verify audio sync, pacing, and visual polish.
