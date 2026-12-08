import math
import subprocess
import wave
from pathlib import Path
import numpy as np

SR = 48000
DUR = 5.0
N = int(SR * DUR)

def add_pop(buf, t_sec, freq=520.0, amp=0.22):
    idx = int(t_sec * SR)
    length = int(0.085 * SR)
    t = np.arange(length) / SR
    f = freq * np.exp(-t * 14.0) + 120.0
    phase = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-t * 42.0) * (1 - np.exp(-t * 450.0))
    sig = np.sin(phase) * env * amp
    end = min(len(buf), idx + length)
    if end > idx:
        buf[idx:end] += sig[: end - idx]

def add_whoosh(buf, t_sec, dur=0.75, amp=0.14):
    idx = int(t_sec * SR)
    length = int(dur * SR)
    rng = np.random.default_rng(42)
    noise = rng.standard_normal(length)
    # Simple moving-average lowpass for warm cinematic air whoosh
    kernel = np.ones(28) / 28.0
    smooth = np.convolve(noise, kernel, mode='same')
    t = np.linspace(0, 1, length)
    env = np.sin(np.pi * t) ** 1.6
    sig = smooth * env * amp
    end = min(len(buf), idx + length)
    if end > idx:
        buf[idx:end] += sig[: end - idx]

def add_desert_bed(buf, amp=0.018):
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(len(buf))
    kernel = np.ones(65) / 65.0
    wind = np.convolve(noise, kernel, mode='same')
    t = np.linspace(0, DUR, len(buf))
    swell = 0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t)
    buf += wind * swell * amp

out_dir = Path(r"out\test_5s_story")
sfx = np.zeros(N, dtype=np.float64)

add_desert_bed(sfx, amp=0.022)
# Pop hits synced to key caption beats
add_pop(sfx, 0.08, freq=560.0, amp=0.20)
add_pop(sfx, 0.92, freq=480.0, amp=0.18)
add_whoosh(sfx, 1.15, dur=0.85, amp=0.16)  # Crane pull-back whoosh
add_pop(sfx, 2.55, freq=620.0, amp=0.22)  # "loops."
add_pop(sfx, 3.82, freq=500.0, amp=0.20)  # "he was crazy."

sfx = np.clip(sfx, -0.95, 0.95)
sfx_wav = out_dir / "sfx.wav"
with wave.open(str(sfx_wav), "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((sfx * 32767).astype(np.int16).tobytes())

mix_wav = out_dir / "mix.wav"
cmd = [
    "ffmpeg", "-y",
    "-i", str(out_dir / "voice.mp3"),
    "-i", str(sfx_wav),
    "-filter_complex",
    "[0:a]aresample=48000,apad=whole_dur=5.0,volume=1.15[v];"
    "[1:a]aresample=48000,volume=0.85[s];"
    "[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
    "-map", "[a]",
    "-t", "5.0",
    "-c:a", "pcm_s16le",
    str(mix_wav)
]
subprocess.run(cmd, check=True)
print("Built audio:", mix_wav)
