import csv
import random
from faker import Faker
from datetime import datetime

fake = Faker(locale='uk_UA')

male_patronymics = [
    "Іванович", "Петрович", "Сергійович", "Олександрович", "Миколайович",
    "Васильович", "Андрійович", "Юрійович", "Олегович", "Володимирович",
    "Степанович", "Дмитрович", "Григорович", "Романович", "Богданович",
    "Тарасович", "Євгенович", "Максимович", "Павлович", "Ігорович"
]

female_patronymics = [
    "Іванівна", "Петрівна", "Сергіївна", "Олександрівна", "Миколаївна",
    "Василівна", "Андріївна", "Юріївна", "Олегівна", "Володимирівна",
    "Степанівна", "Дмитрівна", "Григорівна", "Романівна", "Богданівна",
    "Тарасівна", "Євгенівна", "Максимівна", "Павлівна", "Ігорівна"
]

positions = [
    "Менеджер", "Розробник", "Аналітик", "Дизайнер",
    "Тестувальник", "HR", "Бухгалтер", "Інженер"
]

def generate_birthdate():
    start = datetime(1946, 1, 1)
    end = datetime(2011, 12, 31)
    return fake.date_between(start_date=start, end_date=end)

def generate_employee(gender):
    if gender == "Чоловіча":
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        patronymic = random.choice(male_patronymics)
    else:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        patronymic = random.choice(female_patronymics)

    return [
        last_name,
        first_name,
        patronymic,
        gender,
        generate_birthdate(),
        random.choice(positions),
        fake.city(),
        fake.address().replace("\n", ", "),
        fake.phone_number(),
        fake.email()
    ]

def main():
    total = 500
    males = int(total * 0.6)
    females = total - males

    employees = []

    for _ in range(males):
        employees.append(generate_employee("Чоловіча"))

    for _ in range(females):
        employees.append(generate_employee("Жіноча"))

    random.shuffle(employees)

    with open("employees.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Прізвище", "Ім’я", "По батькові", "Стать",
            "Дата народження", "Посада",
            "Місто проживання", "Адреса проживання",
            "Телефон", "Email"
        ])

        writer.writerows(employees)

    print("Файл employees.csv створено!")

if __name__ == "__main__":
    main()
