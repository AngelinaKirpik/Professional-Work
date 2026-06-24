from application.salary import calculate_salary
from application.db.people import get_employees
import datetime as dt


def main():
    print('Сейчас выполняется функция "основной модуль main"')
    print(f'Текущая дата и текущее время: {dt.datetime.now().strftime('%d.%m.%Y %H:%M:%S')}')
    print('-' * 50)
    calculate_salary()
    get_employees(5)
    print('Программа завершена')

if __name__ == '__main__':
    main()