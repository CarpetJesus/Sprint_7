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
def new_order(request):
    colors = getattr(request, "param", [])
    payload = generate_order(colors)
    response = ApiMethods().create_order(payload)
    track = response.json()["track"]

    yield payload, track

    ApiMethods.cancel_order(track)