# Incident Response Investigation Lab

![Focus](https://img.shields.io/badge/Focus-Incident%20Response-173b63) ![Tools](https://img.shields.io/badge/Tools-Python%20%7C%20SHA--256-1e5b9a) ![Status](https://img.shields.io/badge/Status-Learning%20lab-446b8a)

A repeatable first-pass evidence-handling exercise. The script hashes files under `evidence/` and converts a JSONL event set into a chronological CSV timeline. All included evidence is synthetic; it is not an actual incident or a forensic image.

## Objectives

- Preserve file integrity checks with SHA-256 hashes.
- Normalize a small set of timestamped events into a timeline.
- Practice evidence notes, scope control, and limitations in a tabletop scenario.

## Requirements

- Python 3.10 or newer; standard library only
- A working copy of this repository

## Installation and run

```bash
git clone https://github.com/CavidOsmanov/incident-response-investigation.git
cd incident-response-investigation
python3 src/investigate.py --evidence-dir evidence --events data/events.jsonl --output-dir output
```

The script creates `output/sha256-manifest.csv` and `output/timeline.csv`. Treat real evidence as sensitive: work from authorized copies, preserve originals, restrict access, and follow your organization's evidence-handling process.

## Practical implementation

- `evidence/auth.log` is sanitized synthetic data.
- `data/events.jsonl` contains synthetic events with UTC timestamps.
- `src/investigate.py` calculates hashes for files in the evidence directory and emits a sorted event timeline.

The script does not acquire evidence, validate a chain of custody, infer causality, or replace forensic tooling. Preserve source timestamps and document any transformations.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Screenshots

No investigation screenshots are included. Add redacted screenshots from your own tabletop run under `docs/screenshots/`; never publish real user or incident data.

## Results and findings

The included fixture is fictional and only validates tool behavior. No real incident, compromise, or forensic conclusion is claimed. For a real authorized exercise, record scope, evidence IDs, collection method, timestamps/time zone, hashes, observations, alternative explanations, and open questions in `docs/case-notes-template.md`.

## Lessons learned

Record lessons after running the exercise. Suggested topics: evidence preservation, UTC normalization, investigative uncertainty, and the value of documenting both findings and gaps.

## License

MIT. See [LICENSE](LICENSE).
