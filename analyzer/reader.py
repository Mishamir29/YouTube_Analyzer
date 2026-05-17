import csv
import sys


def read_csv_files(file_paths):
    """Построчно читает данные из списка CSV-файлов."""
    for path in file_paths:
        try:
            # Открываем файл в режиме чтения ('r') с кодировкой UTF-8 для поддержки кириллицы
            with open(path, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                # Проверяем, что в файле есть все три обязательные колонки
                required_fields = {"title", "ctr", "retention_rate"}
                if not required_fields.issubset(reader.fieldnames or []):
                    print(
                        f"Ошибка: В файле {path} отсутствуют необходимые колонки.",
                        file=sys.stderr,
                    )
                    continue

                # Читаем файл строка за строкой, делаем это без особой нагрузки памяти
                for row in reader:
                    yield row

        except FileNotFoundError:
            # Если файла нет на диске, выводим ошибку в поток stderr и идем дальше
            print(f"Ошибка: Файл {path} не найден.", file=sys.stderr)
        except Exception as e:
            # Ловим любые другие ошибки чтения
            print(f"Ошибка при чтении файла {path}: {e}", file=sys.stderr)
