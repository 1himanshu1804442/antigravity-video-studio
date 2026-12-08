# Antigravity Video Studio

Complete, free AI video editing, 3D animation, and YouTube/Reels research workspace for **Google Antigravity**.

Built with **HyperFrames** (HTML/GSAP/Three.js-to-MP4), **FFmpeg**, **Edge-TTS**, **Faster-Whisper**, **yt-dlp**, **Grill Me**, **ytb-edit-kit**, and **ytb-research-skills**.

---

## Quick Start on Any New Laptop (2 Minutes)

### Option 1: Clone the Full Ready-to-Use Workspace
```powershell
git clone https://github.com/1himanshu1804442/antigravity-video-studio.git
cd antigravity-video-studio
```

Then run the one-command installer:
- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .agents/skills/video-studio/scripts/setup.ps1
  ```
- **macOS / Linux**:
  ```bash
  bash .agents/skills/video-studio/scripts/setup.sh
  ```

Open the cloned folder in **Google Antigravity** and ask it to:
- *"Build my design system interactively"* (`design-system` + `grill-me`)
- *"Make a 50/50 split motion-graphics Reel from my voiceover"* (`video-studio` / `edit`)
- *"Make an 'In This Town' 3D blocky animated Reel about [topic]"* (`video-studio`)
- *"Analyze this YouTube/Instagram link: [url]"* (`video-breakdown` / `reel_fetch.py`)

### Option 2: Install Just the `video-studio` Skill Into Another Project
```bash
npx skills add 1himanshu1804442/antigravity-video-studio
```
Or copy `.agents/skills/video-studio/` into your project's `.agents/skills/` (or `~/.gemini/config/skills/`) and run its `setup.ps1` / `setup.sh` script.

---

## What's Inside

| Folder | Contents |
|---|---|
| `.agents/skills/video-studio/` | Master skill (`SKILL.md`), `setup.ps1`/`setup.sh`, `gen_tts_captions.py`, `gen_sfx_beat.py`, locked style references, and starter templates (`split-reel`, `in-this-town-3d`) |
| `.agents/skills/` | 25 Antigravity skills (`video-studio`, `hyperframes*`, `grill-me`, `design-system`, `edit`, `script-and-audio`, `video-breakdown`, `research`, `hook-machine`, etc.) |
| `brand/` | Locked visual/editing style (`brand/style.md`) and user brand files (`design.md`, `design.json`, `about_me/`) |
| `tools/` | Python utilities (`transcribe.py`, `tighten.py`, `captions.py`, `gif2mp4.py`, `edit_kit/`, `yt.py`, `reel_fetch.py`, `thumbs.py`, `script_check.py`) |
| `assets/`, `sfx/`, `videos/`, `research/` | Workspace media, sound effects, active edits, and reference breakdowns |

---

## Credits
Combines and builds upon open-source work from [HeyGen HyperFrames](https://github.com/heygen-com/hyperframes), [Matt Pocock's Skills](https://github.com/mattpocock/skills), [Mohcen56/ytb-edit-kit](https://github.com/Mohcen56/ytb-edit-kit), and [Mohcen56/ytb-research-skills](https://github.com/Mohcen56/ytb-research-skills).
