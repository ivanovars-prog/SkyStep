from main import run
from src.report import text_report


def test_equal_means():
    stats = {"min": 70, "mean": 70, "max": 70, "count": 1}
    report = text_report(dict(stats, count=2), {"Git": stats, "Тесты": stats}, 0)
    assert "одинаковый" in report
    assert "повторить" not in report


def test_one_topic():
    stats = {"min": 70, "mean": 70, "max": 70, "count": 1}
    assert "только по одной теме" in text_report(stats, {"Git": stats}, 0)


def test_demo_files(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text("topic_id,score\n1,90\n2,\n2,55\n3,95\n", encoding="utf-8")
    run(path, tmp_path)
    report = (tmp_path / "report.txt").read_text(encoding="utf-8")
    assert "Строк с пропусками: 1" in report
    assert "Количество результатов: 3" in report
    assert "Средний балл: 80.00" in report
    assert "Минимум: 55" in report
    assert "Максимум: 95" in report
    assert "повторить «Совместная работа и код-ревью»" in report
    for name in ["distribution.png", "topics.png"]:
        assert (tmp_path / name).read_bytes().startswith(b"\x89PNG")
