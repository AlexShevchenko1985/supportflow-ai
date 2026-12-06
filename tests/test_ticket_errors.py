import pytest

from ticket_errors import load_retry_limit, load_ticket_count, parse_ticket_count


def test_parse_ticket_count_rejects_negative():
    with pytest.raises(ValueError, match="Ticket count cannot be negative"):
        parse_ticket_count("-2")


def test_parse_ticket_count_accepts_positive():

    assert parse_ticket_count("12") == 12


def test_parse_ticket_count_value_error():
    with pytest.raises(ValueError):
        parse_ticket_count("five")


def test_load_ticket_count_reads_number(tmp_path):
    file_path = tmp_path / "count.txt"
    file_path.write_text("12", encoding="utf-8")
    assert load_ticket_count(file_path) == 12


def test_load_ticket_count_missing_file(tmp_path):
    file_path = tmp_path / "missing.txt"
    with pytest.raises(FileNotFoundError):
        load_ticket_count(file_path)


def test_load_ticket_count_wrong_content(tmp_path):
    file_path = tmp_path / "invalid_count.txt"
    file_path.write_text("-2", encoding="utf-8")
    with pytest.raises(ValueError, match="Ticket count cannot be negative"):
        load_ticket_count(file_path)


def test_load_retry_limit_check_0(tmp_path):
    file_path = tmp_path / "invalid_count.txt"
    file_path.write_text("0", encoding="utf-8")
    assert load_retry_limit(file_path) == 0


def test_load_retry_limit_check_value_error(tmp_path):
    file_path = tmp_path / "invalid_count.txt"
    file_path.write_text("-1", encoding="utf-8")
    with pytest.raises(ValueError, match="Retry limit cannot be negative"):
        load_retry_limit(file_path)


def test_load_retry_limit_check_file_not_found(tmp_path):
    file_path = tmp_path / "missing.txt"
    with pytest.raises(FileNotFoundError):
        load_retry_limit(file_path)
