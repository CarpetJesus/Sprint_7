import pytest
import allure
from api.api_methods import ApiMethods
from test_data import courier_missing_fields_payloads


class TestCreateCourier:

    @allure.title("Создание курьера с корректными данными")
    def test_create_courier_success(self, new_courier):
        with allure.step("Проверяем ответ на создание курьера"):
            create_response = new_courier[0]
            assert create_response.status_code == 201
            assert create_response.json().get("ok") is True

    @allure.title("Ошибка 400 — отсутствуют обязательные поля при создании курьера")
    @pytest.mark.parametrize("payload", courier_missing_fields_payloads)
    def test_create_courier_missing_fields(self, payload):
        with allure.step(f"Создание курьера с данными: {payload}"):
            courier_response = ApiMethods.create_courier(payload)
            assert courier_response.status_code == 400
            assert courier_response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_duplicate_courier(self, new_courier):
        courier_data = new_courier[1]
        with allure.step(f"Пробуем создать дубликат курьера с логином {courier_data['login']}"):
            response = ApiMethods.create_courier(courier_data)
            assert response.status_code == 409
            assert "Этот логин уже используется" in response.json()["message"]





