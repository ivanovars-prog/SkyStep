"""Расчёт статистики по данным."""


def basic_stats(data, column):
    """Возвращает среднее, минимум, максимум и количество по столбцу.

    При отсутствии столбца поднимает KeyError.
    """
    if column not in data.columns:
        raise KeyError(f"Столбец не найден: {column}")
    values = data[column]
    return {
        "mean": float(values.mean()),
        "min": float(values.min()),
        "max": float(values.max()),
        "count": int(values.count()),
    }


def topic_stats(data, topics):
    """Считает показатели только для тем, по которым есть результаты."""
    result = {}
    for topic_id, name in topics.items():
        rows = data[data["topic_id"] == topic_id]
        if len(rows) > 0:
            result[name] = basic_stats(rows, "score")
    return result
