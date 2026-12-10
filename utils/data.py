import csv
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]


def read_login_cases():
    with (ROOT_DIR / "data" / "login.csv").open(
        newline="", encoding="utf-8"
    ) as csv_file:
        return [
            (
                row["username"],
                row["password"],
                row["expected_message"],
            )
            for row in csv.DictReader(csv_file)
        ]
