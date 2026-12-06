from datetime import UTC, datetime


def calculate_resolution_minutes(created_at, resolved_at):

    if resolved_at < created_at:
        raise ValueError("Resolution time cannot be before creation time")

    duration = resolved_at - created_at
    return duration.total_seconds() / 60


def parse_created_at(text):
    dt = datetime.fromisoformat(text)

    if dt.tzinfo is None:
        raise ValueError("Timezone is required")

    return dt.astimezone(UTC)


# print(111)

if __name__ == "__main__":
    # created_at = datetime(2026, 12, 3, 14, 30, 0)

    # print(created_at)
    # print(type(created_at))
    # print(created_at.year)
    # print(created_at.hour)

    # created_at_text = created_at.isoformat()
    # print(created_at_text)
    # print(type(created_at_text))

    # restored_at = datetime.fromisoformat(created_at_text)

    # print(restored_at)
    # print(restored_at == created_at)

    # created_at = datetime(2026, 12, 3, 14, 30, tzinfo=timezone.utc)

    # local_time = created_at.astimezone(ZoneInfo("Europe/Zagreb"))

    # print(created_at.isoformat())
    # print(local_time.isoformat())

    # created_at = datetime(2026, 12, 3, 14, 30, tzinfo=timezone.utc)
    # resolved_at = datetime(2026, 12, 3, 16, 0, tzinfo=timezone.utc)
    # duration = resolved_at - created_at

    # minutes = duration.total_seconds() / 60
    # print(minutes)

    # print(duration)
    # print(type(duration))
    # print(duration.total_seconds())

    # created_at = datetime.fromisoformat("2026-12-03T10:30:00+01:00")
    # created_at_utc = created_at.astimezone(timezone.utc)

    # print(created_at_utc.isoformat())

    # one = parse_created_at("2026-12-03T10:30:00+01:00")
    # two = parse_created_at("2026-12-03T09:30:00")
    # print(one)
    # print(two)
    # start = datetime(2026, 12, 3, 14, 30, tzinfo=timezone.utc)
    # finish = datetime(2026, 12, 3, 16, 0, tzinfo=timezone.utc)

    # duration = finish - start
    # print(duration.total_seconds())

    parsed = parse_created_at("2026-12-03T10:30:00+01:00")
    print(parsed)
    expected = datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
    print(parsed == expected)
