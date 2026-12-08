#!/usr/bin/env python3
"""Blood Pressure Tracker - log BP readings and spot trends.

Store systolic/diastolic readings (plus optional pulse) in a JSON log,
then view averages, your latest reading, and its category based on
the AHA/ACC blood pressure categories.

Categories (AHA/ACC): Normal <120/<80, Elevated 120-129/<80,
Stage 1: 130-139 or 80-89, Stage 2: >=140 or >=90,
Hypertensive crisis: >180 and/or >120 (seek care immediately).

This is a personal log, not medical advice. See a doctor for diagnosis.

Usage:
    python3 blood_pressure_tracker.py --add 118 76 --pulse 68
    python3 blood_pressure_tracker.py --list
    python3 blood_pressure_tracker.py --stats
    python3 blood_pressure_tracker.py --stats --data my_bp.json
"""

import argparse
import json
import os
import sys
from datetime import date

DEFAULT_DATA = os.path.expanduser("~/.blood-pressure-log.json")


def load(data_path):
    if not os.path.exists(data_path):
        return []
    with open(data_path, encoding="utf-8") as fh:
        return json.load(fh)


def save(data_path, entries):
    with open(data_path, "w", encoding="utf-8") as fh:
        json.dump(entries, fh, indent=2)


def category(systolic, diastolic):
    """AHA/ACC blood pressure category for one reading."""
    if systolic > 180 or diastolic > 120:
        return "Hypertensive crisis - seek medical care immediately"
    if systolic >= 140 or diastolic >= 90:
        return "Stage 2 hypertension"
    if systolic >= 130 or diastolic >= 80:
        return "Stage 1 hypertension"
    if systolic >= 120:
        return "Elevated"
    return "Normal"


def validate(systolic, diastolic, pulse=None):
    if not (50 <= systolic <= 260):
        raise ValueError("Systolic should be between 50 and 260")
    if not (30 <= diastolic <= 160):
        raise ValueError("Diastolic should be between 30 and 160")
    if diastolic >= systolic:
        raise ValueError("Diastolic must be lower than systolic")
    if pulse is not None and not (30 <= pulse <= 220):
        raise ValueError("Pulse should be between 30 and 220")


def add_reading(data_path, systolic, diastolic, pulse=None, when=None):
    validate(systolic, diastolic, pulse)
    entries = load(data_path)
    entry = {"date": when or date.today().isoformat(),
             "systolic": systolic, "diastolic": diastolic}
    if pulse is not None:
        entry["pulse"] = pulse
    entry["category"] = category(systolic, diastolic)
    entries.append(entry)
    save(data_path, entries)
    print(f"Logged {systolic}/{diastolic}"
          + (f" (pulse {pulse})" if pulse else "")
          + f" on {entry['date']} - {entry['category']}")


def show_list(entries):
    if not entries:
        print("No readings logged yet.")
        return
    print(f"{'Date':<12} {'Reading':<10} {'Pulse':<6} Category")
    print("-" * 60)
    for e in entries:
        pulse = str(e.get("pulse", "-"))
        print(f"{e['date']:<12} {e['systolic']}/{e['diastolic']:<7} "
              f"{pulse:<6} {e['category']}")


def show_stats(entries):
    if not entries:
        print("No readings logged yet - add one with --add SYS DIA")
        return
    sys_values = [e["systolic"] for e in entries]
    dia_values = [e["diastolic"] for e in entries]
    avg_sys = sum(sys_values) / len(sys_values)
    avg_dia = sum(dia_values) / len(dia_values)
    latest = entries[-1]
    print(f"Readings logged: {len(entries)}")
    print(f"Latest: {latest['systolic']}/{latest['diastolic']} "
          f"on {latest['date']} - {latest['category']}")
    print(f"Average: {avg_sys:.0f}/{avg_dia:.0f} "
          f"- {category(round(avg_sys), round(avg_dia))}")
    print(f"Highest: {max(sys_values)}/{max(dia_values)}   "
          f"Lowest: {min(sys_values)}/{min(dia_values)}")
    pulses = [e["pulse"] for e in entries if "pulse" in e]
    if pulses:
        print(f"Average pulse: {sum(pulses) / len(pulses):.0f} bpm")


def main():
    parser = argparse.ArgumentParser(
        description="Log and review blood pressure readings.")
    parser.add_argument("--add", nargs=2, type=int, metavar=("SYS", "DIA"),
                        help="Add a reading, e.g. --add 118 76")
    parser.add_argument("--pulse", type=int, help="Pulse (bpm) for --add")
    parser.add_argument("--date", help="Date for --add (YYYY-MM-DD)")
    parser.add_argument("--list", action="store_true", help="List all readings")
    parser.add_argument("--stats", action="store_true",
                        help="Show averages and latest reading")
    parser.add_argument("--data", default=DEFAULT_DATA,
                        help="JSON log file to use")
    args = parser.parse_args()

    if args.add:
        try:
            add_reading(args.data, args.add[0], args.add[1],
                        args.pulse, args.date)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            sys.exit(1)
        return

    entries = load(args.data)
    if args.list:
        show_list(entries)
    elif args.stats:
        show_stats(entries)
    else:
        # Default: show the summary (stats) so a plain run is useful.
        show_stats(entries)


if __name__ == "__main__":
    main()
