"""Описательная статистика и срез массива NumPy."""

import numpy as np


def numpy_summary(rows):
    rentals = np.array([row["rentals"] for row in rows])
    average = rentals.mean()
    above_average = rentals[rentals > average]

    table = np.array([(row["temperature"], row["rentals"]) for row in rows])
    preview = np.array2string(table[:3, :2], precision=6, suppress_small=True)

    return [
        "NumPy",
        f"Форма массива аренд: {rentals.shape}",
        f"Среднее: {average:.2f}",
        f"Максимум: {rentals.max()}",
        f"Дней строго выше среднего: {len(above_average)}",
        f"Форма таблицы (температура, аренды): {table.shape}",
        "Первые 3 строки и 2 столбца:",
        preview,
    ]
