import pytest
from src.action_with_file import JSONFile
import os
import json


def test_init_json_file(object_json_file):
    """Проверяет инициализацию объекта класса JSONFile"""
    try:
        object_json_file
    except Exception:
        assert False


def test_get_data_from_json(object_json_file, path_to_file):
    """Проверяет корректность прочтения JSON файла"""
    test_data = {"test": "test"}

    with open(path_to_file, "w") as f:
        json.dump(test_data, f)

    assert len(object_json_file.get_data_from_file()) != 0

    with open(path_to_file, "w") as f:
        pass

