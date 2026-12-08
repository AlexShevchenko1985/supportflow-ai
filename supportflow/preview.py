from pathlib import Path

from .csv_io import load_tickets_csv
from .reports import build_ticket_heading


def build_unresolved_headings(file_path):
    headers = []
    data = load_tickets_csv(file_path)
    for ticket in data:
        if not ticket["is_resolved"]:
            heading = build_ticket_heading(ticket["id"], ticket["subject"])
            headers.append(heading)

    return headers


if __name__ == "__main__":
    file_path = Path(__file__).resolve().parent.parent / "data" / "new_ticket.csv"
    result = build_unresolved_headings(file_path)
    for heading in result:
        print(heading)
