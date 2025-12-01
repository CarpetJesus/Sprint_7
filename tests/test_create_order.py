import pytest
import allure
from test_data import colors_for_order


class TestOrderCreate:

    @allure.title("Заказ успешно создается при разных значениях color")
    @pytest.mark.parametrize(
        "colors", colors_for_order
    )
    def test_create_order_with_colors(self, make_order, colors):
        with allure.step(f"Создание заказа с цветами: {colors}"):
            payload, track = make_order(colors)

        with allure.step(f"Проверка, что track существует и корректен"):
            assert track is not None, "В ответе отсутствует track"
            assert track != 0, "track должен быть положительным числом"