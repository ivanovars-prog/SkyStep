"""Тесты модуля расчёта статистики."""
import pandas as pd
import pytest

from src.analyze import basic_stats, topic_stats


def test_basic_stats_simple():
    data = pd.DataFrame({"x": [2, 4, 6]})
    r = basic_stats(data, "x")
    assert r["mean"] == 4
    assert r["min"] == 2
    assert r["max"] == 6
    assert r["count"] == 3


def test_basic_stats_missing_column():
    data = pd.DataFrame({"x": [1, 2]})
    with pytest.raises(KeyError):
        basic_stats(data, "y")


def test_different_numbers_of_results():
    data = pd.DataFrame({"topic_id": [1, 1, 2], "score": [60, 90, 30]})
    topics = topic_stats(data, {1: "Git", 2: "Тесты", 3: "Без оценок"})
    assert len(topics) == 2
    assert topics["Git"]["mean"] == 75
    assert topics["Тесты"]["count"] == 1
    assert basic_stats(data, "score")["mean"] == 60
