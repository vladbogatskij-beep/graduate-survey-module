import csv
import os
import unittest
from survey import validate_response
from exporter import save_response_to_csv

class TestGraduateSurvey(unittest.TestCase):
    def setUp(self):
        self.test_csv = "test_graduates.csv"
        self.valid_response = {
            "timestamp": "2026-11-30 12:00:00",
            "full_name": "Иванов Иван Иванович",
            "graduation_year": "2026",
            "specialty": "Информационные системы и программирование",
            "employed": "Да",
            "satisfaction_score": "5",
        }

    def tearDown(self):
        if os.path.exists(self.test_csv):
            os.remove(self.test_csv)

    def test_valid_response(self):
        self.assertTrue(validate_response(self.valid_response))

    def test_empty_name_raises_error(self):
        bad_data = self.valid_response.copy()
        bad_data["full_name"] = ""
        with self.assertRaises(ValueError):
            validate_response(bad_data)

    def test_invalid_score_raises_error(self):
        bad_data = self.valid_response.copy()
        bad_data["satisfaction_score"] = "9"
        with self.assertRaises(ValueError):
            validate_response(bad_data)

    def test_csv_export_and_append(self):
        save_response_to_csv(self.valid_response, self.test_csv)
        save_response_to_csv(self.valid_response, self.test_csv)

        with open(self.test_csv, mode="r", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter=";"))

        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["full_name"], "Иванов Иван Иванович")

if __name__ == "__main__":
    unittest.main()