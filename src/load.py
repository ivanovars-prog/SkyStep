"""Загрузка и очистка данных."""
import pandas as pd


def load_csv(path):
    """Читает CSV-файл и возвращает таблицу данных (DataFrame)."""
    return pd.read_csv(path)


def clean(data):
    """Удаляет строки с пропусками и сбрасывает индекс."""
    return data.dropna().reset_index(drop=True)


def prepare(data, topics):
    """Проверяет номера тем и баллы после удаления пропусков."""
    for column in ["topic_id", "score"]:
        if column not in data.columns:
            raise KeyError(f"Столбец не найден: {column}")
    rows = clean(data[["topic_id", "score"]])
    if len(rows) == 0:
        raise ValueError("Нет полных строк с результатами.")
    for column in ["topic_id", "score"]:
        rows[column] = pd.to_numeric(rows[column], errors="coerce")
    if not rows["topic_id"].isin(topics).all():
        raise ValueError("В файле есть номер темы, которого нет в каталоге.")
    if not rows["score"].between(0, 100).all():
        raise ValueError("Балл должен быть числом от 0 до 100.")
    return rows
