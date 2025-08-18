import pytest
from src.action_with_file import JSONFile
import os
import json


def test_init_json_file(object_json_file):
    """Проверяет инициализацию объекта класса JSONFile"""
    init_object = object_json_file
    assert init_object.filename == os.path.join("/data", "json_data.json")


def test_get_data_from_json():
    """Проверяет корректность прочтения JSON файла"""

