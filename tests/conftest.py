import pytest
from api.api_methods import ApiMethods
from generators import *

@pytest.fixture
def new_courier():
    courier_data = generate_courier()
    create_response = ApiMethods().create_courier(courier_data)
    login_response = ApiMethods().login_courier({
        "login": courier_data["login"],
        "password": courier_data["password"]
    })
    courier_id = login_response.json()["id"]

    yield [create_response, courier_data, courier_id]

    ApiMethods().delete_courier(courier_id)

@pytest.fixture
def make_order():
    created_tracks = []

    def _make_order(colors):
        payload = generate_order(colors)
        response = ApiMethods.create_order(payload)
        assert response.status_code == 201, f"Ошибка при создании заказа: {response.text}"
        track = response.json()["track"]
        created_tracks.append(track)
        return payload, track

    yield _make_order

    # Teardown — отмена всех созданных заказов
    for track in created_tracks:
        ApiMethods.cancel_order(track)