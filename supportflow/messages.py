from pathlib import Path

from .labels import build_label


def build_message(ticket_id):
    return f"{build_label(ticket_id)} is ready"


if __name__ == "__main__":
    # print(build_message(205))
    # print("Working directory:", Path.cwd())
    # print("Module file:", Path(__file__))

    project_dir = Path(__file__).resolve().parent.parent
    file_path = project_dir / "data" / "tickets.csv"
    print(file_path)
    print(file_path.exists())
