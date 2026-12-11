"""Чтение исходных данных стандартным модулем csv."""

import csv
from datetime import date
from pathlib import Path


def load_data(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = []
        for row in reader:
            rows.append(
                {
                    "date": date.fromisoformat(row["dteday"]),
                    "season": int(row["season"]),
                    "working_day": int(row["workingday"]),
                    "temperature": float(row["temp"]),
                    "casual": int(row["casual"]),
                    "rentals": int(row["cnt"]),
                }
            )

    if not rows:
        raise ValueError(f"CSV не содержит данных: {path}")
    return rows
