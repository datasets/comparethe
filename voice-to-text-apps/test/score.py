"""Score everything in raw/ and write data/results.csv and data/summary.csv. Standard library only.

wer    word error rate, %: capitals, punctuation and "um/uh" ignored; numbers may be words or digits
       (clips.csv, also_accept). Where a clip has exact_words as well as wanted_text, the closer one counts,
       so nobody loses marks for tidying a stumble or for writing it down.
fixes  changes needed to turn the text into wanted_text, per 100 words: words (with their capitals),
       punctuation marks, "um"s and repeats each count as one.
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
FILLERS = {"um", "uh", "er", "erm", "mm", "hmm", "uhm", "ah"}
NOT_TESTED = ["Spokenly Free", "Wispr Flow", "Apple Dictation", "Superwhisper Free"]

def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]

def same_forms(text, accept):
    text = text.replace("’", "'").replace("‘", "'")
    for pair in filter(None, accept.split(";")):
        want, others = pair.split("=", 1)
        for o in sorted(others.split("|"), key=len, reverse=True):
            text = re.sub(r"(?<![\w$.])" + re.escape(o) + r"(?!\w)", lambda m: want, text, flags=re.I)
    return text

WORD = r"\$?\d+(?:[.,:]\d+)*\w*|[^\W_]+(?:['.][^\W_]+)*"
def words(text):
    return [w.lower().replace(",", "") for w in re.findall(WORD, text) if w.lower() not in FILLERS]
def marks(text):
    return re.findall(WORD + r"|[.,?!;:]", text)

def main():
    clips = {r["clip"]: r for r in csv.DictReader((DATA / "clips.csv").open(encoding="utf-8"))}
    out = []
    for f in sorted((HERE / "raw").glob("*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            c = clips[r["clip"]]; text = same_forms(r["text"], c["also_accept"])
            refs = [words(same_forms(t, c["also_accept"])) for t in (c["wanted_text"], c["exact_words"]) if t]
            errors, n = min((distance(words(text), ref), len(ref)) for ref in refs)
            want = same_forms(c["wanted_text"], c["also_accept"])
            out.append({**{k: r[k] for k in ("system", "kind", "setup", "clip")}, "group": c["group"],
                        "words": n, "word_errors": errors, "wanted_words": len(words(want)),
                        "fixes": distance(marks(text), marks(want)),
                        "seconds_to_text": r["seconds_to_text"], "date": r["date"], "text": r["text"]})
    write(DATA / "results.csv", out)
    summary = []
    for s in dict.fromkeys(r["system"] for r in out):
        for g in ["all clips"] + list(dict.fromkeys(c["group"] for c in clips.values())):
            rs = [r for r in out if r["system"] == s and
                  (r["group"] == g or g == "all clips" and r["group"] != "read aloud")]
            if not rs: continue
            t = sorted(float(r["seconds_to_text"]) for r in rs if r["seconds_to_text"] != "")
            summary.append({"system": s, "kind": rs[0]["kind"], "group": g, "status": "tested", "clips": len(rs),
                "wer": round(100 * sum(r["word_errors"] for r in rs) / sum(r["words"] for r in rs), 1),
                "fixes_per_100_words": round(100 * sum(r["fixes"] for r in rs) / sum(r["wanted_words"] for r in rs), 1),
                "median_seconds_to_text": round((t[(len(t) - 1) // 2] + t[len(t) // 2]) / 2, 2) if t else ""})
    done = {r["system"] for r in out}
    for s in NOT_TESTED:
        if s not in done:
            summary.append({"system": s, "kind": "app", "group": "all clips", "status": "not tested yet", "clips": 0,
                            "wer": "", "fixes_per_100_words": "", "median_seconds_to_text": ""})
    write(DATA / "summary.csv", summary)
    for r in summary:
        if r["group"] == "all clips": print(r)

def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    # the scorer checks itself before it scores anything
    assert distance("a b c".split(), "a x c d".split()) == 2
    assert words("Um, the 30,000 deer.") == ["the", "30000", "deer"]
    assert same_forms("the 2.4GHz and thirty thousand", "2.4 GHz=2.4GHz;30,000=thirty thousand") == "the 2.4 GHz and 30,000"
    assert marks("Hi, Bob.") == ["Hi", ",", "Bob", "."]
    main()
