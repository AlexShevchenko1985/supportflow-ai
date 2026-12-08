from .labels import build_label
from .subjects import normalize_subject


def build_ticket_heading(ticket_id, raw_subject):
    normalized_subject = normalize_subject(raw_subject)
    return f"{build_label(ticket_id)}: {normalized_subject}"


if __name__ == "__main__":
    print(build_ticket_heading(101, "  Refund request  "))
