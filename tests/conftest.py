import pytest
from src.action_with_file import JSONFile
import os


@pytest.fixture
def error_message_for_main_action():
    """Фикстура возвращает сообщение об ошибке, когда цифра дейстивия не введена"""
    return "Цифра действия не введена. Попробуйте ещё раз."


@pytest.fixture
def object_json_file():
    """Возвращает объекта класса JSONFile"""
    return JSONFile("json_data.json")


@pytest.fixture
def path_to_file():
    """Фозвращает путь до JSON файла"""
    return os.path.join(os.path.dirname(__file__), "..", "data", "json_data.json")