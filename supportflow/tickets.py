from supportflow.notes import TicketNote


class Ticket:
    def __init__(self, ticket_id, subject):
        self.ticket_id = ticket_id
        self.subject = subject.strip()
        self.is_resolved = False
        self.agent = None
        self.notes = []

    def resolve(self):
        self.is_resolved = True

    def reopen(self):
        if self.is_resolved is False:
            raise ValueError("Ticket is already open")

        self.is_resolved = False

    def assign_agent(self, agent):
        self.agent = agent

    def add_note(self, note):
        self.notes.append(note)


if __name__ == "__main__":
    note = TicketNote("Checked")
    # first = Ticket(601, "Delivery")
    # second = Ticket(602, "Refund")

    # first.add_note(note)
    # second.add_note(note)
    # note.tags.append("urgent")

    # print(first.notes is second.notes)

    # print(first.notes[0].tags)
    # ticket = Ticket(501, "Login question")
    # ticket.resolve()
    # try:
    #     ticket.reopen()
    #     print("Reopened")
    # except ValueError:
    #     print("Cannot reopen")

    # print(ticket.is_resolved)

    # first = Ticket(101, "Delivery question")
    # second = Ticket(102, "Refund request")
    # note = TicketNote("  Address confirmed  ")

    # first.add_note(note)
    # print(first.notes[0].text)
    # print(second.notes)
    # print(first.notes is second.notes)
    # print(first.notes[0] is note)

    # agent = Agent("Alice")
    # ticket = Ticket(101, "Delivery question")
    # print(ticket.agent)

    # ticket.assign_agent(agent)

    # print(ticket.agent.name)
    # print(ticket.agent is agent)

    # agent.rename("Alex")
    # print(ticket.agent.name)

    # ticket = Ticket(101, "  Delivery question  ")
    # print(ticket.ticket_id)
    # print(ticket.subject)
    # print(ticket.is_resolved)

    # first = Ticket(101, "Delivery question")
    # second = Ticket(102, "Refund request")

    # print(first.is_resolved)   # False
    # first.resolve()
    # print(first.is_resolved)   # True
    # print(second.is_resolved)  # False
    # first.reopen()
    # print(first.is_resolved)  # False
