from application.salary import *
from application.db.people import *
import datetime as dt

def dirty_main():
    print('Сейчас выполняется функция "грязного модуля main" с import который не рекомендуется использовать')
    print(f'Текущая дата и текущее время: {dt.datetime.now().strftime('%d.%m.%Y %H:%M:%S')}')
    print('-' * 50)
    calculate_salary()
    get_employees(5)
    print('Программа завершена')

if __name__ == '__main__':
    dirty_main()