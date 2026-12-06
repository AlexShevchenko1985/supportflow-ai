from decimal import Decimal


def normalize_category(raw_category):
    return raw_category.strip().lower()


def parse_ticket_count(raw_count):
    return int(raw_count.strip())


def build_ticket_summary(ticket_id, raw_subject):
    pre_text = raw_subject.strip()
    text = f"Ticket #{ticket_id}: {pre_text}"
    return text


def calculate_total_refund(item_refund_text, shipping_refund_text):
    return Decimal(item_refund_text) + Decimal(shipping_refund_text)


def build_ticket_report(ticket_id_text, raw_subject, raw_category):
    pre_ticket_coun = parse_ticket_count(ticket_id_text)
    raw_subject = raw_subject.strip()
    prep_category = normalize_category(raw_category)
    subject_length = len(raw_subject)
    return f"Ticket #{pre_ticket_coun} | {raw_subject} | category: {prep_category} | subject length: {subject_length}"


def has_ticket_subject(raw_subject):
    clean_subject = raw_subject.strip()
    return len(clean_subject) > 0


if __name__ == "__main__":
    # print(build_ticket_summary(101, "   Delivery question   "))
    # print(calculate_total_refund("19.90", "2.10"))
    # print(calculate_total_refund("0.10", "0.20"))
    print(build_ticket_report("  101  ", "  Delivery question  ", "  DeLiVeRy  "))
