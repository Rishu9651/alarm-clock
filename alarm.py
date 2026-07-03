#!/usr/bin/env python3
"""Simple CLI alarm clock."""

import argparse
import sys
import time
from datetime import datetime

from alarm_manager import AlarmManager


def beep():
    print("\a", end="", flush=True)
    try:
        import winsound
        winsound.Beep(1000, 500)
    except ImportError:
        pass


def ring(alarm):
    name = f" — {alarm.label}" if alarm.label else ""
    print(f"\n*** ALARM! {alarm.time}{name} ***\n")
    for _ in range(3):
        beep()
        time.sleep(0.3)


def main():
    parser = argparse.ArgumentParser(description="Simple alarm clock")
    sub = parser.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add", help="Add alarm")
    add_p.add_argument("time", help="Time like 07:30")
    add_p.add_argument("-l", "--label", default="", help="Optional name")

    sub.add_parser("list", help="Show all alarms")

    sub.add_parser("due", help="Show alarms due right now")

    del_p = sub.add_parser("delete", help="Delete alarm")
    del_p.add_argument("id", help="Alarm id from list")

    sub.add_parser("run", help="Start alarm clock")

    args = parser.parse_args()
    manager = AlarmManager()

    if args.cmd == "add":
        alarm_time = AlarmManager.parse_time(args.time)
        alarm = manager.add(alarm_time, label=args.label)
        print(f"Added: {alarm}")

    elif args.cmd == "list":
        if not manager.alarms:
            print("No alarms.")
        else:
            for alarm in sorted(manager.alarms, key=lambda a: a.time):
                print(alarm)

    elif args.cmd == "due":
        due = manager.due_now()
        if not due:
            now = datetime.now().strftime("%H:%M")
            print(f"No alarms due at {now}.")
        else:
            for alarm in due:
                print(alarm)

    elif args.cmd == "delete":
        if manager.delete(args.id):
            print(f"Deleted {args.id}")
        else:
            print(f"Not found: {args.id}", file=sys.stderr)
            sys.exit(1)

    elif args.cmd == "run":
        active = [a for a in manager.alarms if a.enabled]
        if not active:
            print("No alarms. First run: py alarm.py add 07:30")
            return

        print("Running... Press Ctrl+C to stop.")
        for alarm in active:
            print(f"  {alarm}")

        last_minute = ""
        try:
            while True:
                now = datetime.now()
                minute = now.strftime("%H:%M")
                if minute != last_minute:
                    for alarm in manager.due_now(now):
                        ring(alarm)
                    last_minute = minute
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
