from typing import Union


def handling_incorrect_action_input(action: str, correct_answers: list[int]) -> Union[str, int]:
    """Проверяет корректность ответа на основные вопросы. В случае ошибки возвращает сообщение, как исправить"""

    if action == "":
        return "Цифра действия не введена. Попробуйте ещё раз."

    elif action.isdigit() is False:
        return "Цифра действия введена некорректно. Введите только цифру, без дополнительных символов."

    elif int(action) not in correct_answers:
        return f"Цифра действия введена неверно. Введите цифру от {min(correct_answers)} до {max(correct_answers)}."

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

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2, 3])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    return main_action_int


def main_question_for_hh_and_file(operation: int) -> dict:
    """Основные вопросы по веткам hh и файла"""
    filters: dict = {
        "Поисковой запрос": None,
        "Кол-во вакансий": None,
        "Минус слова": None,
        "Мин з/п": None,
        "Макс з/п": None,
        "Запись в файл": None,
    }

    search_word: Union[str, None] = input_search_word()
    if search_word is not None:
        filters["Поисковой запрос"] = search_word

    cnt_job: Union[int, None] = input_cnt_job()
    if cnt_job is not None:
        filters["Кол-во вакансий"] = cnt_job

    filter_words: Union[str, None] = input_filter_words()
    if filter_words is not None:
        filters["Минус слова"] = filter_words

    money: Union[dict, None] = input_money()
    if money is not None:
        filters["Мин з/п"] = money["min"]
        filters["Макс з/п"] = money["max"]

    if operation == 1:
        file_write: Union[bool, None] = add_in_file()
        if file_write is not None:
            filters["Запись в файл"] = file_write

    return filters


def input_search_word() -> Union[str, None]:
    """Поисковой запрос"""
    while True:
        main_action: str = input("""Какие вакансии показать?
Напишите цифру действия:
1. Все
2. Укажу поисковой запрос""")

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    if main_action_int == 2:
        while True:
            filter_value: str = input("Введите поисковой запрос")

            if filter_value == "":
                print("Поисковой запрос не введён. Попробуйте ещё раз.")
                continue

            else:
                break

        return filter_value

    return None


def input_cnt_job() -> Union[int, None]:
    """Кол-во вакансий"""
    while True:
        main_action: str = input("""Показать все вакансии?
Напишите цифру действия:
1. Да, все
2. Нет, укажу сколько показывать""")

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    if main_action_int == 2:
        while True:
            filter_value: str = input("Cколько вакансий показать? Напишите число")

            if filter_value == "":
                print("Кол-во вакансий не введёно. Попробуйте ещё раз.")
                continue

            elif filter_value.isdigit() is False:
                print("Кол-во вакансий введено некорректно. Введите только цифру, без дополнительных символов.")
                continue

            else:
                break

        return int(filter_value)

    return None


def input_filter_words() -> Union[str, None]:
    """Минус-слова"""
    while True:
        main_action: str = input("""Фильтровать вакансии по минус словам?
Напишите цифру действия:
1. Да, укажу минус слова
2. Нет""")

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    if main_action_int == 1:
        while True:
            filter_value: str = input("Укажите минус слова через запятую")

            if filter_value == "":
                print("Минус слова не введёны. Попробуйте ещё раз.")
                continue

            else:
                break

        return filter_value

    return None


def input_money() -> Union[dict, None]:
    """Зарплата"""
    while True:
        main_action: str = input("""Фильтровать вакансии по заработанной плате?
Напишите цифру действия:
1. Да, укажу диапазон зарплаты
2. Нет, показать все""")

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    if main_action_int == 1:
        while True:
            filter_value: str = input("Укажите диапазон заработанной платы через тире, например 10000-150000")

            if filter_value == "":
                print("Заработанная плата не введёна. Попробуйте ещё раз.")
                continue

            elif "-" not in filter_value:
                print("Заработанная плата введена некорректно. Введите цифры через тире, без пробелов")
                continue

            elif filter_value.split("-")[0].isdigit() is False or filter_value.split("-")[-1].isdigit() is False:
                print("Заработанная плата введена некорректно. Введённое значение должно содержать только цифры и тире")
                continue

            else:
                break

        divide_money: list = filter_value.split("-")
        return {
            "min": int(divide_money[0]),
            "max": int(divide_money[-1]),
        }

    return None


def add_in_file() -> Union[bool, None]:
    """Необходимость записи в файл"""
    while True:
        main_action: str = input("""Записать новые вакансии в файл?
Напишите цифру действия:
1. Да, записать
2. Нет""")

        main_action_int: Union[str, int] = handling_incorrect_action_input(main_action, [1, 2])

        if isinstance(main_action_int, str):
            print(main_action_int)
            continue

        elif isinstance(main_action_int, int):
            break

    if main_action_int == 1:
        return True

    return None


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

    return None


if __name__ == "__main__":
    main()
