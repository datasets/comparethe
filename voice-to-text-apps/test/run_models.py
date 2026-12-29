"""Run open speech models on the clips, straight from the files. These are the MODELS' results,
not those of any app that uses them.

usage: run_models.py MODELDIR [name ...]     pip install sherpa-onnx pywhispercpp soundfile numpy
MODELDIR holds the downloads listed in README.md. Writes raw/model-<name>.csv.
Each clip is run three times after a warm-up; the middle time is kept.
"""
import csv, datetime, statistics, sys, time
from pathlib import Path
import soundfile as sf

HERE = Path(__file__).resolve().parent
MODELS = Path(sys.argv[1])

def parakeet(folder):
    import sherpa_onnx
    d = MODELS / folder
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=str(d / "encoder.int8.onnx"), decoder=str(d / "decoder.int8.onnx"),
        joiner=str(d / "joiner.int8.onnx"), tokens=str(d / "tokens.txt"),
        model_type="nemo_transducer", num_threads=4)
    def run(x):
        s = rec.create_stream(); s.accept_waveform(16000, x); rec.decode_stream(s)
        return s.result.text.strip()
    return run

def whisper(file):
    from pywhispercpp.model import Model
    m = Model(str(MODELS / file), n_threads=4, language="en", print_progress=False, print_realtime=False)
    return lambda x: " ".join(s.text.strip() for s in m.transcribe(x)).strip()

SYSTEMS = {
    "parakeet-v3": lambda: parakeet("sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"),
    "whisper-large-v3-turbo": lambda: whisper("large-v3-turbo-q5.bin"),
    "whisper-small-en": lambda: whisper("small.en.bin"),
}
for name in sys.argv[2:] or SYSTEMS:
    run = SYSTEMS[name]()
    clips = sorted((HERE / "clips").glob("*.flac"))
    run(sf.read(clips[0], dtype="float32")[0])
    rows = []
    for p in clips:
        x = sf.read(p, dtype="float32")[0]; times = []
        for _ in range(3):
            t = time.perf_counter(); text = run(x); times.append(time.perf_counter() - t)
        rows.append([name, "model", "file", p.stem, text, f"{statistics.median(times):.2f}", datetime.date.today()])
        print(name, p.stem, rows[-1][5], text, flush=True)
    with open(HERE / "raw" / f"model-{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("system,kind,setup,clip,text,seconds_to_text,date".split(",")); w.writerows(rows)
