import supportflow.dates as ticket_dates

# from ticket_dates.py import parse_created_at
from supportflow.labels import build_label
from supportflow.messages import build_message

if __name__ == "__main__":
    var1 = ticket_dates.parse_created_at("2026-12-03T10:30:00+01:00")
    var2 = ticket_dates.parse_created_at("2026-12-03T09:30:00+00:00").isoformat()
    # print(type(var1))
    # print(type(var2))

    print(build_label(201))

    print(build_message(201))
