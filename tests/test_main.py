import pytest

from unittest.mock import patch

from main import handling_incorrect_action_input, select_operation, input_search_word, input_cnt_job, input_filter_words, input_money, add_in_file, main_question_for_hh_and_file


# Тестируем ф-цию handling_incorrect_action_input()
@pytest.mark.parametrize(
    "input_value, error_message",
    [
        (
            "",
            "Цифра действия не введена. Попробуйте ещё раз."
        ),
        (
            "abc2",
            "Цифра действия введена некорректно. Введите только цифру, без дополнительных символов."
        ),
        (
            "4",
            "Цифра действия введена неверно. Введите цифру от 1 до 3."
        ),
    ]
)
def test_incorrect_selected_operation(input_value, error_message):
    """Тестирует кейс, когда операции введены некорректно"""
    with patch("builtins.input", return_value=input_value):
        result = handling_incorrect_action_input(input_value, [1, 2, 3])

    assert result == error_message


@pytest.mark.parametrize(
    "operation",
    ["1", "2", "3"]
)
def test_correct_selected_operation(operation):
    """Тестирует успешный выбор операции"""
    with patch("builtins.input", return_value=operation):
        result = handling_incorrect_action_input(operation, [1, 2, 3])

    assert result == int(operation)


# Тестируем select_operation()
def test_incorrect_selected_main_operation(capsys, error_message_for_main_action):
    """Тестирует кейс, когда основное действие введено некорректно"""
    input_values = ["", "1"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = select_operation()

    assert result == int(input_values[-1])
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


# Тестируем input_search_word()
def test_incorrect_selected_search_word(capsys, error_message_for_main_action):
    """Тестирует кейс, когда ответ на основной вопрос по поисковому запросу введён некорректно"""
    input_values = ["", "1"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_search_word()

    assert result is None
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


def test_correct_input_search_word():
    """Тестирует кейс, когда поисковой запрос введён корректно"""
    input_values = ["2", "поисковой запрос"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_search_word()

    assert result == input_values[-1]
    assert mock_input.call_count == 2


def test_not_input_search_word(capsys):
    """Тестирует кейс, когда поисковой запрос не введён"""
    input_values = ["2", "", "поисковой запрос"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_search_word()

    assert result == input_values[-1]
    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Поисковой запрос не введён. Попробуйте ещё раз."


# Тестируем input_cnt_job()
def test_incorrect_selected_cnt_job(capsys, error_message_for_main_action):
    """Тестирует кейс, когда ответ на основной вопрос по кол-ву вакансий введён некорректно"""
    input_values = ["", "1"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_cnt_job()

    assert result is None
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


def test_correct_input_cnt_job():
    """Тестирует кейс, когда кол-во вакансий введёно корректно"""
    input_values = ["2", "25"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_cnt_job()

    assert result == int(input_values[-1])
    assert mock_input.call_count == 2


def test_not_input_cnt_job(capsys):
    """Тестирует кейс, когда кол-во вакансий не введёно"""
    input_values = ["2", "", "25"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_cnt_job()

    assert result == int(input_values[-1])
    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Кол-во вакансий не введёно. Попробуйте ещё раз."


def test_incorrect_input_cnt_job(capsys):
    """Тестирует кейс, когда кол-во вакансий не конвертируется в число"""
    input_values = ["2", "abc25", "25"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_cnt_job()

    assert result == int(input_values[-1])
    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Кол-во вакансий введено некорректно. Введите только цифру, без дополнительных символов."


# Тестируем input_filter_words()
def test_incorrect_selected_filter_words(capsys, error_message_for_main_action):
    """Тестирует кейс, когда ответ на основной вопрос по минус словам введён некорректно"""
    input_values = ["", "2"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_filter_words()

    assert result is None
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


def test_not_input_filter_words(capsys):
    """Тестирует кейс, когда минус слова не введёны"""
    input_values = ["1", "", "аналитик, ux"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_filter_words()

    assert result == input_values[-1]
    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Минус слова не введёны. Попробуйте ещё раз."


# Тестируем input_money()
def test_incorrect_selected_money(capsys, error_message_for_main_action):
    """Тестирует кейс, когда ответ на основной вопрос про деньги введён некорректно"""
    input_values = ["", "2"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = input_money()

    assert result is None
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


def test_correct_input_money():
    """Тестирует кейс, когда деньги введены корректно"""
    input_values = ["1", "10000-100000"]

    with patch("builtins.input", side_effect=input_values):
        result = input_money()

    assert result == {
        "min": int(input_values[-1].split("-")[0]),
        "max": int(input_values[-1].split("-")[-1]),
    }


def test_not_input_money(capsys):
    """Тестирует кейс, когда деньги не введёны"""
    input_values = ["1", "", "10000-100000"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        input_money()

    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Заработанная плата не введёна. Попробуйте ещё раз."


def test_cant_get_min_max_money(capsys):
    """Тестирует кейс, когда деньги не распарсиваются на min и max"""
    input_values = ["1", "10000$100000", "10000-100000"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        input_money()

    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Заработанная плата введена некорректно. Введите цифры через тире, без пробелов"


def test_cant_convert_int_money(capsys):
    """Тестирует кейс, когда деньги не конвертируются в int"""
    input_values = ["1", "10000abs-sdsd100000", "10000-100000"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        input_money()

    assert mock_input.call_count == 3

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == "Заработанная плата введена некорректно. Введённое значение должно содержать только цифры и тире"


# Тестируем add_in_file()
@pytest.mark.parametrize(
    "input_value, expected_value",
    [
        ("1", True),
        ("2", None)
    ]
)
def test_correct_add_in_file(input_value, expected_value):
    """Тестирует кейс, когда ответ на вопрос про запись в файл введён корректно"""
    with patch("builtins.input", return_value=input_value):
        result = add_in_file()

    assert result == expected_value


def test_incorrect_add_in_file(capsys, error_message_for_main_action):
    """Тестирует кейс, когда ответ на основной вопрос про запись в файл введён некорректно"""
    input_values = ["", "1"]

    with patch("builtins.input", side_effect=input_values) as mock_input:
        add_in_file()

    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message_for_main_action


# Тестируем main_question_for_hh_and_file()
@pytest.mark.parametrize(
    "main_action, input_values, expected_values, call_count",
    [
        # Ветка hh, без фильтров
        (
            1,
            ["1", "1", "2", "2", "2"],
            {
                "Поисковой запрос": None,
                "Кол-во вакансий": None,
                "Минус слова": None,
                "Мин з/п": None,
                "Макс з/п": None,
                "Запись в файл": None,
            },
            5
        ),
        # Ветка файл, без фильтров
        (
            2,
            ["1", "1", "2", "2"],
            {
                "Поисковой запрос": None,
                "Кол-во вакансий": None,
                "Минус слова": None,
                "Мин з/п": None,
                "Макс з/п": None,
                "Запись в файл": None,
            },
            4
        ),
        # Ветка hh, с фильтрами
        (
            1,
            ["2", "аналитик", "2", "25", "1", "мебель, кровати", "1", "10000-250000", "1"],
            {
                "Поисковой запрос": "аналитик",
                "Кол-во вакансий": 25,
                "Минус слова": "мебель, кровати",
                "Мин з/п": 10000,
                "Макс з/п": 250000,
                "Запись в файл": True,
            },
            9
        ),
        # Ветка файл, с фильтрами
        (
            2,
            ["2", "аналитик", "2", "25", "1", "мебель, кровати", "1", "10000-250000"],
            {
                "Поисковой запрос": "аналитик",
                "Кол-во вакансий": 25,
                "Минус слова": "мебель, кровати",
                "Мин з/п": 10000,
                "Макс з/п": 250000,
                "Запись в файл": None,
            },
            8
        ),
    ]
)
def test_correct_input_filters(main_action, input_values, expected_values, call_count):
    """Тестирует кейс, когда ответы на вопросы введены корректно"""
    with patch("builtins.input", side_effect=input_values) as mock_input:
        result = main_question_for_hh_and_file(main_action)

    assert result == expected_values
    assert mock_input.call_count == call_count
