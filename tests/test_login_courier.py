import requests
import allure
from data import Urls, ErrorMsgs

class TestLoginCourier:

    @allure.title('Логин курьера: успех')
    def test_login_success(self, courier_data):
        with allure.step('Предварительная регистрация курьера'):
            requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=courier_data)
        
        with allure.step('Запрос на авторизацию'):
            payload = {"login": courier_data["login"], "password": courier_data["password"]}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=payload)
        
        with allure.step('Проверка наличия id в ответе'):
            assert response.status_code == 200
            assert response.json().get("id") is not None

    @allure.title('Логин курьера: ошибка при отсутствии логина')
    def test_login_no_login(self, courier_data):
        with allure.step('Запрос только с паролем'):
            payload = {"password": courier_data["password"]}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=payload)
        
        with allure.step('Проверка кода 400'):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMsgs.NO_DATA_LOGIN

    @allure.title('Логин курьера: ошибка при отсутствии пароля')
    def test_login_no_password(self, courier_data):
        with allure.step('Запрос только с логином'):
            payload = {"login": courier_data["login"]}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=payload)
        
        with allure.step('Проверка кода 400'):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMsgs.NO_DATA_LOGIN

    @allure.title('Логин курьера: ошибка при неверном пароле')
    def test_login_wrong_password(self, courier_data):
        with allure.step('Регистрация и попытка входа с неверным паролем'):
            requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=courier_data)
            payload = {"login": courier_data["login"], "password": "wrong_password"}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=payload)
        
        with allure.step('Проверка кода 404'):
            assert response.status_code == 404
            assert response.json()["message"] == ErrorMsgs.NOT_FOUND

    @allure.title('Логин курьера: под несуществующим пользователем')
    def test_login_non_existent_user(self):
        with allure.step('Авторизация под рандомными данными'):
            payload = {"login": "fake_user_9999", "password": "fake_password"}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=payload)
        
        with allure.step('Проверка ответа 404'):
            assert response.status_code == 404
            assert response.json()["message"] == ErrorMsgs.NOT_FOUND