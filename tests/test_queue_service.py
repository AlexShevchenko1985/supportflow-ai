import queue_service


def test_custom_limit(monkeypatch):
    monkeypatch.setattr(queue_service, "MAX_TICKETS", 3)
    assert queue_service.can_accept_ticket(2) is True
    assert queue_service.can_accept_ticket(3) is False


def test_default_limit():
    assert queue_service.MAX_TICKETS == 5
    assert queue_service.can_accept_ticket(2) is True
    assert queue_service.can_accept_ticket(3) is True
