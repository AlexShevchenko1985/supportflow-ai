from typing import Protocol


class EmailNotice:
    def get_text(self) -> str:
        return "You have a new email"


class SmsNotice:
    def get_text(self) -> str:
        return "You have a new SMS"


class HasText(Protocol):
    def get_text(self) -> str: ...


def read_text(item: HasText) -> str:
    return item.get_text()


if __name__ == "__main__":
    print(read_text(EmailNotice()))
    print(read_text(SmsNotice()))
