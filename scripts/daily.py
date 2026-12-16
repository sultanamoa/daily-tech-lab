#!/usr/bin/env python3
"""Daily lab run: execute the test-suite, publish today's technical note and update the activity report."""
import csv
import datetime as dt
import io
import json
import os
import platform
import sys
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
today = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date()   # Asia/Riyadh

# 1) run tests
buf = io.StringIO()
t0 = time.perf_counter()
res = unittest.TextTestRunner(stream=buf, verbosity=0).run(unittest.defaultTestLoader.discover(os.path.join(ROOT, "tests")))
secs = round(time.perf_counter() - t0, 3)
passed = res.testsRun - len(res.failures) - len(res.errors)

# 2) today's note (rotates through data/notes.json)
notes = json.load(open(os.path.join(ROOT, "data", "notes.json"), encoding="utf-8"))
note = notes[today.toordinal() % len(notes)]
ndir = os.path.join(ROOT, "notes", str(today.year))
os.makedirs(ndir, exist_ok=True)
with open(os.path.join(ndir, f"{today:%m-%d}.md"), "w", encoding="utf-8") as f:
    f.write(f"# {today} — {note['topic']}\n\n{note['en']}\n\n<div dir=\"rtl\">\n\n{note['ar']}\n\n</div>\n")

# 3) reports
hist = os.path.join(ROOT, "reports", "history.csv")
rows = []
if os.path.exists(hist):
    rows = [r for r in csv.DictReader(open(hist, encoding="utf-8")) if r["date"] != str(today)]
rows.append({"date": str(today), "tests_run": res.testsRun, "passed": passed, "seconds": secs,
             "python": platform.python_version(), "note_topic": note["topic"]})
with open(hist, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
status = "PASS" if res.wasSuccessful() else "FAIL"
with open(os.path.join(ROOT, "reports", "latest.md"), "w", encoding="utf-8") as f:
    f.write(f"# Latest lab run\n\n| Field | Value |\n|---|---|\n| Date (Riyadh) | {today} |\n| Status | {status} |\n"
            f"| Tests | {passed}/{res.testsRun} passed in {secs}s |\n| Python | {platform.python_version()} |\n"
            f"| Note | [{note['topic']}](../notes/{today.year}/{today:%m-%d}.md) |\n| Runs recorded | {len(rows)} |\n")
print(f"{today} {status} {passed}/{res.testsRun} tests, note: {note['topic']}")
if not res.wasSuccessful():
    print(buf.getvalue()); sys.exit(1)
