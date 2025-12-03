from api.api_methods import ApiMethods

def get_login_id(data):
    courier_id = ApiMethods.login_courier({
        "login": data["login"],
        "password": data["password"]
    }).json().get("id")

    return courier_id