def get_unresolved_ids(tickets):
    return [ticket["id"] for ticket in tickets if ticket["is_resolved"] == False]


def with_extra_category(categories, new_category):
    result = categories.copy()
    result.append(new_category)
    return result


if __name__ == "__main__":
    # categories = ["delivery", "billing", "technical"]

    # print( len(categories))
    # print(categories[0])
    # print(categories[-1])
    # categories[1] = "payments"
    # categories.append("returns")
    # categories.extend(["account", "security"])
    # categories.remove("payments")
    # removed_category = categories.pop()
    # print(removed_category)
    # print(categories)

    # if "billing" in categories:
    #     categories.remove("billing")
    # else:
    #     print("Category not found")

    # print(categories)

    # categories = ["delivery", "billing", "technical", "returns"]

    # first_two = categories[:2]
    # first_two.append("account")
    # print(first_two)

    # categories = ["delivery", "billing"]
    # same_categories = categories

    # same_categories.append("technical")
    # print(categories)

    # categories = ["delivery", "billing", "technical"]

    # for number, category in enumerate(categories, start=2):
    #     print(f"{number}. {category}")

    #
    # tuple
    #
    # ticket_reference = (101, "delivery")
    # ticket_id, cat = ticket_reference
    # print(ticket_id)
    # print(cat)

    #
    # dict
    #
    ticket = {
        "id": 101,
        "subject": "Delivery question",
        "category": "delivery",
        "is_resolved": False,
    }

    # for k, v in ticket.items():
    #     print(k)
    #     print(v)

    ticket["assigned_agent"] = "sasa"

    removed_agent = ticket.pop("assigned_agent", None)

    # print(ticket)

    #
    # exhaustive vocabulary list
    #
    # for key, value in ticket.items():
    #     print(f"{key}: {value}")

    #
    # set
    #
    ticket_ids = [101, 102, 101, 103, 102]
    unique_ids = set(ticket_ids)

    unique_ids.add(104)
    unique_ids.add(101)
    unique_ids.discard(102)
    unique_ids.discard(999)

    # print(unique_ids)
    # print(len(unique_ids))
    # print(102 in unique_ids)

    # Unification |
    email_ids = {101, 102, 103}
    chat_ids = {103, 104}
    all_ids = email_ids | chat_ids
    # {101, 102, 103, 104}

    # Intersection &
    shared_ids = email_ids & chat_ids
    # {103}

    # list comprehension
    ticket_ids = [101, 102, 103]
    labels = []

    # for ticket_id in ticket_ids:
    #     labels.append(f"Ticket #{ticket_id}")

    # print(labels)
    labels = [f"Ticket #{ticket_id}" for ticket_id in ticket_ids]
    # print(labels)

    raw_categories = ["  Delivery ", "", "   ", "BILLING", " technical  ", "delivery"]
    # normalized_categories= [
    # raw_category.strip().lower()
    # for raw_category in raw_categories if raw_category.strip()
    # ]
    # print(normalized_categories)

    unique_categories = {
        raw_category.strip().lower()
        for raw_category in raw_categories
        if raw_category.strip()
    }
    # print(unique_categories)

    email_ids = {101, 102, 103}
    # print(email_ids)

    raw_categories = [" Delivery ", "BILLING", " technical "]

    new_raw_categories = {
        category: category.lower().strip() for category in raw_categories
    }

    # print(new_raw_categories)

    tickets = [
        {
            "id": 101,
            "subject": "Delivery question",
            "category": "delivery",
            "is_resolved": False,
        },
        {
            "id": 102,
            "subject": "Refund request",
            "category": "billing",
            "is_resolved": True,
        },
        {
            "id": 103,
            "subject": "Login problem",
            "category": "technical",
            "is_resolved": False,
        },
        {
            "id": 103,
            "subject": "Login problem",
            "category": "technical",
            "is_resolved": False,
        },
        {"id": 105, "subject": "Help"},
    ]

    # unresolved_tickets = []
    # # print(f"Ticket #{ticket['id']}: {ticket["subject"]}")
    # for ticket in tickets:
    #     if ticket["is_resolved"] == False:
    #         unresolved_tickets.append(ticket)

    # unresolved_tickets = [
    #     ticket
    #     for ticket in tickets
    #         if not ticket["is_resolved"]
    # ]
    # print(unresolved_tickets)

    # delivery_tickets = [
    #         ticket["id"]
    #         for ticket in tickets
    #             if ticket["category"] == "delivery"
    #     ]
    # print(delivery_tickets)

    category_counts = {}

    for ticket in tickets:
        category = ticket.get("category", "uncategorized")

        current_count = category_counts.get(category, 0)
        category_counts[category] = current_count + 1

    # print(category_counts)

    ticket_ids = [101, 102, 101, 103, 102]

    seen_ids = set()
    duplicate_ids = set()

    for ticket_id in ticket_ids:
        if ticket_id in seen_ids:
            duplicate_ids.add(ticket_id)

        seen_ids.add(ticket_id)

    # print(duplicate_ids)

    # print(ticket_ids)

    def get_unresolved_ids(tickets):
        return [ticket["id"] for ticket in tickets if ticket["is_resolved"] == False]

    tickets = [
        {"id": 101, "is_resolved": False},
        {"id": 102, "is_resolved": True},
        {"id": 103, "is_resolved": False},
    ]
    # print(get_unresolved_ids(tickets))

    # first = [101]
    # first.append([102, 103])

    # second = [101]
    # second.extend([102, 103])

    # print(first)
    # print(second)

    # ticket = {"id": 101, "category": "delivery"}

    # removed = ticket.pop("category", None)
    # missing = ticket.pop("category", None)

    # print(removed)
    # print(missing)
    # print(ticket)

    # categories = ["delivery", "billing", "delivery"]
    # category_counts = {}

    # for category in categories:

    #     current_count = category_counts.get(category, 0)

    #     category_counts[category] = current_count + 1

    # print(category_counts)

    # raw = [" Delivery ", "DELIVERY", "billing", "   "]

    # normalized = [
    #     value.strip().lower()
    #     for value in raw
    #     if value.strip()
    # ]

    # print(normalized)

    # print(raw)
    # unique = {
    #     value.strip().lower()
    #     for value in raw
    #     if value.strip()
    # }
    # print(unique)

    # def get_first_ticket_ids(ticket_ids, limit):
    #     return ticket_ids[:limit]

    # print(get_first_ticket_ids([201, 202, 203], 2) ) # [201, 202]
    # print(get_first_ticket_ids([201, 202], 5))       # [201, 202]
    # print(get_first_ticket_ids([201, 202], 0) )      # []
    # print(get_first_ticket_ids([], 3) )             # []

    # def get_unresolved_ids_by_category(tickets, category):

    #     return [
    #         ticket["id"]
    #         for ticket in tickets
    #             if ticket["is_resolved"] != True
    #             if ticket["category"] == category
    #     ]

    # tickets = [
    #     {"id": 201, "category": "billing", "is_resolved": False},
    #     {"id": 202, "category": "delivery", "is_resolved": False},
    #     {"id": 203, "category": "billing", "is_resolved": True},
    #     {"id": 204, "category": "billing", "is_resolved": False},
    # ]
    # print(get_unresolved_ids_by_category(tickets, "billing"))   # [201, 204]
    # print(get_unresolved_ids_by_category(tickets, "delivery") ) # [202]
    # print(get_unresolved_ids_by_category(tickets, "technical")) # []
    # print(get_unresolved_ids_by_category([], "billing"))       # []

    def count_unresolved_by_category(tickets):

        data = {}
        for ticket in tickets:
            if ticket["is_resolved"] == True:
                continue

            category = ticket.get("category", "uncategorized")
            data[category] = data.get(category, 0) + 1

        return data

    tickets = [
        {"id": 201, "category": "billing", "is_resolved": False},
        {"id": 202, "category": "billing", "is_resolved": False},
        {"id": 203, "category": "delivery", "is_resolved": True},
        {"id": 204, "is_resolved": False},
        {"id": 205, "category": "technical", "is_resolved": False},
    ]

    # print(count_unresolved_by_category(tickets))
    # print(
    #     count_unresolved_by_category(
    #         [
    #             {"id": 206, "category": "billing", "is_resolved": True},
    #             {"id": 207, "is_resolved": True},
    #         ]
    #     )
    # )

    original = ["cat1", "cat2"]
    result = with_extra_category(original, "cat3")

    print(original)
    print(result)
