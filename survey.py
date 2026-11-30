from datetime import datetime

FIELDS = [
    "timestamp",
    "full_name",
    "graduation_year",
    "specialty",
    "employed",
    "satisfaction_score",
]

def collect_survey_response():
    print("\n--- Анкета выпускника ---")
    full_name = input("ФИО выпускника: ").strip()
    graduation_year = input("Год выпуска (например, 2026): ").strip()
    specialty = input("Специальность: ").strip()
    employed = input("Трудоустроены по специальности? (Да/Нет): ").strip()
    satisfaction_score = input("Оценка качества обучения (от 1 до 5): ").strip()

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "full_name": full_name,
        "graduation_year": graduation_year,
        "specialty": specialty,
        "employed": employed,
        "satisfaction_score": satisfaction_score,
    }