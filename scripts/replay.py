"""Copy lab events to a fresh directory with adjusted timestamps. No network I/O."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from generate import DAY, PROFILES, timestamp

ROOT = Path(__file__).resolve().parents[1]
UTC = timezone.utc


def window(value):
    try:
        hour, minute = map(int, value.split(":"))
        if not (0 <= hour < 24 and 0 <= minute < 60 and minute % 5 == 0):
            raise ValueError
        return DAY.replace(hour=hour, minute=minute)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use HH:MM UTC at a five-minute boundary") from exc


def replay(output, start=None, now=None):
    now = now or datetime.now(UTC)
    boundary = now.replace(minute=now.minute // 5 * 5, second=0, microsecond=0)
    anchor = boundary - timedelta(minutes=5) if start else boundary.replace(hour=0, minute=0) - timedelta(days=1)
    output.mkdir(parents=True, exist_ok=False)
    total = 0
    for key in [*PROFILES, "windows", "firewall"]:
        source = ROOT / "data" / f"{key}_logs.json"
        with source.open(encoding="utf-8-sig") as src, (output / source.name).open("x", encoding="utf8") as out:
            for line in src:
                event = json.loads(line)
                t = datetime.fromisoformat(event["ts"].replace("Z", "+00:00"))
                if start and not start <= t < start + timedelta(minutes=5):
                    continue
                event["ts"] = timestamp(anchor + (t - (start or DAY)))
                out.write(json.dumps(event, separators=(",", ":")) + "\n")
                total += 1
    return total, anchor


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--window", type=window, help="One original UTC bucket, for example 13:20")
    opts = parser.parse_args()
    try:
        count, origin = replay(opts.output, opts.window)
    except FileExistsError:
        parser.error("Output already exists. Choose a new folder.")
    print(count, "records from", timestamp(origin))
    if opts.window:
        print("Next scheduled check at", timestamp(origin + timedelta(minutes=10)))
