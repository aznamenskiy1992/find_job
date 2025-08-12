import pytest
from unittest.mock import patch

from main import select_action, options_for_getting_file_from_hh_or_file, main


@patch("builtins.input")
@pytest.mark.parametrize(
    "input_values",
    [
        "1", "2", "3"
    ]
)
def test_main_action_input_correct(mock_input, input_values):
    """Тестирует кейс, когда цифра основного действия корректна"""
    mock_input.return_value = input_values

    result = select_action()

    assert result == int(input_values)


@pytest.mark.parametrize(
    "input_values, consol_message",
    [
        (
            ["", "1"], "Вы не ввели цифру действия. Попробуйте ещё раз."
        ),
        (
            ["1abc", "2"], "Цифра введена неверно. Введите только цифру без дополнительных символов."
        ),
        (
            ["4", "3"], "Вы ввели неверную цифру. Введите цифру от 1 до 3."
        ),
    ]
)
def test_main_action_is_none(input_values, consol_message, capsys):
    """Тестирует кейс, когда действие указано неверно"""
    with patch("builtins.input", side_effect = input_values) as mock_input:
        select_action()
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.split("\n")[0].strip() == consol_message
