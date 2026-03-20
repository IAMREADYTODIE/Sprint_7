import pytest
import requests
import allure
from data import Urls
from helpers import generate_courier_payload 

@pytest.fixture
def courier_data():
    payload = generate_courier_payload()
    yield payload

    login = payload.get("login")
    password = payload.get("password")

    if login and password:
        with allure.step('Удаление курьера после теста'):
            login_payload = {"login": login, "password": password}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN}", data=login_payload)
            if response.status_code == 200:
                c_id = response.json().get("id")
                requests.delete(f"{Urls.BASE_URL}{Urls.COURIER}/{c_id}")