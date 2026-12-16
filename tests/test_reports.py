from supportflow import reports


def fake_normalize_subject(raw_subject: str) -> str:
    return "Prepared"


def test_heading_with_fake_subject(monkeypatch):
    monkeypatch.setattr(reports, "normalize_subject", fake_normalize_subject)
    result = reports.build_ticket_heading(205, " Any subject ")
    assert result == "Ticket #205: Prepared"


def test_heading_with_original_subject():
    result = reports.build_ticket_heading(205, " Normal ")
    assert result == "Ticket #205: Normal"
