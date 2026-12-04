from datetime import date
from pathlib import Path

from mailroom import count_by_group, count_total, first_monday_next_month, is_new

text = Path("data/subscribers.csv").read_text(encoding="utf-8")
counts = count_by_group(text)

assert count_total(text) == 24, "total should be 24"
assert counts.get("gift-buyers") == 8, "gift-buyers should be 8"
assert counts.get("daily-drinkers") == 8, "daily-drinkers should be 8"
assert counts.get("tea-curious") == 8, "tea-curious should be 8"

# Step 2: predictions for run date 2026-11-20
run_date = date.fromisoformat("2026-11-20")
joined_on = date.fromisoformat("2026-10-21")
assert is_new(joined_on, run_date), "joined 2026-10-21 should be new on 2026-11-20"
first_monday = date.fromisoformat("2026-12-07")
assert first_monday_next_month(run_date) == first_monday, "should be 2026-12-07"

print("All checks passed.")
