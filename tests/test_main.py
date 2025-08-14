import pytest

from unittest.mock import patch

from main import handling_incorrect_action_input, select_operation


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
        result = handling_incorrect_action_input(input_value)

    assert result == error_message


@pytest.mark.parametrize(
    "operation",
    ["1", "2", "3"]
)
def test_select_operation(operation):
    """Тестирует успешный выбор операции"""
    with patch("builtins.input", return_value=operation) as mock_input:
        result = select_operation()

    assert result == int(operation)
    assert mock_input.call_count == 1
