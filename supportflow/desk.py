from supportflow.tickets import Ticket


class TicketDesk:
    def __init__(self):
        self.tickets = []

    def add_ticket(self, ticket):

        for existing_ticket in self.tickets:
            if existing_ticket.ticket_id == ticket.ticket_id:
                raise ValueError("Ticket ID already exists")
        self.tickets.append(ticket)

    def assign_agent(self, ticket_id, agent):

        for existing_ticket in self.tickets:
            if existing_ticket.ticket_id == ticket_id:
                existing_ticket.assign_agent(agent)
                return

        raise ValueError("Ticket not found")

    def resolve_ticket(self, ticket_id):
        for existing_ticket in self.tickets:
            if existing_ticket.ticket_id == ticket_id:
                if existing_ticket.agent is None:
                    raise ValueError("Assign an agent first")
                existing_ticket.resolve()
                return

        raise ValueError("Ticket not found")

    def get_summary(self) -> dict[str, int]:

        unresolved = 0
        resolved = 0
        unassigned = 0

        for ticket in self.tickets:
            if ticket.is_resolved == False:
                unresolved = unresolved + 1
            else:
                resolved = resolved + 1

            if ticket.agent == None:
                unassigned = unassigned + 1

        return {
            "total": len(self.tickets),
            "unresolved": unresolved,
            "resolved": resolved,
            "unassigned": unassigned,
        }


if __name__ == "__main__":
    # desk = TicketDesk()
    # desk.add_ticket(Ticket(101, "Delivery"))
    # desk.add_ticket(Ticket(102, "Refund"))
    # desk.add_ticket(Ticket(103, "Login"))

    # desk.assign_agent(101, Agent("Alex"))
    # desk.resolve_ticket(101)
    # desk.assign_agent(103, Agent("Kate"))

    # print(desk.get_summary())
    desk = TicketDesk()
    desk.add_ticket(Ticket(101, "Delivery"))
    desk.add_ticket(Ticket(1012, "Refund"))
    print(len(desk.tickets))
    # desk.assign_agent(1012, Agent("Alex"))
    # desk.resolve_ticket(1012)

    # print(desk.tickets[1].is_resolved)
    # first = Ticket(101, "Delivery question")
    # duplicate = Ticket(1012, "Refund request")

    # alex = Agent("Alex")
    # desk = TicketDesk()

    # desk.add_ticket(first)
    # desk.add_ticket(duplicate)
    # # print(desk.tickets[0].subject)
    # # print(desk.tickets[0] is first)

    # desk.assign_agent(1012, alex)
    # print(desk.tickets[1].agent.name)
    # print(desk.tickets[0].agent)
    # print(desk.assign_agent(999, alex)  )
