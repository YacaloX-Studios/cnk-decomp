#!/usr/bin/env python
"""Merge candidate bins from several compiler flag sets, preferring EXACT.

`recompile_match.py` clears its candidate directory on every run, so an
optimization-level sweep (-O2 / -O1 / -O0) leaves only the last set.  This
tool takes any number of candidate directories and builds one merged
directory:

  - for each baseline address, the first candidate whose size **and** sha256
    match the frozen baseline wins (EXACT);
  - if no candidate is exact, the first available bin is kept so the merged
    directory is still complete for inspection and diffing.

Usage:
    python tools/merge_match_candidates.py --out-dir build/match/candidate-best \
        build/match/candidate-O2 build/match/candidate-O1 build/match/candidate-O0

The merged directory can be fed directly to tools/decomp_progress.py.
"""
import argparse
import csv
import hashlib
import io
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE = os.path.join(ROOT, "src", "decomp", "analysis", "match_baseline.csv")


def sha256(path):
    h = hashlib.sha256()
    with io.open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--baseline", default=BASELINE)
    ap.add_argument("candidates", nargs="+",
                    help="candidate dirs, highest-priority first")
    args = ap.parse_args()

    with io.open(args.baseline, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    os.makedirs(args.out_dir, exist_ok=True)
    for f in os.listdir(args.out_dir):
        if f.endswith(".bin"):
            os.remove(os.path.join(args.out_dir, f))
    exact_per_dir = {d: 0 for d in args.candidates}
    kept_exact = 0
    kept_any = 0

    for r in rows:
        addr = r["address"]
        want = int(r["size"])
        want_hash = r["sha256"]
        first_any = None
        exact = None

        for d in args.candidates:
            p = os.path.join(d, addr + ".bin")
            if not os.path.exists(p):
                continue
            if first_any is None:
                first_any = p
            if os.path.getsize(p) == want and sha256(p) == want_hash:
                exact_per_dir[d] += 1
                if exact is None:
                    exact = p

        chosen = exact or first_any
        if chosen is None:
            continue
        shutil.copyfile(chosen, os.path.join(args.out_dir, addr + ".bin"))
        kept_any += 1
        if exact is not None:
            kept_exact += 1

    print("merged %d bins (%d EXACT) into %s"
          % (kept_any, kept_exact, args.out_dir))
    for d in args.candidates:
        print("  %-40s %d EXACT bin(s)" % (d, exact_per_dir[d]))
    if kept_exact == 0:
        print("NOTE: no byte-exact candidate yet; the merged dir keeps the "
              "highest-priority bins for inspection.")


if __name__ == "__main__":
    main()
