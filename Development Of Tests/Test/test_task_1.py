import pytest

from task_1 import check_age


def test_task_1_with_age():
    assert check_age(0) == 'Доступ запрещён'
    assert check_age(-5) == 'Доступ запрещён'
    assert check_age(17) == 'Доступ запрещён'
    assert check_age(20) == 'Доступ разрешён'

def test_task_1_not_with_age():
    with pytest.raises(TypeError):
        check_age('1')

    with pytest.raises(TypeError):
        check_age(None)

    with pytest.raises(TypeError):
        check_age([1, 2, 3])