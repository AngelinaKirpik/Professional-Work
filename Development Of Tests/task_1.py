# В связи с переводом на новый поток, не все задания у меня выполнены, т.к. на
# момент прохождения модуля "Основы языка программирования Python" данные задания не существовали,
# поэтому взяты либо максимально легкие и маленькие задания


age = 20

def check_age(age: int):
    if age >= 18:
        result = 'Доступ разрешён'
    else:
        result = 'Доступ запрещён'

    return result

if __name__ == '__main__':
    from Test.test_task_1  import test_task_1_with_age, test_task_1_not_with_age

    test_task_1_with_age()
    test_task_1_not_with_age()
