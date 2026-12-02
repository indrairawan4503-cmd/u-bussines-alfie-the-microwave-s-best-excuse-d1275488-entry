#!/usr/bin/env python3
"""The Microwave's Best Excuse - variant A: "Spinning IS the job".

The microwave insists the turning plate is the real work and heating
was always someone else's department (deadpan job-description excuse).

Writes the one-line excuse to /output/entry.txt first, then (best effort)
mirrors it to the repo root. Deterministic, no network, no secrets.
"""
import os

ENTRY = "Spinning the plate is my job \u2014 heating the food was never in my contract."

# Gate self-check (make.fun gate: /output/entry.txt must be UTF-8, 1-280 chars,
# not only whitespace, one line). Fail loudly instead of writing a bad entry.
assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
assert ENTRY.strip(), "entry is only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
