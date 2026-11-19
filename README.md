# SupportFlow AI

SupportFlow AI is a learning project for a customer support request processing service.

## Current Status

The project contains initial Python functions and six tests.
AI features are not implemented yet.

## Learning Notes

- [Day 1: Python, environment, tests and Git (Russian)](docs/cheatsheets/day-01.md)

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
```

### Run the Program

```bash
python app.py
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
