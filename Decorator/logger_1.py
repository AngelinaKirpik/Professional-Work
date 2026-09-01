from datetime import datetime
import os


def logger(old_function):
    def new_function(*args, **kwargs):
        date = datetime.now()
        name = old_function.__name__
        if args and kwargs:
            all_args = f"args - {args}, kwargs - {kwargs}"
        elif args and not kwargs:
            all_args = f"args - {args}"
        elif not args and  kwargs:
            all_args = f"kwargs - {kwargs}"
        else:
            all_args = f"There are no arguments"
        result = old_function(*args, **kwargs)
        data = f""" 
        Date and time of function call: {date}
        Function name: {name}
        Arguments: {all_args}
        Return value: {result}
        {'-' * 50}
"""
        with open('main.log', 'a', encoding='cp1251') as f:
            f.write(data)

        return result

    return new_function


def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path) as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_1()
