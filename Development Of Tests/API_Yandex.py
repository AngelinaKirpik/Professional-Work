import requests



class YandexDiskAPI:
    def __init__(self, group_name, token):
        self.group_name = group_name
        self.token = token
        self.headers = {
            'Authorization': f'OAuth {self.token}'
        }

    def create_folder(self):
        url = f'https://cloud-api.yandex.net/v1/disk/resources'
        params = {
            'path': self.group_name
        }
        resource = requests.get(url, headers=self.headers, params=params)

        if resource.status_code == 401:
            return 401, 'Истек срок действия Вашего токена', False
        elif resource.status_code == 200:
            return 200, 'Папка уже создана', True
        elif resource.status_code == 404:
            new_folder = requests.put(url, headers=self.headers, params=params)
            if new_folder.status_code == 201:
                return 201, 'Папка успешно создана', True
            else:
                return new_folder.status_code, f'Ошибка: {new_folder.status_code}', False
        else:
            return resource.status_code, f'Неизвестная ошибка: {resource.status_code}', False


    def check_folder_exists(self, folder_name=None):
        url = 'https://cloud-api.yandex.net/v1/disk/resources'
        if folder_name is None:
            folder_name = self.group_name
        params = {
            'path': folder_name
        }
        response = requests.get(url, headers=self.headers, params=params)
        return response.status_code == 200


    def delete_folder(self, folder_name=None):
        if folder_name is None:
            folder_name = self.group_name
        url = f'https://cloud-api.yandex.net/v1/disk/resources'
        params = {
            'path': folder_name,
            'permanently': 'true'
        }
        response = requests.delete(url, headers=self.headers, params=params)
        if response.status_code == 204:
            return True
        elif response.status_code == 404:
            return False
        else:
            print(f"Ошибка при удалении: {response.status_code}")
            return False


if __name__ == '__main__':
    from Test.test_API_Yandex  import (test_create_folder_success, test_status_code_200,
                                       test_invalid_token, test_delete_folder)


    test_create_folder_success()
    test_status_code_200()
    test_invalid_token()
    test_delete_folder()

