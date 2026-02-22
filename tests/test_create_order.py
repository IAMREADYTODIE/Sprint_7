import pytest
import requests
import allure
from data import Urls

class TestCreateOrder:

    @allure.title('Создание заказа с параметризацией цветов')
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_colors(self, color):
        with allure.step('Формирование данных заказа'):
            payload = {
                "firstName": "Naruto",
                "lastName": "Uchiha",
                "address": "Konoha, 142 apt.",
                "metroStation": 4,
                "phone": "+7 800 355 35 35",
                "rentTime": 5,
                "deliveryDate": "2024-12-12",
                "comment": "Saske, come back",
                "color": color
            }
        
        with allure.step(f'Отправка запроса с цветом: {color}'):
            response = requests.post(f"{Urls.BASE_URL}{Urls.ORDERS}", json=payload)
        
        with allure.step('Проверка наличия track в ответе'):
            assert response.status_code == 201
            assert "track" in response.json()