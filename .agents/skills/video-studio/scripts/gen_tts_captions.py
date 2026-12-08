"""Generate tightened Edge-TTS voiceover, Whisper word timestamps, and HyperFrames captions.html."""

import argparse
import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts
from faster_whisper import WhisperModel


async def synthesize_tts(text: str, voice: str, rate: str, pitch: str, raw_path: Path) -> None:
    """Synthesize speech audio using edge-tts."""
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(str(raw_path))


def tighten_and_normalize(raw_path: Path, out_path: Path) -> float:
    """Trim dead air pauses, normalize loudness to -16 LUFS, and return duration in seconds."""
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(raw_path),
            "-af",
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-40dB:"
            "stop_periods=-1:stop_duration=0.14:stop_threshold=-38dB,"
            "loudnorm=I=-16:TP=-1.5:LRA=11",
            str(out_path),
        ],
        check=True,
    )
    dur_str = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(out_path),
        ],
        text=True,
    ).strip()
    return float(dur_str)


def extract_words(audio_path: Path, model_size: str) -> list[dict]:
    """Extract word-level timestamps from audio via faster-whisper."""
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(audio_path), word_timestamps=True)
    words = []
    for seg in segments:
        for word in seg.words:
            words.append(
                {
                    "word": word.word.strip(),
                    "start": round(word.start, 3),
                    "end": round(word.end, 3),
                }
            )
    return words


def build_caption_groups(words: list[dict], max_words: int = 3) -> list[list[dict]]:
    """Group word timestamps into punchy 2-3 word caption beats."""
    groups: list[list[dict]] = []
    current: list[dict] = []
    for i, w in enumerate(words):
        current.append(w)
        is_end = w["word"].endswith((".", ",", "!", "?"))
        next_gap = (words[i + 1]["start"] - w["end"]) if i + 1 < len(words) else 1.0
        if len(current) >= max_words or (len(current) >= 2 and (is_end or next_gap >= 0.14)):
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


def render_captions_html(groups: list[list[dict]], total_dur: float, out_path: Path) -> None:
    """Write a safe-zone-compliant, word-highlighted HyperFrames captions.html composition."""
    group_divs = []
    tweens = []

    for gi, grp in enumerate(groups):
        g_start = round(max(0.02, grp[0]["start"] - 0.02), 3)
        next_start = groups[gi + 1][0]["start"] - 0.03 if gi + 1 < len(groups) else total_dur - 0.02
        g_end = round(min(max(grp[-1]["end"] + 0.14, g_start + 0.25), next_start), 3)
        if gi == len(groups) - 1:
            g_end = round(max(g_end, total_dur - 0.02), 3)

        spans = []
        for wi, w in enumerate(grp):
            wid = f"cg{gi}-w{wi}"
            spans.append(f'<span id="{wid}" class="cap-word">{w["word"]}</span>')
            w_dur = max(0.02, w["end"] - w["start"])
            in_dur = round(min(0.06, w_dur * 0.7), 3)
            tweens.append(
                f'tl.fromTo("#{wid}", {{ color: "#ffffff", scale: 1 }}, '
                f'{{ color: "#f2c200", scale: 1.07, duration: {in_dur}, ease: "back.out(2)" }}, {w["start"]:.3f});'
            )
            if wi + 1 < len(grp):
                out_t = round(max(w["end"], w["start"] + in_dur + 0.005), 3)
                tweens.append(
                    f'tl.to("#{wid}", {{ color: "#ffffff", scale: 1, duration: 0.06 }}, {out_t:.3f});'
                )

        gid = f"cg{gi}"
        group_divs.append(
            f'    <div id="{gid}" class="cap-group" style="visibility: hidden; opacity: 0;">'
            + " ".join(spans)
            + "</div>"
        )
        tweens.append(f'tl.set("#{gid}", {{ visibility: "visible" }}, {g_start:.3f});')
        tweens.append(
            f'tl.fromTo("#{gid}", {{ opacity: 0, y: 16, scale: 0.9 }}, '
            f'{{ opacity: 1, y: 0, scale: 1, duration: 0.1, ease: "back.out(1.8)" }}, {g_start:.3f});'
        )
        exit_t = max(g_start + 0.12, round(g_end - 0.07, 3))
        tweens.append(
            f'tl.to("#{gid}", {{ opacity: 0, y: -6, duration: 0.07, ease: "power2.in" }}, {exit_t:.3f});'
        )
        tweens.append(f'tl.set("#{gid}", {{ opacity: 0, visibility: "hidden" }}, {g_end:.3f});')

    html = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
      overflow: visible;
      font-family: "Montserrat", "Inter", sans-serif;
      pointer-events: none;
    }}
    .cap-group {{
      position: absolute;
      left: 200px;
      top: 1090px;
      width: 680px;
      text-align: center;
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      align-items: center;
      column-gap: 26px;
      row-gap: 10px;
      padding: 16px 30px;
      border-radius: 26px;
      background: rgba(14, 16, 22, 0.78);
      border: 2px solid rgba(255, 255, 255, 0.18);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
      overflow: visible;
    }}
    .cap-word {{
      display: inline-block;
      font-size: 46px;
      font-weight: 900;
      line-height: 1.15;
      color: #ffffff;
      text-transform: uppercase;
      letter-spacing: -0.01em;
      text-shadow: 0 3px 0 rgba(0, 0, 0, 0.75);
    }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(group_divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10) + "    ".join(tweens)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate TTS audio and HyperFrames word-synced captions.")
    parser.add_argument("--text", help="Script text to narrate")
    parser.add_argument("--script-file", help="Path to a text file containing script narration")
    parser.add_argument("--out-dir", required=True, help="HyperFrames project directory (e.g. videos/my-reel)")
    parser.add_argument("--voice", default="en-US-AndrewNeural", help="Edge-TTS voice name")
    parser.add_argument("--rate", default="+18%", help="Speech rate adjustment")
    parser.add_argument("--pitch", default="+6Hz", help="Speech pitch adjustment")
    parser.add_argument("--model", default="base", help="Whisper model size")
    args = parser.parse_args()

    if args.script_file:
        script_text = Path(args.script_file).read_text(encoding="utf8").strip()
    elif args.text:
        script_text = args.text.strip()
    else:
        raise SystemExit("Provide either --text or --script-file.")

    project = Path(args.out_dir)
    assets = project / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    raw_mp3 = assets / "voice_raw.mp3"
    voice_mp3 = assets / "voice.mp3"
    asyncio.run(synthesize_tts(script_text, args.voice, args.rate, args.pitch, raw_mp3))
    duration = tighten_and_normalize(raw_mp3, voice_mp3)

    words = extract_words(voice_mp3, args.model)
    (assets / "words.json").write_text(json.dumps(words, indent=2), encoding="utf8")

    groups = build_caption_groups(words)
    render_captions_html(groups, duration, project / "compositions" / "captions.html")
    print(f"OK: duration={duration:.3f}s words={len(words)} groups={len(groups)} -> {project}")


if __name__ == "__main__":
    main()
