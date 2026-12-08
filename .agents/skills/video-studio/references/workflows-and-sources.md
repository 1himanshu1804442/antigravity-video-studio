# Curated Workflows, Sources & Best Practices

## Core Open-Source Ecosystem
- **Google Antigravity** (`https://antigravity.google`): Free agent IDE/app with large context window.
- **HyperFrames** (`https://github.com/heygen-com/hyperframes`): Apache 2.0 HTML/CSS/GSAP/Three.js deterministic video renderer.
- **Grill Me** (`https://github.com/mattpocock/skills`): Interactive question-first design/planning skill.
- **ytb-edit-kit** (`https://github.com/Mohcen56/ytb-edit-kit`): Voiceover Whisper transcription, silence tightening, styled `.srt`/`.ass` captions, and edit pipeline.
- **ytb-research-skills** (`https://github.com/Mohcen56/ytb-research-skills`): YouTube & Instagram Reel/TikTok analysis (`yt.py`, `reel_fetch.py`, `thumbs.py`, `script_check.py`).

## HyperFrames vs. Remotion (When to Use Which)
- **Use HyperFrames** for rapid AI-agent editing, Reels, split-screen explainers, and 3D Three.js scenes (zero React/Webpack build overhead, Apache 2.0 at any team size, editable visually in the HyperFrames desktop app).
- **Use Remotion** when embedding strict TypeScript/React component libraries into SaaS pipelines (free for individuals/teams <= 3 seats). Installed `remotion-to-hyperframes` converts Remotion code to HyperFrames.

## Production Best Practices (Synthesized Across YouTube, Reddit & Docs)
1. **Audio-First & Fixed FPS**: Generate/tighten voiceover and extract Whisper word timestamps *before* coding visual cuts. Keep video assets at fixed 30 or 60 fps.
2. **Deterministic Time Only**: Never use `setTimeout`, `requestAnimationFrame`, or `Math.random()`. Use GSAP `fromTo` timelines or `hf-seek` pure `renderAt(t)` + seeded PRNG (`mulberry32`).
3. **Strict Safe Zones (9:16 Vertical)**: Keep readable text `>= 28px`, within `x: 120–888` (narrowing to `780` below `y: 840`) and `y: 288–1248`, avoiding platform UI bars and action buttons.
4. **Verify Before Full Render**: Always run `hyperframes check --safe-zone reels --json` and inspect `hyperframes snapshot` `contact-sheet.jpg` to catch spacing, occlusion, or clipped framing early.
5. **Dated Rule Memory**: Log every human revision rule in `brand/design.md` or `brand/style.md` with the date so mistakes are never repeated.
