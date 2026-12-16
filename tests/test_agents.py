import pytest

from supportflow.agents import Agent


def test_agent_cleans_name_on_creation():
    agent = Agent("  Alice  ")
    assert agent.name == "Alice"
    assert agent.introduce() == "Agent: Alice"


def test_agent_rejects_empty_name():
    with pytest.raises(ValueError, match="Agent name cannot be empty"):
        Agent("   ")


@pytest.mark.parametrize("raw_name", ["", " ", "   "])
def test_agent_keeps_name_after_invalid_rename(raw_name):
    agent = Agent("Alice")
    with pytest.raises(ValueError, match="Agent name cannot be empty"):
        agent.rename(raw_name)
    assert agent.name == "Alice"


@pytest.mark.parametrize(
    "raw_name, expected", [("Alice", "Alice"), (" Alice ", "Alice"), ("Настя", "Настя")]
)
def test_agent_rename(raw_name, expected):
    agent = Agent("Initial")
    result = agent.rename(raw_name)
    assert agent.name == expected
    assert result is None


@pytest.fixture
def sample_agent() -> Agent:
    return Agent("Alice")


def test_agent_rename_with_fixture(sample_agent):
    result = sample_agent.rename("Kate")
    assert sample_agent.name == "Kate"
    assert result is None


def test_agent_fixture_starts_with_original_name(sample_agent):
    assert sample_agent.name == "Alice"
