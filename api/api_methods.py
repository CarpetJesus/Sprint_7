import requests
from curl import *

class ApiMethods:
    @staticmethod
    def create_courier(data):
        return requests.post(f"{BASE_URL}{CREATE_COURIER}", json=data)

    @staticmethod
    def login_courier(data):
        return requests.post(f"{BASE_URL}{LOGIN_COURIER}", json=data)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f"{BASE_URL}{DELETE_COURIER}{courier_id}")

    @staticmethod
    def create_order(data):
        return requests.post(f"{BASE_URL}{CREATE_ORDER}", json=data)

    @staticmethod
    def get_orders():
        return requests.get(f"{BASE_URL}{LIST_OF_ORDERS}")

    @staticmethod
    def cancel_order(track):
        return requests.put(f"{BASE_URL}{CANCEL_ORDER}", json={"track": track})