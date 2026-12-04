"""Join a capture that was printed in two halves and save it to data/raw/<date>.json.

The built-in browser tool cuts output at about 50K characters, so the capture is printed as
  <<C0>>first 40,000 chars<<E0>>   and then, in a second call,   <<C1>>the rest<<E1>>
This script finds both halves in the session transcript, joins them, checks the length and
that every ticker was updated on <date> (New York time), and saves the file.

Usage (from the term-structure folder):
  python3 capture/join_halves.py <capturedAt prefix, e.g. 2026-12-03T21:2> <date YYYY-MM-DD> <LEN> [transcript.jsonl]
The transcript defaults to the newest .jsonl under ~/.claude/projects.
"""
import datetime as dt
import glob
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

stamp, date, total = sys.argv[1], sys.argv[2], int(sys.argv[3])
tr = sys.argv[4] if len(sys.argv) > 4 else max(
    glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True), key=os.path.getmtime)

parts = {"0": [], "1": []}


def walk(x):
    if isinstance(x, str):
        for k in parts:
            parts[k] += re.findall(r"<<C" + k + r">>(.*?)<<E" + k + r">>", x, re.S)
    elif isinstance(x, dict):
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)


for line in open(tr):
    if "<<C0>>" in line or "<<C1>>" in line:
        walk(json.loads(line))

heads = [p for p in parts["0"] if p.startswith('{"capturedAt":"' + stamp)]
assert heads, f"no first half starting with capturedAt {stamp} in {tr}"
c0 = heads[-1]
s = next((c0 + c1 for c1 in reversed(parts["1"]) if len(c0) + len(c1) == total), None)
assert s, f"no second half makes LEN={total} (first half {len(c0)}, seconds {[len(p) for p in parts['1']]})"

d = json.loads(s)
ny = lambda t: dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York"))
print({k: (ny(v["updated"]).strftime("%m-%d %H:%M"), v.get("posDate"), v["spot"]) for k, v in d["tickers"].items()})
assert {str(ny(v["updated"]).date()) for v in d["tickers"].values()} == {date}, "stale: not every ticker updated on " + date
os.makedirs("data/raw", exist_ok=True)
json.dump(d, open(f"data/raw/{date}.json", "w"), separators=(",", ":"))
print("saved data/raw/" + date + ".json")
