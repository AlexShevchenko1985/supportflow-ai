import json
from datetime import UTC, datetime

import pytest

from supportflow.json_io import (
    load_ticket_json,
    load_ticket_timeline,
    load_ticket_with_date,
    parse_ticket_json,
    save_ticket_json,
)


def test_parse_ticket_json_valid():
    json_str = '{"id": 101, "is_resolved": false}'
    assert parse_ticket_json(json_str) == {"id": 101, "is_resolved": False}


def test_parse_ticket_json_rejects_list():
    json_str = "[101, 102]"
    with pytest.raises(ValueError, match="Ticket must be a JSON object"):
        parse_ticket_json(json_str)


def test_parse_ticket_json_requires_id():
    json_str = '{"subject": "Refund"}'
    with pytest.raises(ValueError, match="Ticket id is required"):
        parse_ticket_json(json_str)


def test_parse_ticket_json_invalid_syntax():
    json_str = '{"id": 101,}'
    with pytest.raises(json.JSONDecodeError):
        parse_ticket_json(json_str)


def test_load_ticket_json_reads_file(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "Проблема с доставкой"}',
        encoding="utf-8",
    )
    assert load_ticket_json(file_path) == {"id": 101, "subject": "Проблема с доставкой"}


def test_load_ticket_json_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"
    with pytest.raises(FileNotFoundError):
        load_ticket_json(file_path)


def test_save_ticket_json(tmp_path):
    file_path = tmp_path / "ticket.json"
    ticket = {"id": 102, "subject": "Запрос возврата"}
    save_ticket_json(file_path, ticket)

    content = file_path.read_text(encoding="utf-8")
    assert "Запрос возврата" in content
    assert json.loads(content) == ticket


def test_load_ticket_with_date_converts_to_utc(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "Delivery question", "created_at": "2026-12-03T10:30:00+01:00"}',
        encoding="utf-8",
    )
    data = load_ticket_with_date(file_path)
    assert data["id"] == 101
    assert data["subject"] == "Delivery question"
    assert data["created_at"] == datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
    assert data["created_at"].tzinfo is UTC


def test_load_ticket_timeline(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "  Delivery question   ", "created_at": "2026-12-03T10:30:00+01:00", "resolved_at": "2026-12-03T12:00:00+01:00"}',
        encoding="utf-8",
    )
    data = load_ticket_timeline(file_path)

    assert data["created_at"] == datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
    assert data["resolved_at"] == datetime(2026, 12, 3, 11, 00, tzinfo=UTC)
    assert data["created_at"].tzinfo is UTC

    assert data["resolution_minutes"] == 90.0
    assert data["subject"] == "Delivery question"
    assert data["id"] == 101
    assert data["created_at"].tzinfo is UTC
    assert data["resolved_at"].tzinfo is UTC


def test_load_ticket_timeline2(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "  Delivery question   ", "created_at": "2026-12-03T10:30:00+01:00", "resolved_at": "2026-12-03T12:00:00+01:00"}',
        encoding="utf-8",
    )
    data = load_ticket_timeline(file_path)

    assert data["created_at"] == datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
    assert data["resolved_at"] == datetime(2026, 12, 3, 11, 00, tzinfo=UTC)
    assert data["created_at"].tzinfo is UTC
    assert data["resolved_at"].tzinfo is UTC
    assert data["resolution_minutes"] == 90.0
    assert data["subject"] == "Delivery question"
    assert data["id"] == 101


def test_load_ticket_timeline_requires_timezone(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "  Delivery question   ", "created_at": "2026-12-03T10:30:00", "resolved_at": "2026-12-03T12:00:00+01:00"}',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Timezone is required"):
        load_ticket_timeline(file_path)


def test_load_ticket_timeline_rejects_earlier_resolution(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "  Delivery question   ", "created_at": "2026-12-03T12:00:00+00:00", "resolved_at": "2026-12-03T10:30:00+00:00"}',
        encoding="utf-8",
    )
    with pytest.raises(
        ValueError, match="Resolution time cannot be before creation time"
    ):
        load_ticket_timeline(file_path)


def test_load_ticket_timeline_rejects_earlier_resolution2(tmp_path):
    file_path = tmp_path / "ticket.json"
    file_path.write_text(
        '{"id": 101, "subject": "  Delivery question   ", "created_at": "2026-12-03T12:00:00+00:00", "resolved_at": "2026-12-03T10:30:00+00:00"}',
        encoding="utf-8",
    )
    with pytest.raises(
        ValueError, match="Resolution time cannot be before creation time"
    ):
        load_ticket_timeline(file_path)
