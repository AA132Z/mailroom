from pathlib import Path

from mailroom import count_by_group, count_total

text = Path("data/subscribers.csv").read_text(encoding="utf-8")
counts = count_by_group(text)

assert count_total(text) == 24, "total should be 24"
assert counts.get("gift-buyers") == 8, "gift-buyers should be 8"
assert counts.get("daily-drinkers") == 8, "daily-drinkers should be 8"
assert counts.get("tea-curious") == 8, "tea-curious should be 8"

print("All checks passed.")
