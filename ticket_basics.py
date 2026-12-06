from decimal import Decimal

if __name__ == "__main__":
    ticket_id = 101
    subject = "Delivery question"
    print(ticket_id)
    print(type(ticket_id))
    print(subject)
    print(type(subject))

    is_resolved = False
    assigned_agent = None
    print(is_resolved)
    print(type(is_resolved))
    print(assigned_agent)
    print(type(assigned_agent))

    email_count_text = "12"
    quantity_email = int(email_count_text)
    chat_count_text = "3"
    quantity_chat = int(chat_count_text)
    print(quantity_email + quantity_chat)
    print(type(quantity_chat + quantity_email))

    print("Ticket: " + str(ticket_id))
    print(type(ticket_id))

    ticket_summary = f"Ticket #{ticket_id}: {subject}"
    print(ticket_summary)

    raw_subject = "   Delivery question   "
    clean_subject = raw_subject.strip()
    print(f"[{raw_subject}]")
    print(f"[{clean_subject}]")

    raw_category = "  DeLiVeRy  "
    raw_category_strip = raw_category.strip()
    normalized_category = raw_category_strip.lower()
    print(f"[{raw_category}]")
    print(f"[{normalized_category}]")

    raw_length = len(raw_subject)
    clean_length = len(clean_subject)
    print(raw_length)
    print(clean_length)

    has_subject = len(clean_subject) > 0
    is_unassigned = assigned_agent is None
    print(has_subject)
    print(is_unassigned)

    raw_subject = "   "
    clean_subject = raw_subject.strip()
    has_subject = len(clean_subject) > 0
    print(has_subject)

    handling_hours_text = "0.1"
    extra_hours_text = "0.2"
    handling_hours_text_float = float(handling_hours_text)
    extra_hours_text_float = float(extra_hours_text)
    total_hours = handling_hours_text_float + extra_hours_text_float
    print(f"Estimated handling time: {total_hours:.2f} hours")
    print(type(total_hours))

    decimal_sum = 0.1 + 0.2
    print(decimal_sum)
    print(decimal_sum == 0.3)

    item_refund_text = "19.90"
    shipping_refund_text = "2.10"
    total_refund = Decimal(item_refund_text) + Decimal(shipping_refund_text)
    print(f"{total_refund:.2f}")
    print(type(total_refund))

    total_hours = 1.5
    print(f"Time: {total_hours:.2f} hours")

    total = Decimal("0.1") + Decimal("0.2")
    print(total)
    print(type(total))

    print(int("  7  "))
