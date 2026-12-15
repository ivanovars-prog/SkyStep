"""Тесты модуля загрузки и очистки данных."""
import pandas as pd
import pytest

from src.load import clean, prepare


def test_clean_removes_nan():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert len(result) == 2
    assert result["x"].tolist() == [1.0, 3.0]


def test_clean_resets_index():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert list(result.index) == [0, 1]


def test_score_limits():
    data = pd.DataFrame({"topic_id": [1, 1], "score": [0, 100]})
    assert prepare(data, {1: "Git"})["score"].tolist() == [0, 100]


def test_empty_result():
    with pytest.raises(ValueError):
        prepare(pd.DataFrame({"topic_id": [1], "score": [None]}), {1: "Git"})


def test_wrong_topic():
    with pytest.raises(ValueError):
        prepare(pd.DataFrame({"topic_id": [99], "score": [80]}), {1: "Git"})


def test_invalid_score():
    for score in [-1, 101, "текст"]:
        with pytest.raises(ValueError):
            prepare(pd.DataFrame({"topic_id": [1], "score": [score]}), {1: "Git"})
