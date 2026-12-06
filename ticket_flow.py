def get_workload_label(pending_count):
    if pending_count == 0:
        return "No pending tickets"
    elif pending_count <= 5:
        return "Normal workload"
    else:
        return "High workload"


def process_pending_tickets(pending_count, limit):
    processed = 0
    while pending_count > 0:
        if processed == limit:
            break
        pending_count = pending_count - 1
        processed = processed + 1

    return processed


def prepare_replies(pending_count, available_minutes):
    prepared = 0
    while pending_count > 0:
        if available_minutes < 3:
            break
        prepared = prepared + 1
        pending_count = pending_count - 1
        available_minutes = available_minutes - 3

    return prepared


def count_ready_tickets(total_count, skipped_number):
    ready_count = 0
    for count in range(1, total_count + 1):
        if count == skipped_number:
            continue
        ready_count = ready_count + 1

    return ready_count


def get_priority_label(priority):
    if priority == 0:
        return "No priority"
    elif priority <= 3:
        return "Standard"
    else:
        return "Urgent"


def count_even_tickets(total_count):

    counter = 0
    for count in range(1, total_count + 1):
        if count % 2 == 1:
            continue

        counter = counter + 1

    return counter


def process_tickets_with_budget(pending_count, available_minutes, limit):
    if pending_count == 0:
        return 0

    prepared = 0
    while pending_count > 0:
        if available_minutes < 3:
            break
        if limit == 0:
            break
        prepared = prepared + 1
        pending_count = pending_count - 1
        available_minutes = available_minutes - 3
        limit = limit - 1

    return prepared


def count_available_tickets(total_count, skipped_number):
    available = 0

    for ticket_number in range(1, total_count + 1):
        if ticket_number == skipped_number:
            continue
        available = available + 1

    return available


if __name__ == "__main__":
    # print(get_workload_label(0))
    # print(get_workload_label(5))
    # print(get_workload_label(8))

    # print(prepare_replies(5, 7))

    # print(count_ready_tickets(5, 3))

    # print(count_even_tickets(5))
    # print(count_even_tickets(6))
    # print(count_even_tickets(0))

    # print(process_tickets_with_budget(5, 12, 2))
    # print(process_tickets_with_budget(5, 7, 4))
    # print(process_tickets_with_budget(1, 12, 4))
    # print(process_tickets_with_budget(5, 12, 0))
    # print(process_tickets_with_budget(0, 12, 4))

    print(count_available_tickets(5, 3))

    # print(process_pending_tickets(5, 2))
    # is_resolved = True

    # if is_resolved == True:
    #     print("Ticket is resolved")
    # else:
    #     print("Ticket needs attention")

    # pending_count = 5

    # if pending_count == 0:
    #     print("No pending tickets")
    # elif pending_count <= 5:
    #     print("Normal workload")
    # else:
    #     print("High workload")

    # for ticket_number in range(1, pending_count + 1):
    #     print(f"Processing ticket #{ticket_number}")

    # remaining = 3
    # while remaining > 0:
    #     print(f"Remaining: {remaining}")
    #     remaining = remaining - 1

    # print(f"After loop: {remaining}")

    # print(get_priority_label(0))
    # print(get_priority_label(3))
    # print(get_priority_label(4))
