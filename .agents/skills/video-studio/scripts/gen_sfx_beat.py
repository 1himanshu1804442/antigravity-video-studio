"""Synthesize clean WAV sound effects and a rhythmic background beat for HyperFrames projects."""

import argparse
import wave
from pathlib import Path

import numpy as np

SAMPLE_RATE = 44100


def save_wav(path: Path, samples: np.ndarray) -> None:
    """Save normalized mono PCM WAV file."""
    clipped = np.clip(samples, -1.0, 1.0)
    pcm = (clipped * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def generate_assets(out_dir: Path, duration: float) -> None:
    """Generate beat.wav and pop/whoosh/boing/ding SFX WAV files."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)

    # Pop SFX (0.12s)
    t = np.linspace(0, 0.12, int(SAMPLE_RATE * 0.12), False)
    pop_freq = np.linspace(620, 240, len(t))
    save_wav(out_dir / "sfx_pop.wav", np.sin(2 * np.pi * np.cumsum(pop_freq) / SAMPLE_RATE) * np.exp(-t * 32) * 0.45)

    # Whoosh SFX (0.25s)
    t = np.linspace(0, 0.25, int(SAMPLE_RATE * 0.25), False)
    noise = np.convolve(rng.normal(0, 1, len(t)), np.ones(22) / 22.0, mode="same")
    save_wav(out_dir / "sfx_whoosh.wav", noise * (np.sin(np.pi * t / 0.25) ** 1.5) * 0.35)

    # Boing SFX (0.28s)
    t = np.linspace(0, 0.28, int(SAMPLE_RATE * 0.28), False)
    boing_freq = 240 + 380 * (1 - np.exp(-t * 14)) + 45 * np.sin(2 * np.pi * 24 * t)
    save_wav(out_dir / "sfx_boing.wav", np.sin(2 * np.pi * np.cumsum(boing_freq) / SAMPLE_RATE) * np.exp(-t * 8) * 0.5)

    # Ding SFX (0.35s)
    t = np.linspace(0, 0.35, int(SAMPLE_RATE * 0.35), False)
    ding = (0.6 * np.sin(2 * np.pi * 880 * t) + 0.3 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 10) * 0.35
    save_wav(out_dir / "sfx_ding.wav", ding)

    # Rhythmic background beat
    beat_dur = duration + 0.5
    t = np.linspace(0, beat_dur, int(SAMPLE_RATE * beat_dur), False)
    beat = np.zeros_like(t)
    step = 0.46875 / 2.0  # 128 BPM 8th notes
    melody = [261.63, 329.63, 392.00, 329.63, 293.66, 349.23, 440.00, 392.00]
    for idx_n, b in enumerate(np.arange(0, beat_dur, step)):
        idx = int(b * SAMPLE_RATE)
        blen = min(int(0.16 * SAMPLE_RATE), len(t) - idx)
        bt = np.linspace(0, blen / SAMPLE_RATE, blen, False)
        if idx_n % 2 == 0:
            kf = np.linspace(115, 50, blen)
            beat[idx : idx + blen] += np.sin(2 * np.pi * np.cumsum(kf) / SAMPLE_RATE) * np.exp(-bt * 24) * 0.22
        else:
            beat[idx : idx + blen] += rng.normal(0, 1, blen) * np.exp(-bt * 55) * 0.04
        note = melody[idx_n % len(melody)]
        beat[idx : idx + blen] += np.sin(2 * np.pi * note * bt) * np.exp(-bt * 14) * 0.08
    save_wav(out_dir / "beat.wav", beat)
    print(f"OK: generated beat.wav ({beat_dur:.1f}s) and SFX WAVs in {out_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate procedural beat and SFX WAV assets.")
    parser.add_argument("--out-dir", required=True, help="Output assets directory")
    parser.add_argument("--duration", type=float, default=16.0, help="Target beat duration in seconds")
    args = parser.parse_args()
    generate_assets(Path(args.out_dir), args.duration)


if __name__ == "__main__":
    main()
