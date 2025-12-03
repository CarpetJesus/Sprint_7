import pytest
import allure
from api.api_methods import ApiMethods
from test_data import courier_missing_fields_payloads
from generators import generate_courier
from helper import *


class TestCreateCourier:

    @allure.title("Создание курьера с корректными данными")
    def test_create_courier_success(self):
        courier_data = generate_courier()

        with allure.step("Отправляем запрос на создание курьера"):
            response = ApiMethods.create_courier(courier_data)
        with allure.step("Проверяем ответ на создание курьера"):
            assert response.status_code == 201
            assert response.json().get("ok") is True
        with allure.step("Удаляем созданного курьера"):
            courier_id = get_login_id(courier_data)
            ApiMethods.delete_courier(courier_id)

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





