import types


def flat_generator(list_of_list):
    stack = list_of_list[::-1]
    while stack:
        item = stack.pop()
        if type(item) is list:
            for element in item[::-1]:
                stack.append(element)
        else:
            yield item


def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()



# Демонстрация работы:
    print('Демонстрация работы:')
    print('=' * 60)
    list_of_lists_1 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    print("Исходный список списков:", list_of_lists_1)
    print('=' * 60)
    print("Плоское представление:", list(flat_generator(list_of_lists_1)))
    print('=' * 60)