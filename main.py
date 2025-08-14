from typing import Union


def handling_incorrect_action_input(action: str) -> Union[str, int]:
    """Проверяет корректность ответа на основные вопросы. В случае ошибки возвращает сообщение, как исправить"""

    if action == "":
        return "Цифра действия не введена. Попробуйте ещё раз."

    elif action.isdigit() is False:
        return "Цифра действия введена некорректно. Введите только цифру, без дополнительных символов."

    elif int(action) not in [1, 2, 3]:
        return "Цифра действия введена неверно. Введите цифру от 1 до 3."

    else:
        return int(action)


def select_operation() -> int:
    """Выбор операции (получение из hh или файла, очистка файла)"""

    while True:
        main_action: str = input("""Здравствуйте. Что сделать?
Напишите цифру действия:
1. Получить вакансии с hh.ru
2. Получить вакансии из файла
3. Очистить файл с вакансиями""")

        if main_action == "":
            print("Цифра действия не введена. Попробуйте ещё раз.")
            continue

        elif main_action.isdigit() is False:
            print("Цифра действия введена некорректно. Введите только цифру, без дополнительных символов.")
            continue

        elif int(main_action) not in [1, 2, 3]:
            print("Цифра действия введена неверно. Введите цифру от 1 до 3.")
            continue

        else:
            break

    return int(main_action)


def main_question_for_hh_and_file(operation: int) -> dict:
    """Основные вопросы по веткам hh и файла"""
    pass


def input_search_word() -> str:
    """Поисковой запрос"""
    pass


def input_cnt_job() -> int:
    """Кол-во вакансий"""
    pass


def input_filter_words() -> str:
    """Минус-слова"""
    pass


def input_money() -> list[int]:
    """Зарплата"""
    pass


def main() -> None:
    """Функция для запуска программы"""
    operation: int = select_operation()

    if operation in [1, 2]:
        # Получение данных из hh и файла
        main_question: dict = main_question_for_hh_and_file(operation)

        if operation == 1:
            # Вызов класса для работы с hh
            pass

        else:
            # Вызов класса для работы с файлами
            pass

    else:
        # Очистка файла
        pass

    pass


if __name__ == "__main__":
    main()
