
import csv
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "source.csv"


def load_data():
    data = []
    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["quantity"] = int(row["quantity"])
            row["unit_price"] = float(row["unit_price"])
            row["discount"] = float(row["discount"])
            row["sales"] = float(row["sales"])
            row["cost"] = float(row["cost"])
            row["profit"] = float(row["profit"])

            row["order_date"] = datetime.strptime(
                row["order_date"], "%Y-%m-%d"
            ).date()

            data.append(row)

    return data


def main():

    data = load_data()

    print("Файл успешно прочитан!")
    print("Количество строк:", len(data))
    print("Количество столбцов:", len(data[0]))
    print("Первая строка:")
    print(data[0])

if __name__ == "__main__":
    main()
