import pytest

from unittest.mock import patch

from main import select_operation


# Тестируем ф-цию select_operation()
@pytest.mark.parametrize(
    "operation",
    [1, 2, 3]
)
def test_select_operation(operation):
    """Тестирует успешный выбор операции"""
    with patch("builtins.input", return_value=operation) as mock_input:
        result = select_operation()

    assert result == operation
    assert mock_input.call_count == 1
