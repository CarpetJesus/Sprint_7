import requests
from curl import *

class ApiMethods:
    @staticmethod
    def create_courier(data):
        return requests.post(f"{CREATE_COURIER}", json=data)

    @staticmethod
    def login_courier(data):
        return requests.post(f"{LOGIN_COURIER}", json=data)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f"{DELETE_COURIER}{courier_id}")

    @staticmethod
    def create_order(data):
        return requests.post(f"{CREATE_ORDER}", json=data)

    @staticmethod
    def get_orders():
        return requests.get(f"{LIST_OF_ORDERS}")

    @staticmethod
    def cancel_order(track):
        return requests.put(f"{CANCEL_ORDER}", json={"track": track})