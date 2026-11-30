import logging
from survey import collect_survey_response
from exporter import save_response_to_csv, DEFAULT_FILE

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def run():
    try:
        response = collect_survey_response()
        save_response_to_csv(response)
        print(f"\nОтветы успешно сохранены в таблицу: {DEFAULT_FILE}")
    except ValueError as exc:
        logging.error("Ошибка валидации данных: %s", exc)
    except OSError as exc:
        logging.error("Ошибка записи в файл: %s", exc)

if __name__ == "__main__":
    run()