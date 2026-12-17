"""Модуль экспорта результатов анкетирования выпускников в CSV и Excel."""

import csv
import logging
import os
from typing import Dict

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from survey import FIELDS

logger = logging.getLogger(__name__)

DEFAULT_FILE = "graduates_survey.csv"
DEFAULT_EXCEL_FILE = "graduates_survey.xlsx"

HEADERS_RU = {
    "timestamp": "Дата и время",
    "full_name": "ФИО выпускника",
    "graduation_year": "Год выпуска",
    "specialty": "Специальность",
    "employed": "Трудоустроен по спец.",
    "satisfaction_score": "Оценка обучения (1-5)",
}

HEADER_FILL = PatternFill(
    start_color="1F4E78", end_color="1F4E78", fill_type="solid"
)
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
CELL_FONT = Font(name="Calibri", size=11)
THIN_SIDE = Side(style="thin", color="BFBFBF")
CELL_BORDER = Border(
    left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE
)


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
    logger.info("Запись успешно добавлена в CSV: %s", filepath)


def _create_summary_sheet(workbook: Workbook) -> None:
    """Создаёт лист со сводной статистикой на основе формул Excel."""
    summary = workbook.create_sheet(title="Сводка")
    summary.append(["Показатель", "Значение"])

    for col in range(1, 3):
        cell = summary.cell(row=1, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = CELL_BORDER

    rows = [
        ("Всего заполнено анкет", "=COUNTA('Анкеты'!B2:B10000)", "0"),
        (
            "Средняя оценка качества обучения",
            "=IFERROR(AVERAGE('Анкеты'!F2:F10000), 0)",
            "0.00",
        ),
        (
            "Трудоустроено по специальности",
            "=COUNTIF('Анкеты'!E2:E10000, \"Да\")",
            "0",
        ),
        (
            "Доля трудоустроенных",
            "=IFERROR(COUNTIF('Анкеты'!E2:E10000, \"Да\")"
            "/COUNTA('Анкеты'!B2:B10000), 0)",
            "0.0%",
        ),
    ]

    for row_idx, (label, formula, num_format) in enumerate(rows, start=2):
        cell_label = summary.cell(row=row_idx, column=1, value=label)
        cell_val = summary.cell(row=row_idx, column=2, value=formula)

        cell_label.font = CELL_FONT
        cell_label.border = CELL_BORDER
        cell_val.font = Font(name="Calibri", size=11, bold=True)
        cell_val.border = CELL_BORDER
        cell_val.alignment = Alignment(horizontal="center")
        cell_val.number_format = num_format

    summary.column_dimensions["A"].width = 36
    summary.column_dimensions["B"].width = 18


def _autofit_columns(worksheet) -> None:
    """Подбирает ширину столбцов под содержимое, чтобы не было '####'."""
    for col_idx, column_cells in enumerate(worksheet.columns, start=1):
        max_len = max(
            (len(str(cell.value)) for cell in column_cells if cell.value is not None),
            default=10,
        )
        col_letter = get_column_letter(col_idx)
        worksheet.column_dimensions[col_letter].width = max(max_len + 4, 14)


def save_response_to_excel(
    response: Dict[str, str], filepath: str = DEFAULT_EXCEL_FILE
) -> None:
    """Сохраняет ответы выпускника в оформленный Excel-файл (.xlsx)."""
    if os.path.exists(filepath):
        workbook = load_workbook(filepath)
        worksheet = (
            workbook["Анкеты"] if "Анкеты" in workbook.sheetnames else workbook.active
        )
    else:
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Анкеты"

        headers = [HEADERS_RU[field] for field in FIELDS]
        worksheet.append(headers)
        for col in range(1, len(headers) + 1):
            cell = worksheet.cell(row=1, column=col)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = CELL_BORDER

        worksheet.freeze_panes = "A2"
        _create_summary_sheet(workbook)

    row_values = [
        response["timestamp"],
        response["full_name"],
        int(response["graduation_year"]),
        response["specialty"],
        response["employed"],
        int(response["satisfaction_score"]),
    ]
    worksheet.append(row_values)

    last_row = worksheet.max_row
    for col in range(1, len(FIELDS) + 1):
        cell = worksheet.cell(row=last_row, column=col)
        cell.font = CELL_FONT
        cell.border = CELL_BORDER
        if col in (1, 3, 5, 6):
            cell.alignment = Alignment(horizontal="center")

    _autofit_columns(worksheet)
    workbook.save(filepath)
    logger.info("Запись успешно добавлена в Excel: %s", filepath)


def save_response(
    response: Dict[str, str],
    csv_path: str = DEFAULT_FILE,
    excel_path: str = DEFAULT_EXCEL_FILE,
) -> None:
    """Сохраняет анкету одновременно в Excel (.xlsx) и CSV."""
    save_response_to_csv(response, csv_path)
    save_response_to_excel(response, excel_path)