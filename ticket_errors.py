from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "ticket_counts.txt"


def parse_ticket_count(raw_count):
    count = int(raw_count)

    if count < 0:
        raise ValueError("Ticket count cannot be negative")

    return count


def load_ticket_count(file_path):
    # content = file_path.read_text(encoding="utf-8")
    with file_path.open("r", encoding="utf-8") as file:
        content = file.read()
    return parse_ticket_count(content)


def load_retry_limit(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        content = file.read()

    return parse_retry_limit(content)


def parse_retry_limit(raw_limit):
    count = int(raw_limit)

    if count < 0:
        raise ValueError("Retry limit cannot be negative")

    return count


def load_retry_limits(file_paths):
    limits = {}
    errors = {}

    for file_path in file_paths:
        try:
            content = load_retry_limit(file_path)

        except ValueError:
            errors[str(file_path)] = "invalid_content"

        except FileNotFoundError:
            errors[str(file_path)] = "missing"

        except PermissionError:
            errors[str(file_path)] = "permission_denied"

        else:
            limits[str(file_path)] = content

    return limits, errors


if __name__ == "__main__":
    # raw_count = "five"
    # count = int(raw_count)
    # print("Conversion completed")

    raw_count = None
    #     print(parse_ticket_count(raw_count))
    # try:
    #     count = int(raw_count)
    #     print(f"Count: {count}")
    # except ValueError:
    #     print("Enter a whole number")

    # print("Program continues")

    # try:
    #     count = int(raw_count)
    # except ValueError:
    #     print("Enter a whole number")
    # else:
    #     print(f"Count: {count}")

    # print("Program continues")

    # try:
    #     count = parse_ticket_count(raw_count)
    # except (ValueError, TypeError) as error:
    #    print(f"Invalid input: {error}")
    # else:
    #     print(f"Count: {count}")
    # finally:
    #     print("Attempt finished")

    # print("Program continues")

    # print(Path.cwd())          # текущая рабочая папка
    # print(file_path)           # относительный путь
    # print(file_path.resolve()) # полный путь
    # print(file_path.exists())  #существует ли файл или папка

    # try:
    #     content = file_path.read_text(encoding="utf-8")
    # except FileNotFoundError as error:
    #       print(f"Invalid input: {error}")
    #       print(type(error))
    # else:
    #     print(content)

    # print("Program continues")
    # FileNotFoundError — файла нет.
    # PermissionError — доступ запрещён.
    # ValueError — текст прочитан, но количество недопустимо.

    # try:
    #     count =load_ticket_count(file_path)
    # except FileNotFoundError:
    #     print("File not found")
    # except ValueError as error:
    #     print(f"Invalid input: {error}")
    #     print(type(error))
    # except PermissionError:
    #     print("Permission denied")
    # else:
    #     print(f"Count: {count}")

    # print("Program continues")

    # try:
    #     count = int('five')
    # except ValueError:
    #     print("Invalid value")
    # finally:
    #     print("Cleanup")

    # print("Done")

    # def load_count(file_path):
    #     with file_path.open("r", encoding="utf-8") as file:
    #         content = file.read()

    #     return int(content)

    # print(load_count(file_path))

    # def load_count(file_path):
    #     try:
    #         return int(file_path.read_text(encoding="utf-8"))
    #     except ValueError:
    #         print("Invalid content")

    # print(load_count(file_path))

    # def parse_count(raw_count):
    #     count = int(raw_count)
    #     if count < 0:
    #         raise ValueError("Negative count")
    #     return count

    # def load_count(file_path):
    #     with file_path.open("r", encoding="utf-8") as file:
    #         content = file.read()
    #     return parse_count(content)

    # try:
    #     count = load_count(file_path)
    # except FileNotFoundError:
    #     print("Missing file")
    # except ValueError as error:
    #     print(f"Invalid content: {error}")
    # else:
    #     print(f"Count: {count}")

    # try:
    #     count = parse_retry_limit(-1)
    #     print(count)
    # except ValueError as error:
    #     print(f"Invalid content: {error}")

    # print("Program continues")

    # try:
    #     count = load_retry_limit(file_path)
    #     print(count)
    # except ValueError as error:
    #     print(f"ValueError:Invalid content: {error}")
    # except FileNotFoundError:
    #     print("Missing file")

    # print("Program continues")

    file_paths = [
        Path("data/valid.txt"),  # содержит 3
        Path("data/invalid.txt"),  # содержит -1
        Path("data/missing.txt"),  # не существует
    ]

    limits, errors = load_retry_limits(file_paths)
    print(limits)
    print(errors)
