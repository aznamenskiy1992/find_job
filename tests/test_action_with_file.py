import pytest
from src.action_with_file import JSONFile
import os


def test_init_json_file():
    """Проверяет инициализацию объекта класса JSONFile"""
    filename = "json_data.json"
    init_object = JSONFile(filename)
    assert init_object.filename == os.path.join("/data", filename)
