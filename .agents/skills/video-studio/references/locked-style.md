# Locked Style & Trend Blueprints

## 1. 50/50 Split-Screen + Motion-Graphics Interrupt Style
*(Locked 2026-12-08 from reference Reel analysis)*

- **Canvas**: `1080×1920` (9:16 vertical, 30 fps).
- **Base Split (50/50)**:
  - Bottom 50%: Talking-head footage (tight eye-level framing, clean key light).
  - Top 50%: Fast-changing B-roll, PNG product cutouts, floating callout pills, and 3-step micro-pills.
- **Full-Screen Visual Interrupts (every 4–6 seconds)**:
  - Connected rounded white icon cards on dark canvas with animated accent line.
  - Dark animated horizontal bar chart with one highlighted accent bar + source citation.
  - Clean white news/rule card with animated highlight marker sweep over key words.
- **Captions & Contrast**:
  - `1–4` word phrases inside a white rounded pill or dark translucent pill with bold sans-serif text, anchored near the center seam (`y ≈ 920–1090px`), safely inside `x: 120–888px` and above `y: 1248px`.
  - One primary highlight accent (`#F2C200` gold/yellow) per frame.
- **Audio**: Voiceover clearly on top; rhythmic low-volume beat underneath; crisp pop/whoosh/ding SFX synced to motion hits.

---

## 2. "In This Town" Blocky 3D Viral Storytelling Style
- **Hook**: Open on frame 0 with the 3D town + hero and immediately speak *"In this town, [bizarre rule]..."*
- **Visuals**:
  - Rounded bevelled toy-brick / Roblox-style 3D characters (`RoundedBoxGeometry`) with 2-segment jointed arms + thumb, oversized hoodies, sneakers, and dynamic CanvasTexture faces (`normal`, `windup`, `sneeze`, `shocked`, `happy`).
  - Pastel low-poly houses, trees, sidewalks, clouds, and an iconic tall landmark (e.g., water tower) for scale gags.
  - Driven deterministically via Three.js + HyperFrames `hf-seek` (`renderAt(t)` pure function of time, seeded `mulberry32` PRNG, zero `requestAnimationFrame`).
- **Pacing & Audio**:
  - Fast cadence (`+18%` rate, `+6Hz` pitch via `edge-tts`), tight silence removal (`silenceremove`) + `-16 LUFS` normalization (`loudnorm`).
  - Quick camera cuts every `1.5–3.0s`, rhythmic repetition gag (3 rapid beats with puff clouds & `sfx_boing.wav`), and a seamless camera pull-back at the end to loop cleanly back to frame 0.
  - Bold uppercase `2–3` word dynamic captions highlighting each spoken word in `#F2C200`.
