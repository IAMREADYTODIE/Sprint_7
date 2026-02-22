import random
import string
import allure

def random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

@allure.step('Генерация данных нового курьера')
def generate_courier_payload():
    return {
        "login": random_string(10),
        "password": random_string(10),
        "firstName": random_string(10)
    }