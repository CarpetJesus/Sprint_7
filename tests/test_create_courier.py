import pytest
import allure
from api.api_methods import ApiMethods
from generators import generate_courier

class TestCreateCourier:

    @allure.title("Создание курьера с корректными данными")
    def test_create_courier_success(self, new_courier):
        create_response, courier_data, courier_id = new_courier
        assert create_response.status_code == 201
        assert create_response.json().get("ok") is True

    @allure.title("Ошибка 400 — отсутствуют обязательные поля при создании курьера")
    @pytest.mark.parametrize(
        "payload",
        [
            {},  # нет данных
            {"login": "test"},  # нет пароля и имени
            {"password": "1234"},  # нет логина
            {"firstName": "John"}  # нет логина и пароля
        ]
    )
    def test_create_courier_missing_fields(self, payload):
        courier_response = ApiMethods.create_courier(payload)
        assert courier_response.status_code == 400
        assert courier_response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_duplicate_courier(self, new_courier):
        create_response, courier_data, courier_id = new_courier
        response = ApiMethods.create_courier(courier_data)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]





