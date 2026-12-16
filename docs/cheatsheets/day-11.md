# День 11: pytest — параметризация, fixtures и monkeypatch

Урок сдан 16.12.2026: 98/100 после review и помощи. Детали самостоятельности и проверок — в PROGRESS.md.

## Осмысленные проверки

`assert` — конструкция Python: ложное условие вызывает `AssertionError`. pytest — сторонний пакет, который находит и запускает тесты, показывает результаты и детали ошибок.

Тест проверяет конкретный контракт: вход → действие → ожидаемый результат, состояние и ошибки. `assert isinstance(result, str)` не обнаружит неправильный текст. Для известного ответа нужна проверка вроде `assert result == "Refund"`.

- Состояние и результат вызова различаются: `rename()` меняет `agent.name`, но возвращает `None`.
- `==` сравнивает значения, `is` — идентичность объектов.
- `assert result is not ["Alice"]` сравнивает с новым литералом списка. Чтобы проверить копирование, сравнивай с сохранённым исходным списком.
- Ожидаемые данные задаёт разработчик; pytest не вычисляет их вместо него.

## Параметризация

Готовый декоратор из pytest задаёт несколько наборов аргументов одному тесту:

```python
import pytest


@pytest.mark.parametrize("raw, expected", [(" A ", "A"), ("B", "B")])
def test_strip(raw, expected):
    assert raw.strip() == expected
```

`"raw, expected"` — имена параметров функции; список содержит кортежи значений в том же порядке. Каждый набор — отдельный случай проверки. `raw` внутри теста — текущая строка, поэтому `raw[2]` означает символ по индексу, а не третий набор.

Для одного параметра можно передать обычный список значений:

```python
@pytest.mark.parametrize("raw", ["wrong", "12x"])
def test_invalid_integer(raw):
    with pytest.raises(ValueError):
        int(raw)
```

`int` — встроенный тип Python. `pytest.raises` проверяет ожидаемое исключение; если его нет, тест провалится. Параметр `match` проверяет сообщение. Проверку состояния после ошибки ставь после блока `with`.

## Fixtures и независимость

Фикстура — подготовка данных или ресурса для теста. Наша функция под `@pytest.fixture` возвращает значение, а pytest передаёт его в параметр теста с тем же именем:

```python
@pytest.fixture
def sample_agent() -> Agent:
    return Agent("Alice")


def test_initial_name(sample_agent):
    assert sample_agent.name == "Alice"
```

Здесь `Agent` — наш класс из `supportflow.agents`, его нужно импортировать. Внутри теста `sample_agent` — уже объект, вызывать `sample_agent()` не нужно.

По умолчанию фикстура выполняется отдельно для каждого запрашивающего её теста. Новый экземпляр создаёт `Agent("Alice")` внутри функции; pytest не копирует его автоматически. Изменение первого экземпляра не затрагивает второй. Оба порядка тестов должны проходить.

## Monkeypatch

`monkeypatch` — готовая фикстура pytest для временных подмен. `setattr(obj, name, value)` заменяет атрибут объекта или модуля и возвращает `None`. После теста pytest восстанавливает прежнее значение, даже если проверка упала. Отсутствующий атрибут по умолчанию вызывает `AttributeError`.

```python
monkeypatch.setattr(queue_service, "MAX_TICKETS", 3)
```

`queue_service` — наш учебный модуль, строка задаёт имя его атрибута, `3` — временное значение. Заглавные буквы — соглашение о константе, а не запрет изменения. Переменная уровня модуля доступна извне через импорт и обращение `queue_service.MAX_TICKETS`; файл на диске не переписывается.

Функцию тоже можно подменить. Наша подмена с совместимым параметром возвращает заранее заданную строку:

```python
def fake_normalize_subject(raw_subject: str) -> str:
    return "Prepared"
```

В тестовом модуле импортируем `supportflow.reports as reports`, а внутри теста используем:

```python
monkeypatch.setattr(reports, "normalize_subject", fake_normalize_subject)
```

Без скобок передаём функцию. `fake_normalize_subject("text")` вызовет её и передаст строковый результат; попытка потом вызвать эту строку даст `TypeError`.

**Место подмены:** `reports` делает `from .subjects import normalize_subject`, поэтому у него своё имя на исходную функцию. После этого изменение только `subjects.normalize_subject` не заменит имя в `reports`. Подменяем `reports.normalize_subject`, где его ищет проверяемая функция. Тестовые подмены размещаем в тестовом файле.

`import pytest` нужен для обращений `pytest.fixture`, `pytest.mark`, `pytest.raises`. Только параметр встроенной фикстуры `monkeypatch` сам по себе такого импорта не требует.

## Команды

```bash
python -m pytest -q tests/test_agents.py
python -m pytest -q tests/test_queue_service.py
python -m pytest -q tests/test_reports.py
python -m pytest -q tests/test_agents.py::test_agent_rename_with_fixture
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
```

После `::` выбирается конкретный тест. Можно перечислить несколько таких адресов в нужном порядке. Декораторы и фикстуры уже предоставляет установленный pytest; новые пакеты для них не нужны.

## Кратко для собеседования

- **Параметризация:** один тест запускается отдельно на нескольких наборах данных.
- **Fixture:** повторно используемая подготовка данных или ресурсов, запрашиваемая по имени параметра.
- **Независимость:** результат теста не зависит от того, какой другой тест выполнялся раньше.
- **Monkeypatch:** временная подмена зависимости с автоматическим восстановлением.
- **Где подменять:** там, где проверяемый код ищет имя зависимости.
- **О чём говорит зелёный запуск:** прошли записанные проверки, а не доказана правильность всех возможных сценариев.

Источники: [параметризация](https://docs.pytest.org/en/stable/how-to/parametrize.html), [fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html), [monkeypatch](https://docs.pytest.org/en/stable/how-to/monkeypatch.html).
