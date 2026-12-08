from supportflow.agents import Agent
from supportflow.tickets import Ticket


class TicketQueue:
    def __init__(self):
        self.tickets = []

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def get_unresolved_ids(self):
        ids = []
        for ticket in self.tickets:
            if not ticket.is_resolved:
                ids.append(ticket.ticket_id)
        return ids

    def assign_first(self, agent):

        self.tickets[0].agent = agent


if __name__ == "__main__":
    first = TicketQueue()
    second = TicketQueue()

    first.add_ticket(Ticket(201, "Delivery"))
    first.add_ticket(Ticket(202, "Refund"))
    alex = Agent("Alex")

    print(len(first.tickets), len(second.tickets))  # ожидаем: 2 0
    print(first.get_unresolved_ids())  # ожидаем: [201, 202]

    first.assign_first(alex)
    print(first.tickets[0].agent is alex)  # ожидаем: True
    print(first.tickets[0].agent)
