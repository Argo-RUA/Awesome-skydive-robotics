import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timedelta

from scripts.patrol import CN, STATES, plan, record, stamp


class PatrolTests(unittest.TestCase):
    def test_failed_scans_keep_gap_and_alert_once(self):
        now = datetime(2026, 12, 16, 12, tzinfo=CN)
        old = now - timedelta(days=2)
        for state in set(STATES) - {"ok"}:
            data = {}
            record(data, "x", "ok", old, now)
            self.assertTrue(record(data, "x", state, old + timedelta(hours=1), now)["notify"])
            self.assertFalse(record(data, "x", state, old + timedelta(hours=2), now)["notify"])
            record(data, "rednote", "ok", now, now)
            rows = plan(data, now)["sources"]
            self.assertEqual(rows["x"]["since"], (old - timedelta(hours=2)).isoformat())
            self.assertEqual(rows["rednote"]["since"], (now - timedelta(hours=2)).isoformat())
            self.assertTrue(record(data, "x", "ok", now, now)["notify"])
            self.assertEqual(plan(data, now)["sources"]["x"]["since"], rows["rednote"]["since"])

    def test_first_failure_and_stale_results(self):
        now = datetime(2026, 12, 16, 12, tzinfo=CN)
        data = {}
        record(data, "github", "network", now, now)
        self.assertNotIn("last_discovery", data["github"])
        later = plan(data, now + timedelta(days=1))
        self.assertEqual(later["sources"]["github"]["since"], (now - timedelta(hours=2)).isoformat())
        for bad in (now, now - timedelta(hours=1), now + timedelta(hours=1), now.replace(tzinfo=None)):
            with self.assertRaises(ValueError):
                record(data, "github", "ok", bad, now)

    def test_stamp_requires_full_coverage_and_monotonic_time(self):
        now = datetime(2026, 12, 16, 13, tzinfo=CN)
        ok = dict(x="ok", rednote="ok", github="ok")
        with TemporaryDirectory() as root:
            path = Path(root) / "last-check.json"
            self.assertEqual(stamp(now, ok, now, path), {"last_check": now.isoformat()})
            before = path.read_bytes()
            for states in (dict(x="ok"), dict(ok, x="offline"), dict(ok, rednote="login"),
                           dict(ok, github="partial")):
                with self.assertRaises(ValueError):
                    stamp(now, states, now, path)
            for wrong in (now + timedelta(hours=1), now - timedelta(hours=1), now.replace(tzinfo=None)):
                with self.assertRaises(ValueError):
                    stamp(wrong, ok, now, path)
            self.assertEqual(before, path.read_bytes())
