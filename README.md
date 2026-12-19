<p align="center">
  <img src="docs/images/hero-banner.jpg" alt="Antigravity Video Studio — Code-to-Video & 3D Reels Pipeline" width="100%">
</p>

<h1 align="center">Antigravity Video Studio</h1>

<p align="center">
  <b>Turn voiceovers, topics, and reference links into studio-grade 9:16 Reels, talking-head motion graphics, and blocky 3D animations—100% locally and for $0.</b>
</p>

<p align="center">
  <a href="https://github.com/1himanshu1804442/antigravity-video-studio/actions/workflows/ci.yml"><img src="https://github.com/1himanshu1804442/antigravity-video-studio/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/Google%20Antigravity-Ready-F2C200?style=for-the-badge&logo=google&logoColor=111318" alt="Google Antigravity">
  <img src="https://img.shields.io/badge/Engine-HyperFrames%200.10-22C55E?style=for-the-badge" alt="HyperFrames">
  <img src="https://img.shields.io/badge/3D%20Engine-Three.js-38BDF8?style=for-the-badge&logo=threedotjs&logoColor=white" alt="Three.js">
  <img src="https://img.shields.io/badge/Audio-Edge--TTS%20%2B%20Whisper-A78BFA?style=for-the-badge" alt="Edge-TTS + Whisper">
  <img src="https://img.shields.io/badge/Skills-25%20Installed-F97316?style=for-the-badge" alt="25 Skills">
  <img src="https://img.shields.io/badge/Cost-%240%20Local-111318?style=for-the-badge" alt="$0 Local">
</p>

<p align="center">
  <a href="#-two-minute-setup-on-any-laptop">2-Minute Setup</a> •
  <a href="#-real-rendered-output">Real Rendered Examples</a> •
  <a href="#-how-the-code-to-video-pipeline-works">Pipeline</a> •
  <a href="#-copy-paste-prompts">Copy-Paste Prompts</a> •
  <a href="#-whats-inside-25-skills--tools">Skills & Tools</a>
</p>

---

## What This Repo Gives You

Instead of dragging clips on a timeline or burning paid SaaS credits, this workspace equips **Google Antigravity** with **25 specialized skills**, **Python audio/research tools**, and **HyperFrames + Three.js** so it edits videos *through deterministic code* and renders crisp `1080×1920` MP4s straight on your machine:

<p align="center">
  <img src="docs/images/styles-showcase.jpg" alt="50/50 Split-Screen Explainers vs In This Town 3D Blocky Reels" width="100%">
</p>

| Capability | What Antigravity Does For You |
|---|---|
| **50/50 Split & Motion Graphics** | Syncs animated data charts, connected step cards, highlighted news cards, B-roll, and center-seam pill captions to exact spoken words. |
| **"In This Town" 3D Animations** | Builds deterministic Roblox/toy-brick 3D towns and articulated characters in Three.js with dynamic facial expressions, fast deadpan TTS, and boing/whoosh SFX. |
| **Voiceover & Caption Automation** | Generates neural narration (`edge-tts`), strips dead air (`ffmpeg silenceremove`), normalizes loudness (`-16 LUFS`), and extracts word-level Whisper timings. |
| **Interactive Brand Design System** | Grills you interactively with clickable UI choices (`grill-me` + `design-system`) and saves dated rules in `brand/` so it never repeats a mistake. |
| **YouTube & Reels Reverse-Engineering** | Downloads any YouTube video or Instagram/TikTok Reel (`yt.py` / `reel_fetch.py`), watches frames + audio, and extracts pacing, hooks, and visual rules. |

---

## Real Rendered Output

Every image below is a **real frame captured directly from MP4s rendered by this exact repository**:

### 1. "In This Town" — Blocky 3D Storytelling Reel (`Three.js + Edge-TTS + Whisper + HyperFrames`)
> *"In this town, every sneeze makes you grow two inches taller..."* — 16.0s `1080×1920` MP4 with rounded toy-brick character rigs, dynamic facial expressions, pastel town houses, water tower scale gag, airplane wing cleaning, synced boing/whoosh SFX, and word-highlighted captions.

<table>
  <tr>
    <td align="center" width="25%"><img src="docs/images/town-01-hook.jpg" alt="Hook in pastel town"><br><b>0:00 — Hook</b><br><sub>Blocky hero on pastel street</sub></td>
    <td align="center" width="25%"><img src="docs/images/town-02-achoo.jpg" alt="Sneeze puff animation"><br><b>0:08 — "Achoo!"</b><br><sub>3D sneeze puffs & scale pop</sub></td>
    <td align="center" width="25%"><img src="docs/images/town-03-tower.jpg" alt="Taller than water tower"><br><b>0:10 — Scale Gag</b><br><sub>Towering past the water tower</sub></td>
    <td align="center" width="25%"><img src="docs/images/town-04-plane.jpg" alt="Cleaning airplane wings"><br><b>0:12 — Payoff</b><br><sub>Wiping a toy plane wing</sub></td>
  </tr>
</table>

<details>
<summary><b>View full 9-frame contact sheet from In This Town render</b></summary>
<p align="center">
  <img src="docs/images/in-this-town-storyboard.jpg" alt="In This Town 9-frame storyboard" width="100%">
</p>
</details>

---

### 2. 50/50 Split-Screen & Motion-Graphics Reel (`HyperFrames + GSAP + Synthesized SFX`)
> Locked from real viral Reel structure: 50/50 split hook, 3-step connected workflow cards, dark animated bar chart with single-accent callout, and highlighted news/rule card.

<table>
  <tr>
    <td align="center" width="25%"><img src="docs/images/split-01-hook.jpg" alt="50/50 Split Hook"><br><b>0:00 — 50/50 Hook</b><br><sub>Grid card + seam pill captions</sub></td>
    <td align="center" width="25%"><img src="docs/images/split-02-steps.jpg" alt="Connected Step Cards"><br><b>0:05 — 3-Step Flow</b><br><sub>Animated yellow connector</sub></td>
    <td align="center" width="25%"><img src="docs/images/split-03-chart.jpg" alt="Animated Bar Chart"><br><b>0:09 — Data Proof</b><br><sub>Single highlighted winner bar</sub></td>
    <td align="center" width="25%"><img src="docs/images/split-04-highlight.jpg" alt="Marker Sweep Card"><br><b>0:13 — Rule Sweep</b><br><sub>Animated gold highlight + CTA</sub></td>
  </tr>
</table>

<details>
<summary><b>View full storyboard sheet from 50/50 Split Reel</b></summary>
<p align="center">
  <img src="docs/images/split-reel-storyboard.jpg" alt="50/50 Split Reel Storyboard" width="100%">
</p>
</details>

---

## How the Code-to-Video Pipeline Works

<p align="center">
  <img src="docs/images/pipeline-flow.jpg" alt="4-Stage Code-to-Video Pipeline" width="100%">
</p>

```mermaid
flowchart LR
    A["🎙️ Voice / Script / Link"] --> B["⏱️ Edge-TTS + FFmpeg Tighten<br/>& Whisper Word Timings"]
    B --> C["🎨 Brand Style + HyperFrames<br/>HTML / GSAP / Three.js Scene"]
    C --> D["🔍 hyperframes check<br/>& snapshot review"]
    D -->|Pass| E["🎬 Local MP4 Render<br/>1080×1920 @ 30fps"]
    D -->|Fix notes| F["📝 Log dated rule<br/>to brand/design.md"]
    F --> C
```

1. **Audio & Timing First**: Record your own voiceover (or generate one via `gen_tts_captions.py` using `edge-tts`). FFmpeg trims dead air (`silenceremove`) and normalizes loudness (`loudnorm`), then Faster-Whisper extracts exact word-by-word timestamps into `words.json`.
2. **Code, Not Pixels**: Antigravity writes deterministic HTML/CSS/GSAP scenes or Three.js `hf-seek` 3D animations anchored to those exact word timestamps—never `setTimeout`, never `Math.random()`, and always locked inside `9:16` Reels safe zones (`x: 120–888`, `y: 288–1248`).
3. **Inspect Before Rendering**: `hyperframes check --safe-zone reels --json` catches overlapping tweens, small text (`< 28px`), and contrast issues; `hyperframes snapshot` renders a contact sheet so you verify framing before a full MP4 export.
4. **Self-Learning Revisions**: Every timestamped note you give (e.g. *"at 0:14 adjust pullback"*) edits only that shot and appends a dated rule to `brand/style.md` or `brand/design.md`.

---

## Two-Minute Setup on Any Laptop

Everything is bundled so you never have to manually hunt for tools or skills again.

### Option A: Clone the Full Studio Workspace (Recommended)
```powershell
git clone https://github.com/1himanshu1804442/antigravity-video-studio.git
cd antigravity-video-studio
```

Run the one-command installer once:

- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .agents/skills/video-studio/scripts/setup.ps1
  ```
- **macOS / Linux**:
  ```bash
  bash .agents/skills/video-studio/scripts/setup.sh
  ```

> **What `setup.ps1` / `setup.sh` installs automatically:**
> `FFmpeg` (`Gyan.FFmpeg` / `brew`) • `HyperFrames CLI` (`npm install -g hyperframes`) • `chrome-headless-shell` (`hyperframes browser ensure`) • Python deps (`faster-whisper`, `edge-tts`, `yt-dlp`, `numpy`, `Pillow`, `google-api-python-client`) • Full environment verification via `hyperframes doctor --json`.

Then open the cloned folder in **Google Antigravity**—it automatically discovers `GEMINI.md` and all **25 skills**!

### Option B: Install Just the `video-studio` Skill Into Another Project
```bash
npx skills add 1himanshu1804442/antigravity-video-studio
```
Or copy `.agents/skills/video-studio/` into any workspace's `.agents/skills/` folder and run its `scripts/setup.ps1` (or `setup.sh`).

---

## Copy-Paste Prompts

Open this workspace in **Google Antigravity** and try any of these right away:

| Goal | Prompt to Send |
|---|---|
| **Build your own brand look** | *"Set up my brand design system using `design-system` and `grill-me`, and make it interactive so I click options."* |
| **Make an "In This Town" 3D Reel** | *"Using `video-studio`, make a 16-second 'In This Town' blocky 3D animated Reel about [your weird town rule], with fast TTS narration, SFX, and word-synced captions."* |
| **Edit a talking-head clip / voiceover** | *"I dropped my clip/voiceover into `assets/`. Edit it into a 50/50 split motion-graphics Reel following `brand/style.md`, and grill me on shot choices before rendering."* |
| **Reverse-engineer a Reel / YouTube video** | *"Analyze this video frame by frame and extract its hook, pacing, and visual rules: [paste link]"* |
| **Fix a v1 render cleanly** | *"At 0:04 fix the caption spacing, at 0:09 zoom out slightly, and save those rules with today's date in `brand/design.md`."* |

---

## What's Inside (25 Skills & Tools)

```text
antigravity-video-studio/
├── .agents/skills/
│   ├── video-studio/              # ★ Master portable skill (setup scripts, TTS+Whisper pipeline, SFX synth, 3D & split templates)
│   │   ├── SKILL.md
│   │   ├── scripts/               # setup.ps1, setup.sh, gen_tts_captions.py, gen_sfx_beat.py
│   │   ├── references/            # locked-style.md, workflows-and-sources.md
│   │   └── examples/              # split-reel/ & in-this-town-3d/ (offline-ready Three.js libs included)
│   ├── hyperframes*               # hyperframes, hyperframes-cli, hyperframes-registry, media-use, style-sampling, reverse-any-video, figma, slideshow, remotion-to-hyperframes
│   ├── grill-me/                  # Interactive decision-tree interviewing
│   ├── design-system/ edit/       # Brand builder, script-and-audio prep, storyboard-first editor
│   └── research/ video-breakdown/ # about-me, analyse, bullseye, channel-analysis, outlier-pulse, breakout-detector, hook-machine, script, study
├── brand/                         # Locked editing style (brand/style.md) + your custom design.md / about_me/
├── tools/                         # transcribe.py, tighten.py, captions.py, gif2mp4.py, edit_kit/, yt.py, reel_fetch.py, thumbs.py, script_check.py
├── docs/images/                   # README illustrations & rendered storyboard previews
├── sfx/                           # Drop custom sound effects here (click, whoosh, pop, ding)
├── assets/ & videos/              # Your local footage & rendered projects (excluded from git via .gitignore)
├── GEMINI.md                      # Workspace rules loaded automatically by Antigravity
└── requirements.txt               # Python packages
```

<details>
<summary><b>Optional Extras (YouTube Stats API, Canva Ideas Table, Audio Inspection)</b></summary>

1. **YouTube Data API Key (Optional)**: Needed only for channel outlier scans and view counts in `tools/yt.py` (`watch` and transcripts work without a key). Follow [tools/YT_API_KEY_SETUP.md](tools/YT_API_KEY_SETUP.md) and put your key in `tools/.env` (git-ignored).
2. **Canva Plugin (Optional)**: Enable the Canva plugin in Antigravity to sync `research` and `analyse` outputs into a live Canva doc.
3. **HyperFrames Desktop App (Optional)**: Download from [hyperframes.studio](https://hyperframes.studio/studio/download?os=windows&src=cli) to tweak rendered compositions visually.

</details>

---

## Credits & Upstream Sources
Built and unified for Google Antigravity by **Himanshu Yadav** (`1himanshu1804442`), combining workflows and open-source kits from:
- [HeyGen HyperFrames](https://github.com/heygen-com/hyperframes) — Apache 2.0 HTML/GSAP/Three.js video renderer
- [Matt Pocock's Skills](https://github.com/mattpocock/skills) — `grill-me` interactive workflow
- [Mohcen56/ytb-edit-kit](https://github.com/Mohcen56/ytb-edit-kit) — Whisper timing, pause tightening, and shot builder
- [Mohcen56/ytb-research-skills](https://github.com/Mohcen56/ytb-research-skills) — YouTube & Reels breakdown toolkit
- [Mo.D | AI on Easy Mode](https://youtu.be/dfGifpSSCfM) — Inspiration for the free Google Antigravity editing stack
