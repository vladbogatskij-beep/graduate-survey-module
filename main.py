import logging
from exporter import DEFAULT_EXCEL_FILE, DEFAULT_FILE, save_response
from survey import collect_survey_response

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def run():
    try:
        response = collect_survey_response()
        save_response(response)
        print(
            f"\nОтветы успешно сохранены в таблицы:\n"
            f"- Excel: {DEFAULT_EXCEL_FILE}\n"
            f"- CSV:   {DEFAULT_FILE}"
        )
    except ValueError as exc:
        logging.error("Ошибка валидации данных: %s", exc)
    except OSError as exc:
        logging.error("Ошибка записи в файл (возможно, Excel открыт): %s", exc)


if __name__ == "__main__":
    run()