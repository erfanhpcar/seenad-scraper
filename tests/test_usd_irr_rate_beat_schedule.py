"""USD/IRR Celery Beat schedule (canonical 08:30 UTC / 12:00 Tehran)."""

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


def test_stale_legacy_hours_env_keeps_canonical_slot() -> None:
    schedule = _load_beat_schedule(
        {
            "USD_IRR_RATE_BEAT_ENABLED": "1",
            "USD_IRR_RATE_BEAT_HOURS_UTC": "7,14",
            "USD_IRR_RATE_BEAT_HOUR_UTC": "14",
        }
    )
    assert schedule["usd-irr-rate-daily"]["hour"] == [8]
    assert schedule["usd-irr-rate-daily"]["minute"] == [30]


def test_invalid_hours_env_keeps_canonical_slot() -> None:
    schedule = _load_beat_schedule(
        {
            "USD_IRR_RATE_BEAT_ENABLED": "1",
            "USD_IRR_RATE_BEAT_HOURS_UTC": "not-a-number",
        }
    )
    assert schedule["usd-irr-rate-daily"]["hour"] == [8]


def test_deprecated_benchmark_writer_stays_off() -> None:
    schedule = _load_beat_schedule({"ZERO_PRICE_BENCHMARK_BEAT_ENABLED": "0"})
    assert not any(k.startswith("run-zero-price-benchmark") for k in schedule)