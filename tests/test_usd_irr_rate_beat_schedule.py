"""USD/IRR Celery Beat schedule (single daily scrape)."""

from __future__ import annotations

from tests.test_zero_price_three_daily_beat import _load_beat_schedule


def test_usd_scrape_single_slot_0830_utc() -> None:
    schedule = _load_beat_schedule(
        {
            "USD_IRR_RATE_BEAT_ENABLED": "1",
            "ZERO_PRICE_BENCHMARK_BEAT_ENABLED": "0",
        }
    )
    entry = schedule["usd-irr-rate-daily"]
    assert entry["hour"] == [8]
    assert entry["minute"] == [30]
    assert len(entry["hour"]) == 1


def test_legacy_hours_and_hour_env_cannot_restore_second_slot() -> None:
    schedule = _load_beat_schedule(
        {
            "USD_IRR_RATE_BEAT_ENABLED": "1",
            "USD_IRR_RATE_BEAT_HOURS_UTC": "7,14",
            "USD_IRR_RATE_BEAT_HOUR_UTC": "14",
        }
    )
    assert schedule["usd-irr-rate-daily"]["hour"] == [7]


def test_invalid_hours_falls_back_to_single_default() -> None:
    schedule = _load_beat_schedule(
        {
            "USD_IRR_RATE_BEAT_ENABLED": "1",
            "USD_IRR_RATE_BEAT_HOURS_UTC": "not-a-number",
        }
    )
    assert schedule["usd-irr-rate-daily"]["hour"] == [8]