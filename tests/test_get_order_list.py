import allure
from api.api_methods import ApiMethods
import pytest

class TestOrdersList:

    @allure.title("Тело ответа содержит список заказов")
    def test_get_list_of_orders(self):
        with allure.step("Получаем список всех заказов"):
            response = ApiMethods.get_orders()
            assert response.status_code == 200
            assert "orders" in response.json()

        with allure.step("Проверяем, что orders — список"):
            orders = response.json()["orders"]
            assert isinstance(orders, list)
