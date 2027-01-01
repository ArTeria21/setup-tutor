"""Exercise the optional timer without touching a learner's memory."""

import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from assets import timelog


class StudyTimerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.log = Path(folder.name) / "pace-log.tsv"
        target = patch.object(timelog, "LOG", self.log)
        target.start()
        self.addCleanup(target.stop)

    def call(self, *args, at=0):
        now = datetime(2025, 1, 1, 23, 50, tzinfo=timezone.utc) + timedelta(minutes=at)
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            timelog.main(args, now=now)
        return output.getvalue()

    def test_idle_queries_leave_no_log(self):
        self.call("status")
        self.call("stats", "practice")
        self.assertFalse(self.log.exists())

    def test_excludes_break_across_midnight(self):
        self.call("start", "practice")
        self.call("pause", at=5)
        self.call("status", at=25)
        self.call("resume", at=30)
        self.call("finish", at=40)
        self.assertEqual([e.seconds for e in timelog.read_events()], [0, 300, 300, 900])

    def test_rejected_commands_preserve_running_timer(self):
        self.call("start", "writing")
        original = self.log.read_bytes()
        for args in [("resume",), ("start", "reading"), ("finish", "--minutes", "-5")]:
            with self.subTest(args=args), self.assertRaises(SystemExit):
                self.call(*args, at=3)
        self.assertEqual(self.log.read_bytes(), original)
        self.call("finish", at=7)
        self.assertEqual(timelog.read_events()[-1].seconds, 420)

    def test_stats_use_only_completed_matching_activities(self):
        self.call("start", "reading")
        self.call("cancel", at=2)
        self.call("record", "writing", "90", at=3)
        self.call("start", "reading", at=5)
        self.call("finish", "--minutes", "12", at=60)
        self.call("record", "reading", "20", at=65)
        summary = self.call("stats", "reading", at=70)
        self.assertIn("n=2", summary)
        self.assertIn("16.0 min", summary)
        self.assertIn("20.0 min", summary)

    def test_round_trip_joining_marks_and_mixed_scripts(self):
        label = "\u0645\u0637\u0627\u0644\u0639\u0647\u200c\u06cc \u8aad\u66f8"
        self.call("record", label, "15")
        self.assertEqual(timelog.read_events()[0].activity, label)
        self.assertIn("15.0 min", self.call("stats", label))

    def test_preserves_an_unrelated_log(self):
        self.log.write_bytes(b"other\tformat\n")
        with self.assertRaises(ValueError):
            self.call("start", "reading")
        self.assertEqual(self.log.read_bytes(), b"other\tformat\n")
