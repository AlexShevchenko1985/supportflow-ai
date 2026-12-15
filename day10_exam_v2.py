from copy import deepcopy
from typing import Protocol

from supportflow.agents import Agent


def clean_subjects(subjects: list[str | None]) -> list[str]:

    new_list = []

    for subject in subjects:
        if type(subject) is not str:
            continue
        new_subject = subject.strip()

        if new_subject == "":
            continue

        new_list.append(new_subject)

    return new_list


def build_agent_index(agents: list[Agent]) -> dict[str, Agent]:

    agent_dist = {}
    for agent in agents:
        if agent.name in agent_dist:
            raise ValueError("Agent name already exists")

        agent_dist[agent.name] = agent

    return agent_dist


class HasCategory(Protocol):
    def get_category(self) -> str: ...


class TaggedTicket:
    def __init__(self, category: str) -> None:
        self.category = category

    def get_category(self) -> str:
        return self.category


class SystemAlert:
    def get_category(self) -> str:
        return "system"


def count_categories(items: list[HasCategory]) -> dict[str, int]:

    category_counts: dict[str, int] = {}
    for item in items:
        item_category = item.get_category()
        item_category_strip = item_category.strip().lower()
        if item_category_strip == "":
            raise ValueError("Category cannot be empty")

        current_count = category_counts.get(item_category_strip, 0)
        category_counts[item_category_strip] = current_count + 1

    return category_counts


def append_name(names: list[str], name: str | None) -> list[str]:
    result: list[str] = deepcopy(names)

    if name is None:
        return result

    cleaned = name.strip()
    if cleaned == "":
        raise ValueError("Name cannot be empty")

    result.append(cleaned)

    return result


def with_extra_id(ticket_ids: list[int], ticket_id: int) -> list[int]:
    updated = deepcopy(ticket_ids)
    updated.append(ticket_id)
    return updated


if __name__ == "__main__":
    # print(append_name(["Alice"], " Kate "))  # ["Alice", "Kate"]
    # print(append_name(["Alice"], None) )     # ["Alice"], отдельный список
    # print(append_name(["Alice"], " d  "))     # ValueError

    print(
        count_categories(
            [
                TaggedTicket(" Billing "),
                SystemAlert(),
                TaggedTicket("BILLING"),
            ]
        )
    )
    # alice = Agent("Alice")
    # kate = Agent("Kate")
    # kate1 = Agent("Kate")
    # result = build_agent_index([alice, kate])

    # print(result["Alice"] is alice)  # True
    # print(result["Kate"] is kate)    # True

    # print(clean_subjects([" Refund ", None, " ", "Login", "Refund"]))
    # print(clean_subjects([]))
    # print(clean_subjects([None, " ", ""]))
