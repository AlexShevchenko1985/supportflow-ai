import pytest

from supportflow.csv_io import load_tickets_csv, parse_csv_bool, save_tickets_csv


def test_parse_csv_bool():
    assert parse_csv_bool("true") is True
    assert parse_csv_bool("false") is False
    with pytest.raises(ValueError, match="Invalid boolean value"):
        parse_csv_bool("five")
    assert parse_csv_bool(" FALSE ") is False


def test_load_tickets_csv(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = (
        "id,subject,is_resolved\n"
        "101,  Delivery question  ,false\n"
        "102,Refund request,true\n"
    )

    file_path.write_text(
        content,
        encoding="utf-8",
    )

    data = load_tickets_csv(file_path)
    assert data[0]["id"] == 101
    assert data[0]["subject"] == "Delivery question"
    assert data[1]["is_resolved"] is True
    assert data == [
        {"id": 101, "subject": "Delivery question", "is_resolved": False},
        {"id": 102, "subject": "Refund request", "is_resolved": True},
    ]


def test_load_tickets_csv_no_rows(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = "id,subject,is_resolved\n"
    file_path.write_text(
        content,
        encoding="utf-8",
    )
    assert load_tickets_csv(file_path) == []


def test_load_tickets_csv_invalid_status(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = "id,subject,is_resolved\n101,Delivery question,maybe\n"
    file_path.write_text(
        content,
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Invalid boolean value"):
        load_tickets_csv(file_path)


def test_save_tickets_csv(tmp_path):
    file_path = tmp_path / "ticket.csv"
    tickets = [
        {"id": 101, "subject": "Delivery question", "is_resolved": False},
        {"id": 102, "subject": "Запрос возврата", "is_resolved": True},
    ]

    save_tickets_csv(file_path, tickets)

    content = file_path.read_text(encoding="utf-8")

    assert content.splitlines() == [
        "id,subject,is_resolved",
        "101,Delivery question,false",
        "102,Запрос возврата,true",
    ]


def test_save_tickets_csv_subject_with_comma(tmp_path):
    file_path = tmp_path / "ticket.csv"
    tickets = [
        {"id": 101, "subject": "Delivery, question", "is_resolved": False},
        {"id": 102, "subject": "Запрос возврата", "is_resolved": True},
    ]
    save_tickets_csv(file_path, tickets)

    content = file_path.read_text(encoding="utf-8")

    assert content.splitlines() == [
        "id,subject,is_resolved",
        '101,"Delivery, question",false',
        "102,Запрос возврата,true",
    ]
