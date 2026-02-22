import requests
import allure
from data import Urls, ErrorMsgs

class TestCreateCourier:

    @allure.title('Создание курьера: успех')
    def test_create_courier_success(self, courier_data):
        with allure.step('Отправка запроса на создание курьера'):
            response = requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=courier_data)
        
        with allure.step('Проверка кода ответа 201 и тела'):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title('Создание курьера: нельзя создать дубликат')
    def test_create_duplicate_courier(self, courier_data):
        with allure.step('Регистрация первого курьера'):
            requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=courier_data)
            
        with allure.step('Повторный запрос с теми же данными'):
            response = requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=courier_data)
        
        with allure.step('Проверка кода 409'):
            assert response.status_code == 409
            assert response.json()["message"] == ErrorMsgs.DUPLICATE_LOGIN

    @allure.title('Создание курьера: ошибка при отсутствии логина')
    def test_create_courier_no_login(self, courier_data):
        with allure.step('Подготовка данных без логина'):
            payload = courier_data.copy()
            payload["login"] = ""
            
        with allure.step('Отправка запроса'):
            response = requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=payload)
            
        with allure.step('Проверка кода 400'):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMsgs.NO_DATA_CREATE

    @allure.title('Создание курьера: ошибка при отсутствии пароля')
    def test_create_courier_no_password(self, courier_data):
        with allure.step('Удаление пароля из данных'):
            payload = courier_data.copy()
            del payload["password"]
            
        with allure.step('Отправка запроса'):
            response = requests.post(f"{Urls.BASE_URL}{Urls.COURIER}", json=payload)
            
        with allure.step('Проверка кода 400'):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMsgs.NO_DATA_CREATE