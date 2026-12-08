from dataclasses import dataclass, field


@dataclass
class WorkLog:
    agent_name: str
    minutes: int = 0
    ticket_ids: list[int] = field(default_factory=list)

    def __post_init__(self):
        text = self.agent_name.strip()
        if text == "":
            raise ValueError("Agent name cannot be empty")
        self.agent_name = text

        if self.minutes < 0:
            raise ValueError("Minutes cannot be negative")

    def add_time(self, minutes):
        if minutes < 0:
            raise ValueError("Minutes cannot be negative")

        self.minutes = self.minutes + minutes

    def add_ticket(self, ticket_id):
        if ticket_id in self.ticket_ids:
            raise ValueError("Ticket is already recorded")

        self.ticket_ids.append(ticket_id)


if __name__ == "__main__":
    worklog1 = WorkLog(" Alice ")
    worklog1.add_time(15)
    worklog1.add_time(10)
    worklog1.add_ticket(101)
    worklog1.add_ticket(102)

    try:
        worklog1.add_ticket(101)
    except ValueError as error:
        print(f"Invalid input: {error}")

    print(worklog1.agent_name)
    print(worklog1.minutes)
    print(worklog1.ticket_ids)

    worklog2 = WorkLog(" Alice2 ")

    try:
        worklog1.add_time(-1)
    except ValueError:
        print("Minutes cannot be negative")

    print(worklog1.minutes)
    print(worklog1.ticket_ids)
