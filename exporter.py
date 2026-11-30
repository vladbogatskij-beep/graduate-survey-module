import csv
import os
from survey import FIELDS

DEFAULT_FILE = "graduates_survey.csv"

def save_response_to_csv(response, filepath=DEFAULT_FILE):
    file_exists = os.path.exists(filepath)
    with open(filepath, mode="a", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, delimiter=";")
        if not file_exists:
            writer.writeheader()
        writer.writerow(response)