MAX_TICKETS = 5


def can_accept_ticket(current_count: int) -> bool:
    return current_count < MAX_TICKETS
