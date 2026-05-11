import csv
from datetime import datetime
import matplotlib.pyplot as plt

CSV_FILE = "employees.csv"


def calculate_age(birthdate_str):
    birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1

    return age


def get_age_group(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 45 < age <= 70:
        return "45-70"
    else:
        return "older_70"


def main():
    try:
        with open(CSV_FILE, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    except Exception:
        print("Помилка: неможливо відкрити CSV файл")
        return

    print("Ok")

    gender_count = {"Чоловіча": 0, "Жіноча": 0}

    age_groups_count = {
        "younger_18": 0,
        "18-45": 0,
        "45-70": 0,
        "older_70": 0
    }

    gender_age = {
        "Чоловіча": {"younger_18": 0, "18-45": 0, "45-70": 0, "older_70": 0},
        "Жіноча": {"younger_18": 0, "18-45": 0, "45-70": 0, "older_70": 0}
    }

    for row in data:
        gender = row["Стать"]
        age = calculate_age(row["Дата народження"])
        group = get_age_group(age)

        gender_count[gender] += 1
        age_groups_count[group] += 1
        gender_age[gender][group] += 1

    print("\nСтать:")
    for k, v in gender_count.items():
        print(f"{k}: {v}")

    print("\nВікові категорії:")
    for k, v in age_groups_count.items():
        print(f"{k}: {v}")

    print("\nСтать + Вік:")
    for gender in gender_age:
        print(f"\n{gender}:")
        for group, count in gender_age[gender].items():
            print(f"  {group}: {count}")

    plt.figure()
    plt.bar(gender_count.keys(), gender_count.values())
    plt.title("Кількість співробітників за статтю")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")

    plt.figure()
    plt.bar(age_groups_count.keys(), age_groups_count.values())
    plt.title("Кількість за віковими категоріями")
    plt.xlabel("Категорія")
    plt.ylabel("Кількість")

    for gender in gender_age:
        plt.figure()
        plt.bar(gender_age[gender].keys(), gender_age[gender].values())
        plt.title(f"{gender} за віковими категоріями")
        plt.xlabel("Категорія")
        plt.ylabel("Кількість")

    plt.show()

if __name__ == "__main__":
    main()
