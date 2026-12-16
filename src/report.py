"""Текстовый отчёт и два графика успеваемости."""
import os

import matplotlib.pyplot as plt


def text_report(total, by_topic, skipped):
    lines = [
        "Результаты по темам SkyStep",
        f"Строк с пропусками: {skipped}",
        f"Количество результатов: {total['count']}",
        f"Средний балл: {total['mean']:.2f}",
        f"Минимум: {total['min']:g}",
        f"Максимум: {total['max']:g}",
        "",
        "Средний балл по темам",
    ]
    for name, stats in by_topic.items():
        lines.append(f"{name}: {stats['mean']:.2f} (работ: {stats['count']})")

    lowest = min(stats["mean"] for stats in by_topic.values())
    highest = max(stats["mean"] for stats in by_topic.values())
    if len(by_topic) == 1:
        conclusion = "Есть результаты только по одной теме. Сравнить темы пока нельзя."
    elif lowest == highest:
        conclusion = "Средний балл по всем темам одинаковый."
    else:
        names = [name for name, stats in by_topic.items() if stats["mean"] == lowest]
        conclusion = (
            f"Сначала стоит повторить «{'», «'.join(names)}». "
            "Разница между наибольшим и наименьшим средним баллом "
            f"равна {highest - lowest:g}."
        )
    return "\n".join(lines) + "\n\n" + conclusion


def make_plots(data, by_topic, folder):
    """Сохраняет распределение баллов и сравнение тем в шкале от 0 до 100."""
    os.makedirs(folder, exist_ok=True)
    plt.switch_backend("Agg")
    plt.figure(figsize=(8, 4))
    plt.hist(data["score"], bins=range(0, 101, 10), color="#316a83", edgecolor="white")
    plt.title("Распределение баллов")
    plt.xlabel("Баллы за работу")
    plt.ylabel("Количество работ")
    plt.xticks(range(0, 101, 10))
    plt.locator_params(axis="y", integer=True)
    plt.tight_layout()
    plt.savefig(os.path.join(folder, "distribution.png"), dpi=150)
    plt.close()

    means = [stats["mean"] for stats in by_topic.values()]
    plt.figure(figsize=(9, 3.5))
    bars = plt.barh(list(by_topic), means, color="#316a83", height=0.56)
    for bar, mean in zip(bars, means):
        y = bar.get_y() + bar.get_height() / 2
        if mean < 20:
            plt.text(mean + 1, y, f"{mean:.2f}", va="center")
        else:
            plt.text(mean - 2, y, f"{mean:.2f}", va="center", ha="right", color="white")
    plt.xlim(0, 100)
    plt.title("Средний балл по темам")
    plt.xlabel("Баллы из 100")
    plt.tight_layout()
    plt.savefig(os.path.join(folder, "topics.png"), dpi=150)
    plt.close()
