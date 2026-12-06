import csv
from pathlib import Path


def parse_csv_bool(value: str):
    new_val = value.strip().lower()
    if new_val != "true" and new_val != "false":
        raise ValueError("Invalid boolean value")

    return new_val == "true"


def load_tickets_csv(file_path):
    tickets = []
    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            new_dict = {
                "id": int(row["id"]),
                "subject": row["subject"].strip(),
                "is_resolved": parse_csv_bool(row["is_resolved"]),
            }
            tickets.append(new_dict)

    return tickets


def save_tickets_csv(file_path, tickets):
    with file_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "subject", "is_resolved"],
        )
        writer.writeheader()
        for ticket in tickets:
            ticket_id = ticket["id"]
            subject = ticket["subject"]
            is_resolved = "true" if ticket["is_resolved"] else "false"

            writer.writerow(
                {
                    "id": ticket_id,
                    "subject": subject,
                    "is_resolved": is_resolved,
                }
            )


def load_unresolved_csv(file_path):
    data = []
    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row_id = int(row["id"])
            row_subject = row["subject"].strip()
            row_is_resolved = parse_csv_bool(row["is_resolved"])

            if not row_is_resolved:
                new_dict = {
                    "id": row_id,
                    "subject": row_subject,
                    "is_resolved": row_is_resolved,
                }

                data.append(new_dict)
    return data


def collect_unresolved_ids(file_path):
    ids = []

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            is_resolved = parse_csv_bool(row["is_resolved"])

            if not is_resolved:
                ids.append(int(row["id"]))

    return ids


if __name__ == "__main__":
    file_path = Path("data/tickets.csv")

    file_path2 = Path("data/tickets2.csv")
    print(collect_unresolved_ids(file_path2))

    # tickets = [
    #     {"id": 101, "subject": "Delivery question", "is_resolved": False},
    #     {"id": 102, "subject": "Refund request", "is_resolved": True},
    # ]

    # save_tickets_csv(file_path2, tickets)

    # print(load_tickets_csv(file_path))

    # with file_path.open("r", encoding="utf-8", newline="") as file:
    #     reader = csv.DictReader(file)

    #     for row in reader:
    #         row
    #         # print(row)
    #         # print(type(row["id"]))
    #         # print(parse_csv_bool(row["is_resolved"]))
