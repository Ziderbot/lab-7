import csv
from datetime import datetime
from openpyxl import Workbook

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"

def calculate_age(birthdate_str):
    birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1

    return age

def main():
    try:
        with open(CSV_FILE, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    except Exception:
        print("Помилка: неможливо відкрити CSV файл")
        return

    wb = Workbook()

    sheets = {
        "all": wb.active,
        "younger_18": wb.create_sheet("younger_18"),
        "18-45": wb.create_sheet("18-45"),
        "45-70": wb.create_sheet("45-70"),
        "older_70": wb.create_sheet("older_70"),
    }

    sheets["all"].title = "all"
    headers = [
        "№", "Прізвище", "Ім'я", "По батькові",
        "Дата народження", "Вік"
    ]
    for name, sheet in sheets.items():
        if name == "all":
            sheet.append(list(data[0].keys()))
        else:
            sheet.append(headers)

    counters = {
        "younger_18": 1,
        "18-45": 1,
        "45-70": 1,
        "older_70": 1
    }

    for row in data:
        sheets["all"].append(list(row.values()))
        age = calculate_age(row["Дата народження"])
        record = [
            None,  
            row["Прізвище"],
            row["Ім’я"],
            row["По батькові"],
            row["Дата народження"],
            age
        ]
        if age < 18:
            group = "younger_18"
        elif 18 <= age <= 45:
            group = "18-45"
        elif 45 < age <= 70:
            group = "45-70"
        else:
            group = "older_70"

        record[0] = counters[group]
        counters[group] += 1

        sheets[group].append(record)

    try:
        wb.save(XLSX_FILE)
    except Exception:
        print("Помилка: неможливо створити XLSX файл")
        return
    print("Ok")

if __name__ == "__main__":
    main()
