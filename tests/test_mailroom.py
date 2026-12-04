from datetime import date
from pathlib import Path

from mailroom import count_by_group, count_total, first_monday_next_month, is_new

text = Path("data/subscribers.csv").read_text(encoding="utf-8")


def test_total_subscribers_is_24() -> None:
    assert count_total(text) == 24


def test_gift_buyers_count_is_8() -> None:
    assert count_by_group(text).get("gift-buyers") == 8


def test_daily_drinkers_count_is_8() -> None:
    assert count_by_group(text).get("daily-drinkers") == 8


def test_tea_curious_count_is_8() -> None:
    assert count_by_group(text).get("tea-curious") == 8


def test_joined_30_days_before_run_date_is_new() -> None:
    run_date = date.fromisoformat("2026-11-20")
    joined_on = date.fromisoformat("2026-10-21")
    assert is_new(joined_on, run_date)


def test_first_monday_after_2026_11_20_is_2026_12_07() -> None:
    run_date = date.fromisoformat("2026-11-20")
    assert first_monday_next_month(run_date) == date.fromisoformat("2026-12-07")
