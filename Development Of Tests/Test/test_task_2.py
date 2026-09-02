import pytest

from task_2 import check_auth

params = (
    ('admin', 'password', 'Добро пожаловать'),
    ('Admin', 'password', 'Доступ ограничен'),
    ('', 'password', 'Доступ ограничен'),
    ('admin', 'wrong', 'Доступ ограничен'),
    ('admin', '', 'Доступ ограничен'),
    ('user', 'wrong', 'Доступ ограничен'),
    ('', '', 'Доступ ограничен'),
    ('user', '', 'Доступ ограничен'),
    ('', 'wrong', 'Доступ ограничен'),
)

@pytest.mark.parametrize(
    'login, password, expected',
    params
)

def test_task_2_check_auth(login, password, expected):
    assert check_auth(login, password) == expected
