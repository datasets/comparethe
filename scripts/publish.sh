#!/usr/bin/env bash
# Register each folder in items.csv as an item in the DataHub "compare" publication,
# synced from this GitHub repo. Safe to re-run. Usage: scripts/publish.sh [slug ...]
set -euo pipefail
cd "$(dirname "$0")/.."
python3 - "$@" <<'PY'
import csv, subprocess, sys
want = set(sys.argv[1:])
for row in csv.DictReader(open("items.csv")):
    if want and row["slug"] not in want:
        continue
    cmd = ["dh", "publish", "--github", "datasets/comparethe", "--branch", "main",
           "--subdir", row["slug"], "-p", "compare", "-n", row["slug"],
           "-t", row["title"], "-d", row["description"]]
    print("publishing", row["slug"], flush=True)
    subprocess.run(cmd, check=True)
PY
