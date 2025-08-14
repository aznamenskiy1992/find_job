import pytest

from unittest.mock import patch

from main import select_operation


# Тестируем ф-цию select_operation()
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


@pytest.mark.parametrize(
    "input_value, error_message",
    [
        (
            ["", "1"],
            "Цифра действия не введена. Попробуйте ещё раз."
        ),
        (
            ["abc2", "2"],
            "Цифра действия введена некорректно. Введите только цифру, без дополнительных символов."
        ),
        (
            ["4", "3"],
            "Цифра действия введена неверно. Введите цифру от 1 до 3."
        ),
    ]
)
def test_not_selected_operation(input_value, error_message, capsys):
    """Тестирует кейс, когда операции введены некорректно"""
    with patch("builtins.input", side_effect=input_value) as mock_input:
        result = select_operation()

    assert result == int(input_value[-1])
    assert mock_input.call_count == 2

    captured = capsys.readouterr()
    assert captured.out.strip().split("\n")[0] == error_message
