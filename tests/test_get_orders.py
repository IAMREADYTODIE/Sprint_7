import requests
import allure
from data import Urls

class TestGetOrders:

    @allure.title('Получение списка заказов')
    def test_get_orders_list(self):
        with allure.step('Запрос списка всех заказов'):
            response = requests.get(f"{Urls.BASE_URL}{Urls.ORDERS}")
        
        with allure.step('Проверка структуры ответа'):
            assert response.status_code == 200
            assert "orders" in response.json()
            assert isinstance(response.json()["orders"], list)