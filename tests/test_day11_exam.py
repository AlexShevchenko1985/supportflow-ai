import pytest

from day10_exam_v2 import append_name
from supportflow import reports
from supportflow.subjects import normalize_subject


@pytest.mark.parametrize(
    "raw_name, expected",
    [("Alice", "Alice"), (" Alice ", "Alice"), ("   ", ""), (" Настя ", "Настя")],
)
def test_normalize_subject(raw_name, expected):
    result = normalize_subject(raw_name)
    assert result == expected


@pytest.fixture
def heading_input() -> tuple[int, str]:
    return (301, "  Delivery  ")


def fake_build_label(ticket_id: int) -> str:
    return f"Request #{ticket_id}"


def test_build_ticket_heading_with_substitution(monkeypatch, heading_input):
    monkeypatch.setattr(reports, "build_label", fake_build_label)
    id, subject = heading_input
    result = reports.build_ticket_heading(id, subject)
    assert result == "Request #301: Delivery"


def test_build_ticket_heading_without_substitution(heading_input):

    id, subject = heading_input
    result = reports.build_ticket_heading(id, subject)
    assert result == "Ticket #301: Delivery"


@pytest.fixture
def existing_names() -> list[str]:
    return ["Name1", "Name2"]


@pytest.mark.parametrize("raw_name", ["", " ", "   "])
def test_existing_names1(existing_names, raw_name):

    with pytest.raises(ValueError, match="Name cannot be empty"):
        append_name(existing_names, raw_name)

    assert existing_names == ["Name1", "Name2"]


def fake_normalize_subject_error(raw_subject: str) -> str:
    raise ValueError("Subject processing failed")


def test_normalize_subject_error(monkeypatch):
    monkeypatch.setattr(reports, "normalize_subject", fake_normalize_subject_error)
    with pytest.raises(ValueError, match="Subject processing failed"):
        reports.build_ticket_heading(401, " Mail ")
