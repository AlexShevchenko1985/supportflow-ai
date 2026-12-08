import pytest

from supportflow.agents import Agent


def test_agent_cleans_name_on_creation():
    agent = Agent("  Alice  ")
    assert agent.name == "Alice"
    assert agent.introduce() == "Agent: Alice"


def test_agent_rejects_empty_name():
    with pytest.raises(ValueError, match="Agent name cannot be empty"):
        Agent("   ")


def test_agent_keeps_name_after_invalid_rename():
    agent = Agent("Alice")
    with pytest.raises(ValueError, match="Agent name cannot be empty"):
        agent.rename("   ")
    assert agent.name == "Alice"
