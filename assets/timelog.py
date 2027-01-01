"""Track a single study timer in the current project's append-only event log."""

import argparse
import csv
import math
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple
from unicodedata import category

LOG = Path("memory/pace-log.tsv")


class Event(NamedTuple):
    timestamp: str
    action: str
    activity: str
    seconds: int


def read_events():
    if not LOG.exists():
        return []
    with LOG.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        if next(rows, []) != list(Event._fields):
            raise ValueError(f"Unrecognized log format in {LOG}. No data changed.")
        return [
            Event(stamp, action, label, int(seconds))
            for stamp, action, label, seconds in rows
        ]


def summarize(events, activity):
    times = sorted(
        event.seconds / 60
        for event in events
        if event.activity == activity and event.action in {"finish", "record"}
    )
    if not times:
        print(f"{activity} — no completed observations.")
        return
    p80 = times[math.ceil(0.8 * len(times)) - 1]
    print(
        f"{activity} — n={len(times)}, median {statistics.median(times):.1f} min, "
        f"observed P80 {p80:.1f} min."
    )


def main(argv=None, now=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("start", "stats", "record"):
        command = commands.add_parser(action)
        command.add_argument("activity")
        if action == "record":
            command.add_argument("minutes", type=int)
    commands.add_parser("finish").add_argument(
        "--minutes", type=int, help="Override elapsed time"
    )
    for action in ("pause", "resume", "cancel", "status"):
        commands.add_parser(action)
    args = parser.parse_args(argv)
    if not LOG.parent.is_dir():
        parser.error("Run from the study project root containing memory/.")
    if hasattr(args, "activity"):
        args.activity = args.activity.strip()
        # Preserve joining characters used in scripts such as Persian.
        if not args.activity or any(
            category(c) in {"Cc", "Zl", "Zp"} for c in args.activity
        ):
            parser.error("Provide a nonempty activity on one line.")
    minutes = getattr(args, "minutes", None)
    if minutes is not None and minutes <= 0:
        parser.error("Provide a positive number of minutes.")

    events = read_events()
    action = args.action
    if action == "stats":
        return summarize(events, args.activity)

    last = events[-1] if events else None
    running = last and last.action in {"start", "resume"}
    paused = last and last.action == "pause"
    now = now or datetime.now(timezone.utc)
    if running or paused:
        if action in {"start", "record"}:
            parser.error("Finish or cancel the current timer first.")
        if (action == "pause" and paused) or (action == "resume" and running):
            parser.error("The timer is already in that state.")
        activity = last.activity
        seconds = last.seconds
        if running:
            delta = (now - datetime.fromisoformat(last.timestamp)).total_seconds()
            if delta < 0 and action != "cancel" and minutes is None:
                parser.error("Clock moved backwards. Cancel or finish with --minutes.")
            seconds += max(0, int(delta))
        if action == "status":
            print(f"{activity} — {'running' if running else 'paused'}, {seconds} s.")
            return
    elif action == "status":
        print("No active timer.")
        return
    elif action in {"start", "record"}:
        activity, seconds = args.activity, 0
    else:
        parser.error("No active timer.")

    if minutes is not None:
        seconds = minutes * 60
    event = Event(now.isoformat(), action, activity, seconds)
    with LOG.open("a", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        if stream.tell() == 0:
            writer.writerow(Event._fields)
        writer.writerow(event)
    print(f"{activity} — {action}, {seconds} s.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(str(error))
