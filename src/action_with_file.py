import json
from abc import ABC, abstractmethod
import os


class File(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def get_data_from_file(self):
        """Получение данных из файла"""
        pass

    @abstractmethod
    def clear_file(self):
        """Очистка файла"""
        pass


class JSONFile(File):
    """Класс для работы с JSON файлами"""

    def __init__(self, filename):
        """Инициализация класса"""
        self.filename = os.path.join(os.path.dirname(__file__), "..", "data", filename)

    def get_data_from_file(self):
        with open(self.filename, "r") as f:
            data: dict = json.load(f)

        return data

    def clear_file(self):
        data = self.get_data_from_file()

        if data != {}:
            with open(self.filename, "w") as f:
                json.dump({}, f)

            print("JSON файл очищен")

        print("Файл пустой")
