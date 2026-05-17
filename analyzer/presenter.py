from tabulate import tabulate


def render_report_table(videos, headers):
    """Форматирует данные в список списков и выводит таблицу в консоль."""
    if not videos:
        print("\nНет данных для отображения отчета.")
        return

    # Берем значения по ключам из заголовков: "title", "ctr", "retention_rate"
    table_data = [[video[h] for h in headers] for video in videos]

    print(tabulate(table_data, headers=headers, tablefmt="grid"))
