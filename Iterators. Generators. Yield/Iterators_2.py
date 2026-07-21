class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = list_of_list[::-1]


    def __iter__(self):
        return self

    def __next__(self):
        while True:
            if not self.stack:
                raise StopIteration
            item = self.stack.pop()
            if type(item) is list:
                for element in item[::-1]:
                    self.stack.append(element)
            else:
                return item



def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()


# # Демонстрация работы:
#     print('Демонстрация работы:')
#     print('=' * 60)
#     list_of_lists_1 = [
#         [['a'], ['b', 'c']],
#         ['d', 'e', [['f'], 'h'], False],
#         [1, 2, None, [[[[['!']]]]], []]
#     ]
#
#     print("Исходный список списков:", list_of_lists_1)
#     print('=' * 60)
#     print("Плоское представление:", list(FlatIterator(list_of_lists_1)))
#     print('=' * 60)