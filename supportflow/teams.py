from supportflow.agents import Agent


class SupportTeam:
    def __init__(self, name):
        check_name = name.strip()
        if check_name == "":
            raise ValueError("Team name cannot be empty")
        self.name = check_name
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def get_agent_names(self):
        new_list = []
        for item in self.agents:
            new_list.append(item.name)

        return new_list


if __name__ == "__main__":
    alice = Agent("Alice")
    kate = Agent("Kate")
    team1 = SupportTeam("team1")
    team1.add_agent(alice)
    team1.add_agent(kate)

    team2 = SupportTeam("team2")

    print(team1.get_agent_names())
    print(team2.get_agent_names())
