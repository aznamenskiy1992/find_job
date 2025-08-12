from typing import Union


def select_action() -> int:
    """Выбор основного действия"""
    while True:
        action: str = input("""Здравствуйте. Что сделать?
Напишите цифру действия:
1. Получить вакансии с hh.ru
2. Получить вакансии из файла
3. Очистить файл с вакансиями""")

        if action is "":
            print("Вы не ввели цифру действия. Попробуйте ещё раз.")
            continue
        elif action.isdigit() is False:
            print("Цифра введена неверно. Введите только цифру без дополнительных символов.")
            continue
        elif int(action) > 3:
            print("Вы ввели неверную цифру. Введите цифру от 1 до 3.")
            continue
        else:
            break

    return int(action)


def options_for_getting_file_from_hh_or_file(action: int) -> Union[str, int]:
    """Настройка получения данных из hh или файла"""
    pass


def main():
    """Функция для запуска программы"""
    pass


if __name__ == "__main__":
    main()
