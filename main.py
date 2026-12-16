"""Запуск мини-анализатора успеваемости SkyStep."""
import os

from src.analyze import basic_stats, topic_stats
from src.catalog import list_courses, list_topics
from src.load import load_csv, prepare
from src.report import make_plots, text_report


def run(path="data/sample.csv", folder="output"):
    topics = {}
    for course in list_courses():
        for topic in list_topics(course["id"]):
            topics[topic["id"]] = topic["name"]

    raw = load_csv(path)
    data = prepare(raw, topics)
    total = basic_stats(data, "score")
    by_topic = topic_stats(data, topics)
    report = text_report(total, by_topic, len(raw) - len(data))

    make_plots(data, by_topic, folder)
    with open(os.path.join(folder, "report.txt"), "w", encoding="utf-8") as file:
        file.write(report + "\n")
    print(report)
    print(f"\nОтчёт и графики сохранены в папке {folder}.")


if __name__ == "__main__":
    try:
        run()
    except (OSError, KeyError, ValueError) as error:
        raise SystemExit(f"Ошибка при обработке данных: {error}")
