#!/usr/bin/env python3
"""
Weekly auto-run scheduler.
Runs the script agent every Sunday at 09:00 AM.

Usage:
  python scheduler.py              # run weekly on Sunday 09:00
  python scheduler.py --day friday --time 08:00  # custom day/time
  python scheduler.py --now        # run immediately (for testing)
"""

import argparse
import subprocess
import sys
from datetime import datetime

import schedule
import time


def run_agent(script_type: str = "both", count: int = 2):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    print(f"\n⏰ [{ts}] Running Arabic Script Agent...")
    result = subprocess.run(
        [sys.executable, "main.py", "--type", script_type, "--count", str(count)],
    )
    if result.returncode == 0:
        print("✅ Done")
    else:
        print("❌ Failed — check output above")


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--day", default="sunday",
                   choices=["monday","tuesday","wednesday","thursday","friday","saturday","sunday"])
    p.add_argument("--time", default="09:00", help="HH:MM (24h)")
    p.add_argument("--type", default="both", choices=["short", "long", "both"])
    p.add_argument("--count", type=int, default=2)
    p.add_argument("--now", action="store_true", help="Run immediately and exit")
    return p.parse_args()


def main():
    args = parse_args()

    if args.now:
        run_agent(args.type, args.count)
        return

    scheduler_fn = getattr(schedule.every(), args.day)
    scheduler_fn.at(args.time).do(run_agent, script_type=args.type, count=args.count)

    print(f"📅 Scheduler active — runs every {args.day.capitalize()} at {args.time}")
    print("Press Ctrl+C to stop\n")

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    main()
