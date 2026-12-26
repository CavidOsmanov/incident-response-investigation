import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from investigate import load_events, sha256_file, write_manifest, write_timeline


class InvestigateTests(unittest.TestCase):
    def test_hash_is_sha256_of_file_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "evidence.bin"
            path.write_bytes(b"lab evidence")
            self.assertEqual(sha256_file(path), hashlib.sha256(b"lab evidence").hexdigest())

    def test_timeline_sorts_events_and_writes_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            evidence = root / "evidence"
            evidence.mkdir()
            (evidence / "note.txt").write_text("synthetic", encoding="utf-8")
            event_file = root / "events.jsonl"
            event_file.write_text(
                '{"timestamp":"2026-01-02T00:00:00Z","event":"later"}\n'
                '{"timestamp":"2026-01-01T00:00:00Z","event":"earlier"}\n',
                encoding="utf-8",
            )
            self.assertEqual([event[1]["event"] for event in load_events(event_file)], ["earlier", "later"])
            manifest = root / "out" / "manifest.csv"
            timeline = root / "out" / "timeline.csv"
            write_manifest(evidence, manifest)
            self.assertEqual(write_timeline(event_file, timeline), 2)
            self.assertIn("sha256", manifest.read_text(encoding="utf-8"))
            self.assertLess(timeline.read_text(encoding="utf-8").index("earlier"), timeline.read_text(encoding="utf-8").index("later"))


if __name__ == "__main__":
    unittest.main()
