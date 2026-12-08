from dataclasses import dataclass, field


@dataclass
class TicketNote:
    text: str
    is_internal: bool = True
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        text = self.text.strip()
        if text == "":
            raise ValueError("Note text cannot be empty")

        self.text = text


if __name__ == "__main__":
    shared_tags = ["client"]

    # first = TicketNote("Checked")
    # second = TicketNote("Checked")

    # print(first == second)
    # print(first is second)
    # second.tags.append("urgent")

    # print(first == second)

    # first = TicketNote("First", tags=shared_tags)
    # second = TicketNote("Second")

    # first.tags.append("checked")

    # print(shared_tags)
    # print(second.tags)
    # print(first.tags is shared_tags)

    # ticket_note = TicketNote("Delivery address confirmed")
    # print(ticket_note.text)
    # print(ticket_note.is_internal)
    # first = TicketNote("text1")
    # second = TicketNote("text2")

    # first.tags.append("Delivery")

    # print(first.tags)
    # print(second.tags)
    # print(first.tags is second.tags)
    # note = TicketNote("  Address confirmed  ")
    # print(note.text)  # Address confirmed

    # note = TicketNote("")
    # print(note.text)
