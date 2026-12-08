"""Run with Python 3: python analysis/verify.py path/to/hr_events.csv"""
import csv
import sys
from collections import Counter
from datetime import datetime

with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
    events = list(csv.DictReader(source))

def event_date(row):
    return datetime.strptime(row["EventDate"], "%d-%m-%y").date()

flows = [row for row in events if row["EventType"] in {"Hire", "Exit"}]
annual = Counter(row["EventType"] for row in flows if event_date(row).year == 2024)
monthly = Counter(row["EventType"] for row in flows if event_date(row).strftime("%Y-%m") == "2024-12")
opening = sum(1 if row["EventType"] == "Hire" else -1 for row in flows if event_date(row).year < 2024)
exits = [row for row in flows if row["EventType"] == "Exit"]
regretted = [row for row in exits if row["ExitType"] == "Voluntary" and row["PerformanceRating"] == "Exceeds Expectations"]
reasons = Counter(row["ExitReason"] for row in regretted)
print(f"2024: {opening} opening + {annual['Hire']} hires - {annual['Exit']} exits = {opening + annual['Hire'] - annual['Exit']} closing")
print(f"December 2024: {monthly['Hire']} hires and {monthly['Exit']} exits")
print(f"Regretted exits: {len(regretted)} of {len(exits)} ({len(regretted) / len(exits):.2%})")
print("Reasons among regretted exits:", reasons.most_common())
