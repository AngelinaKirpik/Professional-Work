import types


def flat_generator(list_of_lists):
    for list in list_of_lists:
        for element in list:
            yield element



def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()


# # Демонстрация работы:
#     print('Демонстрация работы:')
#     print('=' * 60)
#     list_of_lists_1 = [
#         ['a', 'b', 'c'],
#         ['d', 'e', 'f', 'h', False],
#         [1, 2, None]
#     ]
#
#     print("Исходный список списков:", list_of_lists_1)
#     print('=' * 60)
#     print("Плоское представление:", list(flat_generator(list_of_lists_1)))
#     print('=' * 60)
