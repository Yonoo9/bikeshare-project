"""Четыре графика Matplotlib по данным дневного велопроката."""

from statistics import mean

import matplotlib

matplotlib.use("Agg")

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BLUE = "#2457A6"
TEAL = "#167D75"
SEASON_COLORS = ["#4674A7", "#3B8A79", "#CD7A20", "#76548F"]


def chart(title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(8, 4.4), layout="constrained")
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#E4EAF0")
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda value, _: f"{value:,.0f}".replace(",", " "))
    )
    return fig, ax


def save(fig, path):
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_months(by_month, path):
    months = sorted(by_month)
    totals = [sum(by_month[month]) for month in months]
    fig, ax = chart("Аренды по месяцам", "Месяц", "Аренды за месяц")
    ax.plot(months, totals, color=BLUE, marker="o", markersize=4, linewidth=2)
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m.%Y"))
    ax.set_ylim(bottom=0)
    save(fig, path)


def plot_seasons(by_season, seasons, path):
    codes = sorted(by_season)
    daily_means = [mean(by_season[code]) for code in codes]
    fig, ax = chart("Среднее число аренд по сезонам", "Сезон", "Аренды за день")
    bars = ax.bar(
        [seasons[code] for code in codes],
        daily_means,
        color=[SEASON_COLORS[code - 1] for code in codes],
        width=0.6,
    )
    ax.bar_label(
        bars,
        labels=[f"{value:,.0f}".replace(",", " ") for value in daily_means],
        padding=4,
    )
    ax.set_ylim(0, max(daily_means) * 1.15)
    save(fig, path)


def plot_distribution(rows, path):
    fig, ax = chart("Распределение числа аренд за день", "Аренды за день", "Число дней")
    ax.hist([row["rentals"] for row in rows], bins=16, color=TEAL, edgecolor="white")
    save(fig, path)


def plot_temperature(rows, path):
    fig, ax = chart(
        "Температура и число аренд",
        "Нормированная температура",
        "Аренды за день",
    )
    ax.scatter(
        [row["temperature"] for row in rows],
        [row["rentals"] for row in rows],
        s=19,
        alpha=0.55,
        color=BLUE,
        edgecolors="none",
    )
    ax.xaxis.set_major_formatter(
        FuncFormatter(lambda value, _: f"{value:.1f}".replace(".", ","))
    )
    save(fig, path)
