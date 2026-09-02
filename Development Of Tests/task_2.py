# В связи с переводом на новый поток, не все задания у меня выполнены, т.к. на
# момент прохождения модуля "Основы языка программирования Python" данные задания не существовали,
# поэтому взяты либо максимально легкие и маленькие задания



def check_auth(login: str, password: str):
    if login == 'admin' and password == 'password':
        result = 'Добро пожаловать'
    else:
        result = 'Доступ ограничен'

    return result


login = 'admin'
password = 'password'

# Этот код менять не нужно
if __name__ == '__main__':
    from Test.test_task_2 import test_task_2_check_auth

    test_task_2_check_auth()