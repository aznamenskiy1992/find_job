import pytest


@pytest.fixture
def error_message_for_main_action():
    """Фикстура возвращает сообщение об ошибке, когда цифра дейстивия не введена"""
    return "Цифра действия не введена. Попробуйте ещё раз."
