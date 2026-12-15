class Agent:
    def __init__(self, name: str) -> None:
        self.rename(name)

    def introduce(self) -> str:
        return f"Agent: {self.name}"

    def rename(self, new_name: str) -> None:
        name = new_name.strip()
        if name == "":
            raise ValueError("Agent name cannot be empty")
        self.name = name


def get_agent_name(agent: Agent | None) -> str:
    if agent is None:
        return "Unassigned"

    if not isinstance(agent, Agent):
        raise TypeError("agent must be an Agent or None")

    return agent.name


if __name__ == "__main__":
    first = Agent("  Alice  ")
    print(first.introduce())
    # first = Agent("Alice")
    # second = Agent("Kate")

    # first.rename("  Alex  ")  # имя станет "Alex"
    # first.rename("   ")

    # first.rename("Alex")

    # print(first.introduce())
    # print(second.introduce())

    # def get_email(agent: Agent | None) -> str:
    #     if agent is None:
    #         return "No customer"

    #     return agent.introduce

    # get_email("alex@example.com")
