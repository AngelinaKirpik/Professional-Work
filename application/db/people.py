from faker import Faker #Генерация тестовых данных

def get_employees(count):
    print('Сейчас выполняется функция "get_employees"')
    print('Данная функция возвращает список сотрудников!')
    print('-' * 40)
    """
        Функция для генерации и получения списка фейковых сотрудников.
    """
    fake = Faker('ru_RU')  # Генерируем данные на русском языке
    print(f"  → Генерация {count} тестовых сотрудников...")

    employees = []
    for i in range(1, count + 1):
        employee = {
            "id": i,
            "name": fake.name(),
            "position": fake.job(),
            "department": fake.company_suffix(),
            "email": fake.email(),
            "phone": fake.phone_number()
        }
        employees.append(employee)

    print("  Список сгенерированных сотрудников:")
    for emp in employees:
        print(f"    ID: {emp['id']} | {emp['name']} | {emp['position']} | {emp['department']}")

    return employees