"""Модуль экспорта результатов анкетирования выпускников в CSV/Excel."""

import csv
import logging
import os
from typing import Dict

from survey import FIELDS

logger = logging.getLogger(__name__)
DEFAULT_FILE = "graduates_survey.csv"


def save_response_to_csv(
    response: Dict[str, str], filepath: str = DEFAULT_FILE
) -> None:
    """Сохраняет словарь с ответами выпускника в общую CSV-таблицу."""
    file_exists = os.path.exists(filepath)
    with open(filepath, mode="a", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, delimiter=";")
        if not file_exists:
            writer.writeheader()
        writer.writerow(response)
    logger.info("Запись успешно добавлена в %s", filepath)