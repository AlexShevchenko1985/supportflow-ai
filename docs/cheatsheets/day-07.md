# День 7: JSON, CSV, даты и часовые пояса

## JSON: данные Python и текст

JSON — текстовый формат обмена данными. Словарь Python и JSON-строка — разные типы.

```python
import json

ticket = {"id": 101, "is_resolved": False, "agent": None}  # dict
text = json.dumps(ticket, ensure_ascii=False, indent=2)  # str
restored = json.loads(text)  # dict
```

В Python: `True`, `False`, `None`. В JSON: `true`, `false`, `null`.
`ensure_ascii=False` оставляет кириллицу читаемой, `indent=2` задаёт отступы.

Все четыре функции ниже — готовые инструменты модуля `json`.
**Буква s в конце — string: работа со строкой. Без s — с открытым файлом.**

| Функция | Принимает | Возвращает / делает |
| --- | --- | --- |
| `json.loads(text)` | JSON-строку | Данные Python |
| `json.load(file)` | Открытый файл | Данные Python |
| `json.dumps(data)` | Данные Python | JSON-строку |
| `json.dump(data, file)` | Данные и открытый файл | Пишет JSON в файл, возвращает `None` |

JSON может описывать не только объект: массив → `list`, объект → `dict`,
строка → `str`. `loads()` не проверяет правила нашего проекта.

Наши функции, написанные нами:

- `parse_ticket_json(text)` — вызывает `loads()`, проверяет сначала `dict`, затем ключ `id`.
- `load_ticket_json(path)` — читает текст UTF-8 и вызывает наш парсер.
- `save_ticket_json(path, ticket)` — создаёт JSON-строку и записывает файл; возвращает `None`.

Ошибочный синтаксис, например `'{"id": 101,}'`, вызывает `json.JSONDecodeError`.
Это подкласс `ValueError`: если обрабатываем отдельно, ставим `except json.JSONDecodeError`
перед `except ValueError`. Наши проверки структуры и полей используют `raise ValueError(...)`.
`return ValueError(...)` только вернёт объект ошибки, не выбросит исключение.

## Файлы и with

```python
content = file_path.read_text(encoding="utf-8")  # файл → str
file_path.write_text(content, encoding="utf-8")  # str → файл
```

- `Path(...)` создаёт объект пути, а не файл.
- Режим `"w"` создаёт файл или сразу очищает существующий при открытии. Папка должна существовать.
- `with` для открытого файла обеспечивает закрытие, в том числе при исключении.
  Он не отменяет частичную запись и не подавляет ошибку. Для обработки нужен `except`.
- Поведение `with` зависит от контекстного менеджера: `pytest.raises()` перехватывает ожидаемую ошибку.

## CSV: чтение и запись таблиц

```python
import csv

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        ticket_id = int(row["id"])
        subject = row["subject"].strip()
        is_resolved = parse_csv_bool(row["is_resolved"])
```

`DictReader` берёт ключи из заголовка; значения обычных полей изначально строки.
`parse_csv_bool()` — **наша функция**, не готовая функция Python:

```python
def parse_csv_bool(value):
    normalized = value.strip().lower()
    if normalized != "true" and normalized != "false":
        raise ValueError("Invalid boolean value")
    return normalized == "true"
```

**`bool("false")` вернёт `True`: строка непустая.** Нужен разбор её содержимого.
При сборе обращений создаём новый словарь внутри цикла, а `return` ставим после цикла.

```python
rows = [
    {"id": 101, "subject": "Delivery, urgent", "is_resolved": "false"},
]
with file_path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "subject", "is_resolved"])
    writer.writeheader()
    writer.writerows(rows)
```

| Метод | Действие |
| --- | --- |
| `writeheader()` | Записывает заголовок один раз, перед циклом |
| `writerow(row)` | Записывает один словарь |
| `writerows(rows)` | Записывает несколько словарей, например список |

Для нашего CSV заранее готовим строки статусов `"true"` / `"false"`;
без преобразования Python bool запишется как `True` / `False`.
Запятые и кавычки внутри полей обрабатывает CSV-инструмент — вручную экранировать не нужно.
Сохраняем исходный регистр темы и не меняем входные словари.

## Даты: объект, ISO-строка и UTC

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

dt = datetime(2026, 12, 3, 9, 30, tzinfo=timezone.utc)
text = dt.isoformat()  # "2026-12-03T09:30:00+00:00", str
restored = datetime.fromisoformat(text)  # datetime
local = dt.astimezone(ZoneInfo("Europe/Zagreb"))
```

`datetime` — модуль; `datetime` и `timezone` в импорте выше — его классы.
`import datetime, timezone` неверно: отдельного стандартного модуля `timezone` нет.

| Готовый инструмент | Назначение |
| --- | --- |
| `datetime(год, месяц, день, час, минута, секунда)` | Создаёт дату и время |
| `dt.year`, `dt.hour` | Атрибуты частей даты; без круглых скобок |
| `dt.isoformat()` | Объект даты → ISO-строка; не меняет исходный объект |
| `datetime.fromisoformat(text)` | ISO-строка → объект даты |
| `dt.tzinfo` | Информация о поясе; у наших naive-дат — `None` |
| `dt.astimezone(timezone.utc)` | Тот же момент в UTC, новый объект |
| `finish - start` | Длительность типа `timedelta` |
| `duration.total_seconds() / 60` | Вся длительность в минутах |

- **Naive**: `2026-12-03T10:30:00` — пояс не указан; UTC автоматически не назначается.
- **Aware**: `2026-12-03T10:30:00+01:00` — пояс задан; это **09:30 UTC**.
- `+01:00` — смещение, а не регион с правилами летнего времени.
- `Europe/Zagreb` учитывает CET (зимой UTC+1) и CEST (летом UTC+2).
- Вычитание naive и aware вызывает `TypeError`. Наши функции требуют aware-дат.

Наши функции:

- `parse_created_at(text)` — ISO → проверка пояса → объект `datetime` в UTC.
- `calculate_resolution_minutes(start, finish)` — минуты; при решении раньше создания — `ValueError`.
- `load_ticket_timeline(path)` — загружает JSON, очищает тему, преобразует обе даты и добавляет `resolution_minutes`.

В памяти возвращаем даты объектами для вычислений. Представление `datetime.datetime(...)`
в напечатанном словаре нормально. Для JSON дату отдельно превращаем в ISO-строку;
обычный `json.dumps()` сам объект `datetime` не сериализует.

## Тесты и типичные ошибки

- `tmp_path` — фикстура pytest с временной папкой. Файл создаём через `write_text()`.
- `with pytest.raises(ValueError, match="Timezone is required"):` — тип без кавычек, сообщение — строка.
- `parsed == expected` без `assert` ничего не проверяет.
- Даты в разных поясах могут быть равны: проверяем и момент, и `parsed.tzinfo is timezone.utc`.
- Проверяем пояс результата функции, а не заранее созданного ожидаемого объекта.
- Для длительности проверяем `data["resolution_minutes"]`, а не только свой расчёт в тесте.
- Для очистки темы во входных данных действительно должны быть пробелы.
- `content.splitlines()` возвращает список строк без переводов строки.
- Чтобы увидеть `print` прошедшего теста: `python -m pytest -q -s`.
- В отчёте ошибки сначала читаем строку `E`, затем отмеченную `>` строку своего кода.

```bash
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
```

## Коротко для собеседования

- JSON — текст; `loads` разбирает, `dumps` сериализует. Правила обращения проверяет наш код.
- CSV не превращает текстовые числа и статусы в нужные типы автоматически.
- В backend моменты удобно хранить в UTC, отображая пользователю региональное время.
- Объект `datetime` нужен для вычислений, ISO-строка — для обмена и сохранения.
- Ошибка файла или данных не должна маскироваться успешным пустым словарём.
