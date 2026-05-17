import pytest
from analyzer.analyzer import make_clickbait_report


def test_make_clickbait_report_success():
    """Фильтрация и сортировка валидных данных."""
    # Подготавливаем искусственные входные данные
    mock_raw_rows = [
        {
            "title": "Видео 1 (Не кликбейт: CTR низкий)",
            "ctr": "10.0",
            "retention_rate": "30",
        },
        {
            "title": "Видео 2 (Кликбейт)",
            "ctr": "20.0",
            "retention_rate": "25",
        },
        {
            "title": "Видео 3 (Не кликбейт: Удержание высокое)",
            "ctr": "18.0",
            "retention_rate": "50",
        },
        {
            "title": "Видео 4 (Кликбейт с максимальным CTR)",
            "ctr": "25.0",
            "retention_rate": "15",
        },
    ]

    # Запускаем тестируемую функцию
    result, headers = make_clickbait_report(mock_raw_rows)

    # Проверяем заголовки колонок
    assert headers == ["title", "ctr", "retention_rate"]

    # Должно остаться только 2 видео
    assert len(result) == 2

    # Проверяем сортировку по убыванию CTR (сначала Видео 4 с CTR 25.0, затем Видео 2 с 20.0)
    assert result[0]["title"] == "Видео 4 (Кликбейт с максимальным CTR)"
    assert result[1]["title"] == "Видео 2 (Кликбейт)"


def test_make_clickbait_report_empty():
    """Тест: Обработка пустого списка данных."""
    result, headers = make_clickbait_report([])
    assert result == []
    assert len(headers) == 3


def test_make_clickbait_report_invalid_data():
    """Тест: Устойчивость к битым данным (строки вместо чисел, отсутствие ключей)."""
    mock_bad_rows = [
        {
            "title": "Битые данные 1",
            "ctr": "слово_вместо_числа",
            "retention_rate": "30",
        },
        {"title": "Пропущенный ключ", "ctr": "20.0"},
    ]

    result, headers = make_clickbait_report(mock_bad_rows)
    # Функция должна безопасно пропустить некорректные строки и вернуть пустой список
    assert result == []
