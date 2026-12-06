import json
from pathlib import Path

from supportflow.dates import calculate_resolution_minutes, parse_created_at


def parse_ticket_json(raw_json):
    value = json.loads(raw_json)

    if not isinstance(value, dict):
        raise ValueError("Ticket must be a JSON object")  # noqa: TRY004

    if "id" not in value:
        raise ValueError("Ticket id is required")

    return value


def load_ticket_json(file_path):
    data_str = file_path.read_text(encoding="utf-8")
    return parse_ticket_json(data_str)


def save_ticket_json(file_path, ticket):
    content = json.dumps(ticket, ensure_ascii=False, indent=2)
    file_path.write_text(content, encoding="utf-8")


def load_ticket_with_date(file_path):
    value = load_ticket_json(file_path)
    if "created_at" in value:
        value["created_at"] = parse_created_at(value["created_at"])
    return value


def parse_ticket_ids(raw_json):
    value = json.loads(raw_json)
    result = []
    if not isinstance(value, list):
        raise ValueError("Ticket IDs must be a JSON array")  # noqa: TRY004

    for item in value:
        result.append(int(item))

    return result


def load_ticket_timeline(file_path):
    data = load_ticket_json(file_path)
    if "created_at" in data:
        data["created_at"] = parse_created_at(data["created_at"])

    if "resolved_at" in data:
        data["resolved_at"] = parse_created_at(data["resolved_at"])

    data["subject"] = data["subject"].strip()

    data["resolution_minutes"] = calculate_resolution_minutes(
        data["created_at"], data["resolved_at"]
    )

    return data


if __name__ == "__main__":
    file_path = Path("json") / "saved_ticket.json"
    print(load_ticket_timeline(file_path))

    # print(parse_ticket_ids('["101", " 102 ", "101"]'))  # [101, 102, 101]
    # print(parse_ticket_ids('[]'))                     # []
    # print(parse_ticket_ids('{"id": 101}'))

    # raw_json = '{"id": 101, "is_resolved": false}'
    # raw_json = '{"subject": "Refund"}'

    # print(load_ticket_with_date(file_path))
    # ticket = {"id": 101, "is_resolved": False}
    # save_ticket_json(file_path, ticket)

    # try:
    #     ticket = parse_ticket_json(raw_json)
    # except json.JSONDecodeError:
    #     print("Invalid JSON syntax")
    # except ValueError as error:
    #     print(f"Invalid ticket: {error}")
    # else:
    #     print(ticket)

    # print("Program continues")

    # ticket = {"id": 101, "is_resolved": False}
    # raw_ticket = '{"id": 101, "is_resolved": false}'

    # print(type(ticket))
    # print(type(raw_ticket))

    # raw_ticket = '{"id": 101, "is_resolved": false, "agent": null}'
    # ticket = json.loads(raw_ticket)

    # print(type(ticket))
    # print(ticket["id"])
    # print(ticket["is_resolved"])
    # print(ticket["agent"])

    # ticket = {
    #     "id": 102,
    #     "subject": "Запрос возврата",
    #     "is_resolved": True,
    #     "agent": None,
    # }

    # content = json.dumps(ticket, ensure_ascii=False, indent=2)

    # print(content)
    # print(type(content))

    # raw_tickets = '[{"id": 101}, {"id": 102}]'
    # tickets = json.loads(raw_tickets)
    # print(tickets)
    # print(type(tickets))
    # print(tickets[0])
    # print(tickets[1]["id"])

    # print(json.loads('"delivery"'))
