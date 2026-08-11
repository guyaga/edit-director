#!/usr/bin/env python3
"""Silence and level gate. Run before anybody sees the cut.

Timed audio filters run against the SOURCE timeline, not the piece you cut out of it, so a
clip taken from later than a fade's start can come out completely silent. A music bed hides
it perfectly. This catches that, plus dead segments and clipping.

    python gate_audio.py cut.mp4
    python gate_audio.py clips/*.mp4 --window 5
    python gate_audio.py cut.mp4 --json
"""
import argparse
import glob
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SILENT_DB = -60.0        # below this mean level, a segment is effectively silent
QUIET_DB = -45.0         # suspicious, worth a human listening
CLIP_MARGIN_DB = -0.5    # peaks above this are clipping risk


def ffprobe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def has_audio(path: Path) -> bool:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=index", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    return bool(r.stdout.strip())


def volumedetect(path: Path, start: float | None = None, dur: float | None = None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(path)]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-af", "volumedetect", "-vn", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    err = r.stderr
    mean = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?) dB", err)
    peak = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?) dB", err)
    return (float(mean.group(1)) if mean else None,
            float(peak.group(1)) if peak else None)


def check(path: Path, window: float):
    result = {"file": str(path), "issues": [], "segments": []}

    if not has_audio(path):
        result["issues"].append("NO AUDIO STREAM")
        return result

    dur = ffprobe_duration(path)
    result["duration"] = round(dur, 2)
    mean, peak = volumedetect(path)
    result["mean_db"], result["peak_db"] = mean, peak

    if mean is None:
        result["issues"].append("could not measure audio")
        return result
    if mean < SILENT_DB:
        result["issues"].append(f"WHOLE FILE EFFECTIVELY SILENT (mean {mean} dB)")
    elif mean < QUIET_DB:
        result["issues"].append(f"very quiet overall (mean {mean} dB)")
    if peak is not None and peak > CLIP_MARGIN_DB:
        result["issues"].append(f"clipping risk (peak {peak} dB)")

    # walk the file so one dead stretch inside a good file is still caught
    t = 0.0
    while t < dur:
        seg = min(window, dur - t)
        if seg < 0.5:
            break
        m, _ = volumedetect(path, t, seg)
        if m is not None:
            result["segments"].append({"at": round(t, 2), "mean_db": m})
            if m < SILENT_DB:
                result["issues"].append(
                    f"silent stretch at {int(t // 60):02d}:{t % 60:05.2f} "
                    f"({seg:.1f}s, {m} dB)")
        t += seg
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Silence and level gate for a cut.")
    ap.add_argument("files", nargs="+", help="video or audio files (globs ok)")
    ap.add_argument("--window", type=float, default=5.0,
                    help="segment size in seconds (default 5)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"{tool} not found on PATH", file=sys.stderr)
            return 2

    paths = []
    for f in a.files:
        paths.extend(Path(p) for p in glob.glob(f))
    if not paths:
        print("no files matched", file=sys.stderr)
        return 2

    results = [check(p, a.window) for p in paths]

    if a.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            name = Path(r["file"]).name
            if r["issues"]:
                print(f"\nFAIL  {name}")
                for i in r["issues"]:
                    print(f"      - {i}")
            else:
                print(f"PASS  {name}  mean {r.get('mean_db')} dB  "
                      f"peak {r.get('peak_db')} dB")

    failed = sum(1 for r in results if r["issues"])
    if failed and not a.json:
        print(f"\n{failed} of {len(results)} file(s) need attention before delivery.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
