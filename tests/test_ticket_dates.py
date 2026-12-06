from datetime import UTC, datetime
from zoneinfo import ZoneInfo

import pytest

from supportflow.dates import calculate_resolution_minutes, parse_created_at


def test_calculate_resolution_minutes():
    start = datetime(2026, 12, 3, 14, 30, tzinfo=UTC)
    finish = datetime(2026, 12, 3, 16, 00, tzinfo=UTC)
    assert calculate_resolution_minutes(start, finish) == 90.0


def test_calculate_resolution_minutes_rejects_earlier_finish():
    start = datetime(2026, 12, 3, 16, 00, tzinfo=UTC)
    finish = datetime(2026, 12, 3, 14, 30, tzinfo=UTC)
    with pytest.raises(
        ValueError, match="Resolution time cannot be before creation time"
    ):
        calculate_resolution_minutes(start, finish)


def test_calculate_resolution_minutes_astimezone():
    start = datetime(2026, 12, 3, 14, 30, tzinfo=UTC)
    finish = start.astimezone(ZoneInfo("Europe/Zagreb"))
    assert calculate_resolution_minutes(start, finish) == 0.0


def test_parse_created_at_converts_to_utc():
    parsed = parse_created_at("2026-12-03T10:30:00+01:00")
    result = datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
    assert parsed == result
    assert parsed.tzinfo is UTC


def test_parse_created_at_requires_timezone():
    with pytest.raises(ValueError, match="Timezone is required"):
        parse_created_at("2026-12-03T10:30:00")


def test_parse_created_at_invalid_text():
    with pytest.raises(ValueError):
        parse_created_at("not-a-date")
