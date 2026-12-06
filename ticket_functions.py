from copy import deepcopy


def build_reply(subject, agent="Support"):
    return f"{subject} — agent: {agent}"


# def first(categories):
#     categories = ["technical"]


def second(categories):
    categories.append("technical")


# def collect_ticket(ticket_id, ticket_ids=[]):
#     ticket_ids.append(ticket_id)
#     return ticket_ids


def collect_ticket(ticket_id, ticket_ids=None):
    if ticket_ids is None:
        ticket_ids = []

    ticket_ids.append(ticket_id)
    return ticket_ids


def get_ticket_stats(tickets, category="all"):

    requests = 0
    count_is_resolved = 0

    for ticket in tickets:
        if category == "all" or category == ticket["category"]:
            requests += 1

            if ticket["is_resolved"] == False:
                count_is_resolved += 1

    return requests, count_is_resolved


def mark_ticket_resolved(ticket):
    new_copy = ticket.copy()
    new_copy["is_resolved"] = True
    return new_copy


def build_workload_summary(tickets, category="all"):
    total_count, unresolved_count = get_ticket_stats(tickets, category)
    return f"Total: {total_count}, unresolved: {unresolved_count}"


# original = {
#     "id": 101,
#     "tags": ["delivery"],
# }

# copied = deepcopy(original)
# copied["tags"].append("urgent")


def add_ticket_tag(ticket, tag):
    copied = deepcopy(ticket)
    copied["tags"].append(tag)
    return copied


def format_ticket_label(ticket_id, subject, prefix="Ticket"):
    subject = subject.strip()
    return f"{prefix} #{ticket_id}: {subject}"


def add_ticket_note(ticket, note):
    copied = deepcopy(ticket)
    if "notes" not in copied:
        copied["notes"] = []

    copied["notes"].append(note)

    return copied


def prepare_ticket_reply(ticket, agent="Support", tag=None):
    copied = deepcopy(ticket)
    copied["subject"] = copied["subject"].strip()
    reply = build_reply(copied["subject"], agent)
    if tag is not None:
        copied["tags"].append(tag)

    copied["reply"] = reply
    tag_count = len(copied["tags"])
    return copied, tag_count


def with_ticket_tag(ticket, tag):
    copied = deepcopy(ticket)
    copied["tags"].append(tag)
    return copied


def build_ticket_title(ticket_id_text, raw_subject, prefix="Ticket"):
    ticket_id = int(ticket_id_text)
    raw_subject = raw_subject.strip()
    return f"{prefix} #{ticket_id}: {raw_subject}"


def summarize_unresolved(tickets, category="all"):

    category_counts = {}
    ids = []

    for ticket in tickets:
        if ticket["is_resolved"] == True:
            continue

        if "category" not in ticket:
            category_new = ticket.get("category", "uncategorized")
        else:
            category_new = ticket["category"]

        if category == category_new or category == "all":
            ids.append(ticket["id"])
            current_count = category_counts.get(category_new, 0)
            category_counts[category_new] = current_count + 1

    return ids, category_counts


def prepare_reply_batch(tickets, category="all", agent="Support", tag=None):
    selected_ids, counts = summarize_unresolved(tickets, category)

    prepared = []
    for ticket in tickets:
        if ticket["id"] in selected_ids:
            prepared.append(deepcopy(ticket))

    for item in prepared:
        item["subject"] = item["subject"].strip()
        item["category"] = item.get("category", "uncategorized")
        item["reply"] = build_reply(item["subject"], agent)
        if tag is not None:
            item["tags"].append(tag)

    return prepared, counts


if __name__ == "__main__":
    tickets = [
        {
            "id": 101,
            "subject": "  Refund  ",
            "category": "billing",
            "tags": ["client"],
            "is_resolved": False,
        },
        {
            "id": 102,
            "subject": " Delivery ",
            "category": "delivery",
            "tags": [],
            "is_resolved": True,
        },
        {
            "id": 103,
            "subject": " Help ",
            "tags": [],
            "is_resolved": False,
        },
    ]
    selected_ids, counts = prepare_reply_batch(tickets, agent="Alex", tag="checked")
    print(selected_ids)
    print(counts)

    # tickets = [
    #     {"id": 101, "category": "billing", "is_resolved": False},
    #     {"id": 102, "category": "delivery", "is_resolved": True},
    #     {"id": 103, "category": "billing", "is_resolved": False},
    #     {"id": 104, "is_resolved": False},
    # ]

    # print(summarize_unresolved(tickets))
    # #print(([101, 103, 104], {"billing": 2, "uncategorized": 1}))

    # print(summarize_unresolved(tickets, category="billing"))
    # # ([101, 103], {"billing": 2})

    # print(summarize_unresolved([], category="billing"))
    # # ([], {})

    # print(build_ticket_title("007", "  Refund  "))
    # # "Ticket #7: Refund"

    # print(build_ticket_title(" 12 ", "Delivery", prefix="Request"))
    # # "Request #12: Delivery"

    # original = {
    #     "id": 901,
    #     "subject": "  Refund request  ",
    #     "tags": ["billing"],
    # }

    # updated, tag_count = prepare_ticket_reply(
    #     original,
    #     agent="Alex",
    #     tag="checked",
    # )
    # print(original)  # тема с пробелами, теги только ["billing"]

    # updated, tag_count = prepare_ticket_reply(original)
    # print(updated)   # агент Support, теги только ["billing"]
    # print(tag_count) # 1

    # original = {"id": 801, "notes": ["Created"]}
    # updated = add_ticket_note(original, "Checked")
    # print(updated)
    # updated2= add_ticket_note({"id": 802}, "Created")
    # print(updated2)

    # print( format_ticket_label(801, "  Refund  "))
    # # "Ticket #801: Refund"

    # print(format_ticket_label(802, "Delivery", prefix="Request"))
    # # "Request #802: Delivery"

    # print( format_ticket_label(subject=" Login ", ticket_id=803))
    # # "Ticket #803: Login"

    tickets = [
        {"id": 101, "category": "billing", "is_resolved": False},
        {"id": 102, "category": "delivery", "is_resolved": True},
        {"id": 103, "category": "billing", "is_resolved": True},
    ]

    # print(build_workload_summary(tickets))
    # print(build_workload_summary(tickets, category="billing"))

    original = {"id": 101, "tags": ["delivery"]}
    updated = add_ticket_tag(original, "urgent")

    # print(original)  # {'id': 101, 'tags': ['delivery']}
    # print(updated)  # {'id': 101, 'tags': ['delivery', 'urgent']}

    # print(original["tags"])
    # print(copied["tags"])

    # original = {"id": 101, "tags": ["delivery"]}
    # copied = original.copy()

    # copied["id"] = 999
    # copied["tags"].append("urgent")

    # print(original)
    # print(copied)

    # original = {"id": 101, "is_resolved": False}
    # resolved = mark_ticket_resolved(original)

    # print(original)  # {'id': 101, 'is_resolved': False}
    # print(resolved)  # {'id': 101, 'is_resolved': True}

    # tickets = [
    #     {"id": 101, "category": "billing", "is_resolved": False},
    #     {"id": 102, "category": "delivery", "is_resolved": True},
    #     {"id": 103, "category": "billing", "is_resolved": True},
    # ]

    # print(get_ticket_stats(tickets) )                     # (3, 1)
    # print(get_ticket_stats(tickets, category="billing"))  # (2, 1)
    # print(get_ticket_stats(tickets, category="technical"))  # (0, 0)
    # print(get_ticket_stats([]))
    # print(get_ticket_stats(tickets, "delivery"))

    # existing = []

    # first = collect_ticket(201, existing)
    # second = collect_ticket(202, existing)

    # print(existing)
    # print(first)
    # print(second)

    # print(collect_ticket(101))
    # print(collect_ticket(102))

    # print(build_reply("Delivery question"))
    # print(build_reply("Refund request", agent="Alex"))

    # a = ["billing"]
    # b = ["billing"]

    # first(a)
    # second(b)

    # print(a)
    # print(b)

    # def collect_id(ticket_id, ids=None):
    #     if ids is None:
    #         ids = []
    #     ids.append(ticket_id)
    #     return ids

    # first = collect_id(301)
    # second = collect_id(302)

    # print(first)
    # print(second)
    # print(first is second)

    # original = {"id": 401, "tags": ["billing"]}
    # copied = original.copy()

    # copied["id"] = 999
    # copied["tags"].append("urgent")

    # print(original) #  {"id": 401, "tags": ["billing", "urgent"]}
    # print(copied) #  {"id": 999, "tags": ["billing", "urgent"]}
    # print(original is copied) #False
    # print(original["tags"] is copied["tags"]) #True

    # original = [{"id": 101, "tags": ["billing"]}]
    # copied = original.copy()

    # copied.append({"id": 102, "tags": []})
    # copied[0]["tags"].append("urgent")

    # print(len(original))
    # print(len(copied))
    # print(original[0]["tags"])
    # print(copied[0]["tags"])
    # print(original is copied)

    # raw_count = " 12 "
    # count = int(raw_count)
    # print(count)

    # processed = 0

    # for number in range(1, 7):
    #     if number == 2:
    #         continue
    #     if number == 5:
    #         break
    #     processed += 1

    # print(processed)
    # print(number)

    # print(Decimal("0.1"))
    # print(Decimal(0.1))
