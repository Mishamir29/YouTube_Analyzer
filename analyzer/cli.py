import argparse
from analyzer.analyzer import REPORT_REGISTRY
from analyzer.presenter import render_report_table
from analyzer.reader import read_csv_files


def parse_arguments():
    """Настраивает argparse и считывает параметры."""
    parser = argparse.ArgumentParser(
        description="CLI приложение для обработки CSV-файлов метрик YouTube."
    )

    # Параметр --files принимает 1 или более путей к файлам
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к одному или нескольким CSV-файлам",
    )

    # Параметр --report динамически берет доступные варианты из нашего REPORT_REGISTRY
    parser.add_argument(
        "--report",
        required=True,
        choices=list(REPORT_REGISTRY.keys()),
        help="Название генерируемого отчета",
    )

    return parser.parse_args()


def main():
    """Координирует работу всего приложения."""
    args = parse_arguments()

    # Читаем сырые строки из переданных файлов
    raw_data_stream = read_csv_files(args.files)

    # Извлекаем нужную функцию анализа из реестра по имени отчета
    analyze_function = REPORT_REGISTRY[args.report]

    # Передаем поток данных в функцию анализа и получаем результат
    report_data, headers = analyze_function(raw_data_stream)

    # Передаем результат в presenter для отрисовки в консоли
    render_report_table(report_data, headers)
