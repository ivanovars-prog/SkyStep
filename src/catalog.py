def list_courses():
    """Возвращает идентификаторы и названия доступных курсов."""
    return [
        {"id": 1, "name": "Git"},
        {"id": 2, "name": "Тестирование ПО"},
    ]


def list_topics(course_id):
    """Возвращает темы курса. Если курса нет, вызывает KeyError."""
    topics = {
        1: [
            {"id": 1, "name": "Ветки и коммиты"},
            {"id": 2, "name": "Совместная работа и код-ревью"},
        ],
        2: [
            {"id": 3, "name": "Модульные тесты на pytest"},
        ],
    }
    if course_id not in topics:
        raise KeyError(f"Курс не найден: {course_id}")
    return topics[course_id]
