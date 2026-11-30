from survey import collect_survey_response
from exporter import save_response_to_csv, DEFAULT_FILE

def run():
    response = collect_survey_response()
    save_response_to_csv(response)
    print(f"\nОтветы успешно сохранены в таблицу: {DEFAULT_FILE}")

if __name__ == "__main__":
    run()