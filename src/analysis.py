"""Расчёты и запуск проекта."""

from collections import defaultdict
from pathlib import Path
from statistics import mean

from load_data import load_data
from numpy_stats import numpy_summary
from plots import plot_distribution, plot_months, plot_seasons, plot_temperature

PROJECT_DIR = Path(__file__).resolve().parents[1]
SEASONS = {1: "Зима", 2: "Весна", 3: "Лето", 4: "Осень"}
DAY_TYPES = {1: "Рабочие дни", 0: "Выходные и праздники"}


def group_rentals(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[key(row)].append(row["rentals"])
    return groups


def numbers(rows):
    by_season = group_rentals(rows, lambda row: row["season"])
    by_month = group_rentals(rows, lambda row: row["date"].replace(day=1))
    by_day_type = group_rentals(rows, lambda row: row["working_day"])
    return by_season, by_month, by_day_type


def casual_shares(rows):
    daily_shares = [row["casual"] / row["rentals"] for row in rows if row["rentals"] > 0]
    all_rentals = sum(row["rentals"] for row in rows)
    all_casual = sum(row["casual"] for row in rows)
    return all_casual / all_rentals, mean(daily_shares)


def format_number(value, decimals=0):
    return f"{value:,.{decimals}f}".replace(",", " ").replace(".", ",")


def main():
    rows = load_data(PROJECT_DIR / "data" / "source.csv")
    by_season, by_month, by_day_type = numbers(rows)
    total = sum(row["rentals"] for row in rows)
    leading_season = max(by_season, key=lambda season: mean(by_season[season]))

    lines = [
        f"Строк в CSV (без заголовка): {len(rows)}",
        f"Всего аренд: {format_number(total)}",
        f"В среднем за день: {format_number(total / len(rows), 2)}",
        f"Сезон с наибольшим средним числом аренд в день: {SEASONS[leading_season]}",
        "",
        "Аренды по сезонам (сумма и среднее за день):",
    ]
    for season in sorted(by_season):
        counts = by_season[season]
        lines.append(
            f"  {SEASONS[season]}: {format_number(sum(counts))} всего, "
            f"{format_number(mean(counts), 2)} в день ({len(counts)} дней)"
        )

    lines.extend(["", "Аренды по месяцам (сумма):"])
    for month in sorted(by_month):
        lines.append(f"  {month:%Y-%m}: {format_number(sum(by_month[month]))}")
    peak_month = max(by_month, key=lambda month: sum(by_month[month]))
    lines.append(f"Максимум за месяц: {peak_month:%Y-%m} ({format_number(sum(by_month[peak_month]))})")

    lines.extend(["", "Сравнение типов дней (среднее за день):"])
    for day_type, label in DAY_TYPES.items():
        counts = by_day_type[day_type]
        lines.append(f"  {label}: {format_number(mean(counts), 2)} ({len(counts)} дней)")

    share_total, share_daily = casual_shares(rows)
    lines.extend(
        [
            "",
            f"Доля аренд без регистрации за весь период: {format_number(100 * share_total, 2)}%",
            f"Средняя дневная доля аренд без регистрации: {format_number(100 * share_daily, 2)}%",
        ]
    )
    lines.extend(["", *numpy_summary(rows)])
    output = "\n".join(lines) + "\n"
    results = PROJECT_DIR / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(output, encoding="utf-8")
    print(output, end="")

    charts = PROJECT_DIR / "charts"
    charts.mkdir(exist_ok=True)
    plot_months(by_month, charts / "by_month.png")
    plot_seasons(by_season, SEASONS, charts / "by_season.png")
    plot_distribution(rows, charts / "daily_histogram.png")
    plot_temperature(rows, charts / "temperature_scatter.png")


if __name__ == "__main__":
    main()
