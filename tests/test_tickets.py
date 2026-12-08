import pytest

from supportflow.agents import Agent
from supportflow.tickets import Ticket


def test_ticket_reopen_rejects_open_ticket():
    ticket = Ticket(101, "Delivery question")
    with pytest.raises(ValueError, match="Ticket is already open"):
        ticket.reopen()


def test_ticket_reopens_resolved_ticket():
    ticket = Ticket(101, "Delivery question")
    ticket.resolve()
    assert ticket.is_resolved is True
    ticket.reopen()
    assert ticket.is_resolved is False


def test_ticket_assigns_same_agent():
    agent = Agent("Alice")
    ticket = Ticket(101, "Delivery question")
    assert ticket.agent is None
    ticket.assign_agent(agent)
    assert ticket.agent is agent
    agent.rename("Alex")
    assert ticket.agent.name == "Alex"
