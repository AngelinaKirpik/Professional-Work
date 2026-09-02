import pytest
from API_Yandex import YandexDiskAPI
from settings import group, yd_token


api = YandexDiskAPI(group, yd_token)

def test_create_folder_success():
    api.delete_folder()
    status_code, message, created = api.create_folder()

    if status_code == 201:
        print("Папка создана! Код 201")
    else:
        print(f"Ошибка! Получен код {status_code}, ожидался 201")

    if created == True:
        print("Папка создана (created = True)")
    else:
        print("Ошибка! created = False, а должно быть True")

    exists = api.check_folder_exists()
    if exists == True:
        print("Папка найдена на Диске!")
    else:
        print("Ошибка! Папка не найдена на Диске")

    api.delete_folder()
    print("Папка удалена после теста")

def test_status_code_200():
    api.delete_folder()
    api.create_folder()
    exists = api.check_folder_exists()

    if exists == True:
        print("Получен код 200 (папка существует)")
    else:
        print("Ошибка! Папка не найдена, код не 200")

def test_invalid_token():
    bad_api = YandexDiskAPI(group, "invalid_token_12345")
    status_code, message, created = bad_api.create_folder()

    if status_code == 401:
        print("Правильно! Код 401 - токен неверный")
        print(f"Сообщение: {message}")
    else:
        print(f"Ошибка! Ожидался 401, получен {status_code}")

def test_delete_folder():
    api.delete_folder()
    api.create_folder()
    if api.check_folder_exists():
        print("Папка есть перед удалением")
    else:
        print("Ошибка! Папки нет перед удалением")

    result = api.delete_folder()

    if result == True:
        print("Папка удалена")
    else:
        print("Ошибка! Папка не удалилась")

    exists = api.check_folder_exists()

    if exists == False:
        print("Папки нет на Диске (удаление подтверждено)")
    else:
        print("Ошибка! Папка все еще существует")
