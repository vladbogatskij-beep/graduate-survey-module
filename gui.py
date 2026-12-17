"""Графический интерфейс (GUI) для анкетирования выпускников на Tkinter."""

import logging
import os
import sys
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

from exporter import DEFAULT_EXCEL_FILE, DEFAULT_FILE, save_response
from survey import validate_response

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


class SurveyApp:
    """Главное окно приложения анкетирования выпускников."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Анкетирование выпускников")
        self.root.minsize(460, 340)
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self) -> None:
        """Создаёт элементы формы."""
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        title = ttk.Label(
            frame,
            text="Анкета выпускника",
            font=("Segoe UI", 14, "bold"),
        )
        title.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(frame, text="ФИО выпускника:").grid(
            row=1, column=0, sticky="w", pady=6
        )
        self.entry_name = ttk.Entry(frame, width=32)
        self.entry_name.grid(row=1, column=1, sticky="ew", pady=6)

        ttk.Label(frame, text="Год выпуска:").grid(
            row=2, column=0, sticky="w", pady=6
        )
        self.entry_year = ttk.Entry(frame, width=32)
        self.entry_year.insert(0, str(datetime.now().year))
        self.entry_year.grid(row=2, column=1, sticky="ew", pady=6)

        ttk.Label(frame, text="Специальность:").grid(
            row=3, column=0, sticky="w", pady=6
        )
        self.entry_specialty = ttk.Entry(frame, width=32)
        self.entry_specialty.grid(row=3, column=1, sticky="ew", pady=6)

        ttk.Label(frame, text="Трудоустроены по спец.?:").grid(
            row=4, column=0, sticky="w", pady=6
        )
        self.combo_employed = ttk.Combobox(
            frame, values=["Да", "Нет"], state="readonly", width=29
        )
        self.combo_employed.set("Да")
        self.combo_employed.grid(row=4, column=1, sticky="ew", pady=6)

        ttk.Label(frame, text="Оценка обучения (1–5):").grid(
            row=5, column=0, sticky="w", pady=6
        )
        self.combo_score = ttk.Combobox(
            frame, values=["1", "2", "3", "4", "5"], state="readonly", width=29
        )
        self.combo_score.set("5")
        self.combo_score.grid(row=5, column=1, sticky="ew", pady=6)

        buttons_frame = ttk.Frame(frame)
        buttons_frame.grid(row=6, column=0, columnspan=2, pady=(20, 5))

        ttk.Button(
            buttons_frame, text="Сохранить анкету", command=self.submit_form
        ).pack(side="left", padx=6)

        ttk.Button(
            buttons_frame, text="Открыть Excel", command=self.open_table
        ).pack(side="left", padx=6)

        ttk.Button(
            buttons_frame, text="Очистить", command=self.clear_form
        ).pack(side="left", padx=6)

        frame.columnconfigure(1, weight=1)

    def submit_form(self) -> None:
        """Собирает данные из полей, проверяет и сохраняет в Excel и CSV."""
        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "full_name": self.entry_name.get().strip(),
            "graduation_year": self.entry_year.get().strip(),
            "specialty": self.entry_specialty.get().strip(),
            "employed": self.combo_employed.get(),
            "satisfaction_score": self.combo_score.get(),
        }

        try:
            validate_response(data)
            save_response(data)
        except ValueError as exc:
            logger.warning("Ошибка валидации в GUI: %s", exc)
            messagebox.showerror("Ошибка ввода", str(exc))
            return
        except OSError as exc:
            logger.error("Ошибка записи файла в GUI: %s", exc)
            messagebox.showerror(
                "Ошибка сохранения",
                f"Не удалось записать файл (закройте Excel, если он открыт):\n{exc}",
            )
            return

        messagebox.showinfo(
            "Готово",
            f"Анкета сохранена в файлы:\n• {DEFAULT_EXCEL_FILE}\n• {DEFAULT_FILE}",
        )
        self.clear_form()

    def clear_form(self) -> None:
        """Очищает поля формы для следующего выпускника."""
        self.entry_name.delete(0, tk.END)
        self.entry_year.delete(0, tk.END)
        self.entry_year.insert(0, str(datetime.now().year))
        self.entry_specialty.delete(0, tk.END)
        self.combo_employed.set("Да")
        self.combo_score.set("5")
        self.entry_name.focus()

    def open_table(self) -> None:
        """Открывает Excel-файл с результатами, если он создан."""
        if not os.path.exists(DEFAULT_EXCEL_FILE):
            messagebox.showwarning(
                "Нет данных",
                "Excel-таблица ещё не создана. Сначала сохраните анкету.",
            )
            return

        if sys.platform == "win32":
            os.startfile(DEFAULT_EXCEL_FILE)
        else:
            path = os.path.abspath(DEFAULT_EXCEL_FILE)
            messagebox.showinfo("Файл таблицы", f"Файл находится здесь:\n{path}")


def main() -> None:
    """Точка входа для запуска графического интерфейса."""
    root = tk.Tk()
    SurveyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()