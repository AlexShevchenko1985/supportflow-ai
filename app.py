def add(a, b):
    return a + b


def remaining_tickets(email_count, chat_count, resolved_count):
    total = total_tickets(email_count, chat_count)
    return subtract(total, resolved_count)


def remaining_after_arrivals(
    email_count, chat_count, resolved_count, new_email_count, new_chat_count
):
    remaining = remaining_tickets(email_count, chat_count, resolved_count)
    new_total = total_tickets(new_email_count, new_chat_count)
    return add(remaining, new_total)


def subtract(a, b):
    return a - b


def total_tickets(email_count, chat_count):
    return email_count + chat_count


def pending_after_shift(open_count, incoming_count, resolved_count):
    received = add(open_count, incoming_count)
    pending = subtract(received, resolved_count)
    return pending


if __name__ == "__main__":
    print("SupportFlow AI is starting")

    result = add(7, 5)
    print(result)

    result2 = subtract(7, 5)
    print(result2)

    result3 = total_tickets(7, 6)
    print(result3)

    result4 = total_tickets(0, 5)
    print(result4)

    result5 = total_tickets(0, 0)
    print(result5)

    print(remaining_tickets(7, 6, 4))
    print(remaining_tickets(0, 5, 5))
    print(remaining_tickets(0, 0, 0))

    print(remaining_after_arrivals(7, 6, 4, 2, 1))
    print(remaining_after_arrivals(0, 5, 5, 0, 3))
    print(remaining_after_arrivals(0, 0, 0, 0, 0))

    print(pending_after_shift(8, 4, 5))
