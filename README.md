# SupportFlow AI

SupportFlow AI is a learning project for a customer support request processing service.

## Current Status

The project contains ticket calculations, field preparation, processing functions, file loaders and Agent, Ticket and TicketNote models, with 115 tests.
AI features are not implemented yet.

## Learning Notes

[All daily cheat sheets (Russian)](docs/cheatsheets/README.md)

- [Day 1: Python, environment, tests and Git (Russian)](docs/cheatsheets/day-01.md)
- [Day 2: Types, strings and Decimal (Russian)](docs/cheatsheets/day-02.md)
- [Day 3: Conditions and loops (Russian)](docs/cheatsheets/day-03.md)
- [Day 4: Python collections (Russian)](docs/cheatsheets/day-04.md)
- [Day 5: Functions, arguments and side effects (Russian)](docs/cheatsheets/day-05.md)
- [Day 6: Exceptions and files (Russian)](docs/cheatsheets/day-06.md)
- [Day 7: JSON, CSV, dates and time zones (Russian)](docs/cheatsheets/day-07.md)
- [Day 8: Modules, packages and project configuration (Russian)](docs/cheatsheets/day-08.md)
- [Day 9: Classes, dataclass and composition (Russian)](docs/cheatsheets/day-09.md)
- [Day 10: Type hints, Protocol and mypy (Russian)](docs/cheatsheets/day-10.md)
- [Day 11: pytest, fixtures and monkeypatch (Russian)](docs/cheatsheets/day-11.md)

## Requirements

- Python 3.15 (tested with 3.15.2)
- pip

## Development

Run the following commands from the project root.

### Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

### Run the Program

```bash
python app.py
python -m supportflow.messages
```

### Run Tests

```bash
python -m pytest -q
```

### Check Code with Ruff

```bash
python -m ruff check .
```

### Check Formatting

```bash
python -m ruff format --check .
```
