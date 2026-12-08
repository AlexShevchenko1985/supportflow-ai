import pytest

from supportflow.agents import Agent
from supportflow.desk import TicketDesk
from supportflow.tickets import Ticket


def test_desk_rejects_duplicate_id_without_changing_tickets():
    ticket1 = Ticket(101, "Delivery")
    ticket2 = Ticket(101, "Refund")

    desc1 = TicketDesk()
    desc1.add_ticket(ticket1)

    with pytest.raises(ValueError, match="Ticket ID already exists"):
        desc1.add_ticket(ticket2)

    assert len(desc1.tickets) == 1
    assert desc1.tickets[0] is ticket1


def test_desk_summary_counts_and_is_independent():
    desk = TicketDesk()
    desk.add_ticket(Ticket(301, "Delivery"))
    desk.add_ticket(Ticket(302, "Refund"))
    desk.add_ticket(Ticket(303, "Login"))

    desk.assign_agent(301, Agent("Alex"))
    desk.assign_agent(303, Agent("Kate"))

    desk.resolve_ticket(301)

    result1 = desk.get_summary()
    result2 = desk.get_summary()
    assert result1 is not result2

    result1["total"] = 999

    assert result2 == {
        "total": 3,
        "unresolved": 2,
        "resolved": 1,
        "unassigned": 1,
    }
