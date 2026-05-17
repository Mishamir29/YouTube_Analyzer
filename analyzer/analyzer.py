def make_clickbait_report(raw_rows):
    """Фильтрует и сортирует данные для отчета 'clickbait'."""
    filtered_videos = []

    for row in raw_rows:
        try:
            # Извлекаем данные и переводим CTR и удержание в числа с плавающей точкой
            title = row["title"]
            ctr = float(row["ctr"])
            retention = float(row["retention_rate"])

            # Строгое условие из ТЗ: ctr > 15 и retention_rate < 40
            if ctr > 15.0 and retention < 40.0:
                filtered_videos.append(
                    {"title": title, "ctr": ctr, "retention_rate": retention}
                )
        except (ValueError, TypeError, KeyError):
            # Если в ячейке не число или нет нужного ключа — безопасно пропускаем строку
            continue

    # Сортировка по убыванию CTR
    sorted_videos = sorted(filtered_videos, key=lambda x: x["ctr"], reverse=True)

    # Возвращаем подготовленные данные и заголовки для таблицы
    headers = ["title", "ctr", "retention_rate"]
    return sorted_videos, headers


# Реестр отчетов
REPORT_REGISTRY = {
    "clickbait": make_clickbait_report,
}
