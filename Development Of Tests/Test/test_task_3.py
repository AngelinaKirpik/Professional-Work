import pytest

from task_3 import get_cost


params_1 = (
    (0.1, "Стоимость доставки: 200 руб."),
    (3, "Стоимость доставки: 200 руб."),
    (9.9, "Стоимость доставки: 200 руб."),
    (10, "Стоимость доставки: 200 руб."),
    (15, "Стоимость доставки: 500 руб."),
    (10.01, "Стоимость доставки: 500 руб."),
    (100, "Стоимость доставки: 500 руб."),
    (-1, "Неверный вес"),
    (0, "Неверный вес")
)

@pytest.mark.parametrize('weight, expected', params_1)

def test_task_3_result(weight, expected):
    assert get_cost(weight) == expected

params_2 = (
    "10",
    'abc',
    None
)

@pytest.mark.parametrize('invalid_input', params_2)

def test_task_3_type_data(invalid_input):
    with pytest.raises(TypeError):
        get_cost(invalid_input)