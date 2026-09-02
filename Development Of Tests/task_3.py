# В связи с переводом на новый поток, не все задания у меня выполнены, т.к. на
# момент прохождения модуля "Основы языка программирования Python" данные задания не существовали,
# поэтому взяты либо максимально легкие и маленькие задания


def get_cost(weight):
    if weight <= 10 and weight > 0:
        result = "Стоимость доставки: 200 руб."
    elif weight <= 0:
        result = "Неверный вес"
    else:
        result = "Стоимость доставки: 500 руб."
    return result

weight = 12

# Этот код менять не нужно
if __name__ == '__main__':
    from Test.test_task_3 import test_task_3_result, test_task_3_type_data
    test_task_3_result()
    test_task_3_type_data()