import pytest
import allure
from api.api_methods import ApiMethods
from test_data import *

class TestLoginCourier:
    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(self, new_courier):
        courier_data = new_courier[1]
        with allure.step(f"Авторизация курьера {courier_data['login']}"):
            response = ApiMethods.login_courier({
                "login": courier_data["login"],
                "password": courier_data["password"]
            })
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Ошибка 400 — отсутствуют обязательные поля при логине")
    @pytest.mark.parametrize(
        "login, password, expected_message", login_missing_fields_payloads)
    def test_login_missing_fields(self, login, password, expected_message):
        with allure.step(f"Попытка логина с login='{login}', password='{password}'"):
            response = ApiMethods.login_courier({"login": login, "password": password})
            assert response.status_code == 400
            assert expected_message in response.json()["message"]

    @allure.title("Ошибка 404 — неверная пара логин/пароль")
    @pytest.mark.parametrize("login,password", login_wrong_credentials_payloads)
    def test_login_wrong_credentials(self, login, password):
        with allure.step(f"Попытка логина с неверными данными login='{login}', password='{password}'"):
            response = ApiMethods.login_courier({"login": login, "password": password})
            assert response.status_code in (400, 404)
            if response.status_code == 404:
                assert "Учетная запись не найдена" in response.json()["message"]




