#!/usr/bin/env python3
"""Find the cuts in a video and check its rhythm. Needs ffmpeg/ffprobe on PATH, nothing else.

    python cut_rhythm.py cut.mp4
    python cut_rhythm.py cut.mp4 --threshold 0.2 --short-form
    python cut_rhythm.py cut.mp4 --json

Hard cuts come from scene detection; dissolves or fades through a flat colour (black, white, paper)
are found as runs of flat frames. Prints every shot with its length, the cut rate in sliding windows, and flags for the measurable
rhythm checks R1-R3, R5, R7 in references/rhythm-checks.md. Scene detection misses slow dissolves and
can fire on flashes: compare the list with a frame sheet before trusting it.
"""
import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def cuts(path, threshold):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf",
                        f"select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = []
    for m in re.finditer(r"pts_time:\s*([0-9.]+)", r.stderr):
        t = float(m.group(1))
        if not out or t - out[-1] > 0.25:  # merge double hits on one cut
            out.append(t)
    return out


def dips(path, total):
    """Dissolves and fades through a colour (black, white, paper) have no hard cut for scene detection.
    Find them as sharp swings of average brightness: a frame clearly brighter or darker than the
    frames 0.3 s before and after it. Each swing counts as one cut at its extreme."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf",
                        "scale=160:-2,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
                        "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ts, ys, t = [], [], None
    for line in r.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            t = float(m.group(1))
        m = re.search(r"YAVG=([0-9.]+)", line)
        if m and t is not None:
            ts.append(t)
            ys.append(float(m.group(1)))
    if len(ts) < 3:
        return []
    fps = (len(ts) - 1) / max(ts[-1] - ts[0], 0.01)
    k = max(1, round(0.3 * fps))
    out = []
    for i in range(k, len(ys) - k):
        a, b, y = ys[i - k], ys[i + k], ys[i]
        window = ys[i - k:i + k + 1]
        swing = min(abs(y - a), abs(y - b))
        if swing >= 12 and (y == max(window) or y == min(window)) and 0.5 < ts[i] < total - 0.5:
            if not out or ts[i] - out[-1] > 0.6:
                out.append(round(ts[i], 2))
    return out


def main():
    ap = argparse.ArgumentParser(description="Cut list and rhythm flags for a video.")
    ap.add_argument("video")
    ap.add_argument("--threshold", type=float, default=0.3, help="scene-change sensitivity 0-1 (default 0.3)")
    ap.add_argument("--window", type=float, default=10.0, help="window for cut-rate (s)")
    ap.add_argument("--short-form", action="store_true", help="apply the first-2-seconds check (R7)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found on PATH")

    total = duration(a.video)
    c = sorted(cuts(a.video, a.threshold) + [d for d in dips(a.video, total)])
    merged = []
    for x in c:
        if not merged or x - merged[-1] > 0.4:
            merged.append(x)
    c = merged
    bounds = [0.0] + c + [total]
    shots = [{"n": i + 1, "start": round(bounds[i], 2), "end": round(bounds[i + 1], 2),
              "length": round(bounds[i + 1] - bounds[i], 2)} for i in range(len(bounds) - 1)]
    lengths = [s["length"] for s in shots]
    med = statistics.median(lengths) if lengths else 0

    # cut rate per sliding window (cuts per 10 s), stepping half a window
    rates = []
    t = 0.0
    while t < max(total - a.window * 0.5, 0.01):
        n = sum(1 for x in c if t <= x < t + a.window)
        rates.append({"from": round(t, 1), "to": round(min(t + a.window, total), 1), "cuts": n})
        t += a.window / 2

    flags = []
    # R1 constant rate: three or more consecutive windows (>= 30 s with 10 s windows, half-step) within +-20%
    run = 1
    for i in range(1, len(rates)):
        prev, cur = rates[i - 1]["cuts"], rates[i]["cuts"]
        same = prev > 0 and abs(cur - prev) <= max(1, 0.2 * prev)
        run = run + 1 if same else 1
        if run == 5:
            flags.append(f"R1 constant cut rate from {rates[i - 4]['from']}s to {rates[i]['to']}s (~{cur} cuts per {a.window:.0f}s): change the rate somewhere")
    # R2 uniform lengths
    if len(lengths) >= 4 and med > 0:
        near = sum(1 for x in lengths if abs(x - med) <= 0.1 * med)
        if near / len(lengths) >= 0.6:
            flags.append(f"R2 uniform shot lengths: {near} of {len(lengths)} shots within 10% of {med:.2f}s (generated clips at one length?)")
    # R3 quick, quick, hold
    if len(lengths) >= 4:
        holds = [i for i, x in enumerate(lengths) if x >= 2 * med]
        if not holds:
            flags.append(f"R3 no hold: no shot is twice the median ({med:.2f}s). Build, then let one shot land.")
    # R5 separation: any 30 s span with no shot of at least 3 s (a crude 'quiet shot' proxy)
    if total >= 30:
        for s0 in range(0, int(total - 29), 5):
            if not any(sh["length"] >= 3 and sh["start"] < s0 + 30 and sh["end"] > s0 for sh in shots):
                flags.append(f"R5 no quiet shot (>= 3 s) between {s0}s and {s0 + 30}s")
                break
    # R7 short-form opening
    if a.short_form and shots and shots[0]["length"] > 2.5:
        flags.append(f"R7 first shot holds {shots[0]['length']}s: in short form something should change by ~2 s")

    res = {"file": a.video, "duration": round(total, 2), "cuts": len(c), "median_shot": round(med, 2),
           "shots": shots, "rates": rates, "flags": flags}
    if a.json:
        print(json.dumps(res, indent=2))
        return
    print(f"{a.video}: {total:.2f}s, {len(c)} cuts, {len(shots)} shots, median shot {med:.2f}s, "
          f"average {total / max(len(shots), 1):.2f}s")
    for s in shots:
        bar = "#" * max(1, round(s["length"] * 4))
        print(f"  {s['n']:>3}  {s['start']:7.2f}-{s['end']:7.2f}  {s['length']:5.2f}s  {bar}")
    print("cut rate:", "  ".join(f"{r['from']:.0f}-{r['to']:.0f}s:{r['cuts']}" for r in rates))
    print("\nflags:" if flags else "\nflags: none")
    for f in flags:
        print("  - " + f)


if __name__ == "__main__":
    main()
