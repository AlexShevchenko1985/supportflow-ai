import pytest

import day10_exam_v2
from supportflow.agents import Agent


def test_count_categories():

    res = day10_exam_v2.count_categories(
        [
            day10_exam_v2.TaggedTicket(" Billing "),
            day10_exam_v2.SystemAlert(),
            day10_exam_v2.TaggedTicket("BILLING"),
        ]
    )
    assert res == {"billing": 2, "system": 1}


def test_build_agent_index():
    agent1 = Agent("agent1")
    agent2 = Agent("agent1")

    agents = [agent1, agent2]

    with pytest.raises(ValueError, match="Agent name already exists"):
        day10_exam_v2.build_agent_index(agents)

    assert len(agents) == 2
    assert agents[0] is agent1
    assert agents[1] is agent2


def test_append_name():
    new_list = ["Alice"]
    res = day10_exam_v2.append_name(new_list, None)

    assert res == ["Alice"]
    assert res is not new_list
    res.append("Alice2")
    assert new_list == ["Alice"]
