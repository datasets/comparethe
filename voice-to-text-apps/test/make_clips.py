"""Rebuild the clips from the public recordings (they are also stored in clips/).

usage: make_clips.py WORKDIR   (needs ffmpeg, numpy, soundfile)
WORKDIR must hold: fleurs/<file>.wav (from google/fleurs, data/en_us/audio/test.tar.gz),
ami/<audio_id>.wav (edinburghcstr/ami, config ihm, split test) and noise.ogg
(https://commons.wikimedia.org/wiki/File:Cafe_ambiance.ogg, CC0).
"""
import csv, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
WORK = Path(sys.argv[1])
CLIPS = HERE.parent / "data" / "clips.csv"
NOISE = {"c09": ("c01", 10), "c10": ("c02", 5)}   # clip: (clean clip, voice above noise in dB)

def load(path, *extra):
    raw = subprocess.run(["ffmpeg", "-v", "error", *extra, "-i", str(path), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def level(x, rms=0.06):
    x = x * (rms / np.sqrt(np.mean(x ** 2)))
    return x * min(1, 0.95 / np.abs(x).max())

rows = list(csv.DictReader(CLIPS.open(encoding="utf-8")))
made = {}
for r in rows:
    c = r["clip"]
    if c in NOISE:
        clean, db = made[NOISE[c][0]], NOISE[c][1]
        n = load(WORK / "noise.ogg", "-ss", "300", "-t", str(len(clean) / 16000 + 1))[: len(clean)]
        gain = np.sqrt(np.mean(clean ** 2) / np.mean(n ** 2)) / 10 ** (db / 20)
        x = level(clean + n * gain)
    elif r["source"].startswith("FLEURS"):
        x = level(load(WORK / "fleurs" / (r["source_id"].split("/")[1] + ".wav")))
    elif r["source"].startswith("AMI"):
        x = level(load(WORK / "ami" / f"AMI_{r['source_id']}.wav"))
    else:
        continue
    made[c] = x
    sf.write(HERE / "clips" / f"{c}.flac", x, 16000, subtype="PCM_16")
    r["seconds"] = f"{len(x) / 16000:.1f}"
with CLIPS.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print({k: round(len(v) / 16000, 1) for k, v in made.items()})
