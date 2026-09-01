from logger_2 import logger

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.index_list = 0
        self.index_element = 0

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            if self.index_list >= len(self.list_of_list):
                raise StopIteration
            current_list = self.list_of_list[self.index_list]
            if self.index_element >= len(current_list):
                self.index_list += 1
                self.index_element = 0
                continue
            item = current_list[self.index_element]
            self.index_element += 1

            return item

@logger("test.log")
def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
#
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
#     print("Плоское представление:", list(FlatIterator(list_of_lists_1)))
#     print('=' * 60)
