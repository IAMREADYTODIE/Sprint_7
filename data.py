class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    COURIER = "/api/v1/courier"
    LOGIN = "/api/v1/courier/login"
    ORDERS = "/api/v1/orders"

class ErrorMsgs:
    DUPLICATE_LOGIN = "Этот логин уже используется"
    NO_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    NO_DATA_LOGIN = "Недостаточно данных для входа"
    NOT_FOUND = "Учетная запись не найдена"