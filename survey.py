import logging
from datetime import datetime

logger = logging.getLogger(__name__)

FIELDS = [
    "timestamp",
    "full_name",
    "graduation_year",
    "specialty",
    "employed",
    "satisfaction_score",
]

def validate_response(data):
    if not data.get("full_name"):
        raise ValueError("Поле 'ФИО' не может быть пустым.")

    year = int(data.get("graduation_year", 0))
    if year < 1990 or year > datetime.now().year + 1:
        raise ValueError(f"Некорректный год выпуска: {year}")

    score = int(data.get("satisfaction_score", 0))
    if score < 1 or score > 5:
        raise ValueError("Оценка качества обучения должна быть от 1 до 5.")

    return True

def collect_survey_response():
    print("\n--- Анкета выпускника ---")
    data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "full_name": input("ФИО выпускника: ").strip(),
        "graduation_year": input("Год выпуска (например, 2026): ").strip(),
        "specialty": input("Специальность: ").strip(),
        "employed": input("Трудоустроены по специальности? (Да/Нет): ").strip(),
        "satisfaction_score": input("Оценка качества обучения (от 1 до 5): ").strip(),
    }
    validate_response(data)
    logger.info("Анкета успешно прошла валидацию для: %s", data["full_name"])
    return data