import sys
from datetime import date, timedelta
from pathlib import Path


def count_by_group(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    lines = text.strip().split("\n")
    header = lines[0]
    for line in lines:
        if line != header:
            group = line.strip().split(",")[3]
            counts[group] = counts.get(group, 0) + 1
    return counts


def count_total(text: str) -> int:
    lines = text.strip().split("\n")
    return len(lines) - 1


def is_new(joined_on: date, run_date: date) -> bool:
    return joined_on + timedelta(days=30) >= run_date


def count_new(text: str, run_date: date) -> int:
    new = 0
    lines = text.strip().split("\n")
    header = lines[0]
    for line in lines:
        if line != header:
            joined_on = date.fromisoformat(line.strip().split(",")[4])
            if is_new(joined_on, run_date):
                new += 1
    return new


def first_monday_next_month(run_date: date) -> date:
    day = run_date + timedelta(days=1)
    while day.day != 1:
        day = day + timedelta(days=1)
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return day


def subject_is_valid(issue: str) -> bool:
    first_line = issue.split("\n")[0].strip()
    if not first_line.startswith("Subject:"):
        return False
    subject = first_line.removeprefix("Subject:").strip()
    return subject != "" and len(subject) <= 50


def main() -> None:
    text = Path("data/subscribers.csv").read_text(encoding="utf-8")
    print("Total subscribers:", count_total(text))
    counts = count_by_group(text)
    for group in sorted(counts):
        print(group + ":", counts[group])

    run_date = date.fromisoformat(sys.argv[1])
    print("Run date:", run_date)
    print("New in the last 30 days:", count_new(text, run_date))
    print("Next send date:", first_monday_next_month(run_date))
