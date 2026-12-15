import pytest

from src.catalog import list_courses, list_topics


def test_list_courses():
    assert list_courses() == [
        {"id": 1, "name": "Git"},
        {"id": 2, "name": "Тестирование ПО"},
    ]


def test_list_topics_for_git():
    assert list_topics(1) == [
        {"id": 1, "name": "Ветки и коммиты"},
        {"id": 2, "name": "Совместная работа и код-ревью"},
    ]


def test_course_with_one_topic():
    assert list_topics(2) == [
        {"id": 3, "name": "Модульные тесты на pytest"},
    ]


def test_missing_course():
    with pytest.raises(KeyError):
        list_topics(99)
