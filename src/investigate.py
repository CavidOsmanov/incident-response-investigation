#!/usr/bin/env python3
"""Hash evidence files and build a chronological CSV timeline from JSONL events."""

import argparse
import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_events(path):
    events = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
                timestamp = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
                if timestamp.tzinfo is None:
                    raise ValueError("timestamp must include a timezone")
                events.append((timestamp, event))
            except (json.JSONDecodeError, KeyError, ValueError) as error:
                raise ValueError(f"invalid event on line {line_number}: {error}") from error
    return sorted(events, key=lambda item: item[0])


def write_manifest(evidence_dir, output_path):
    files = sorted(path for path in evidence_dir.rglob("*") if path.is_file())
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["relative_path", "sha256", "size_bytes"])
        for path in files:
            writer.writerow([path.relative_to(evidence_dir), sha256_file(path), path.stat().st_size])


def write_timeline(events_path, output_path):
    events = load_events(events_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["timestamp", "source", "event", "notes"])
        writer.writeheader()
        for timestamp, event in events:
            writer.writerow({
                "timestamp": timestamp.isoformat(),
                "source": event.get("source", ""),
                "event": event.get("event", ""),
                "notes": event.get("notes", ""),
            })
    return len(events)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-dir", type=Path, required=True)
    parser.add_argument("--events", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    args = parser.parse_args()
    if not args.evidence_dir.is_dir():
        parser.error(f"not a directory: {args.evidence_dir}")
    if not args.events.is_file():
        parser.error(f"not a readable file: {args.events}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest = args.output_dir / "sha256-manifest.csv"
    timeline = args.output_dir / "timeline.csv"
    write_manifest(args.evidence_dir, manifest)
    count = write_timeline(args.events, timeline)
    print(f"Hashed evidence files into {manifest}")
    print(f"Wrote {count} events into {timeline}")


if __name__ == "__main__":
    main()
