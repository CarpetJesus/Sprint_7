from faker import Faker
import random
import string

fake = Faker()

def generate_courier():
    return {
        "login": fake.user_name().lower() + str(random.randint(1000, 9999)),
        "password": ''.join(random.choices(string.digits, k=5)),
        "firstName": fake.first_name().lower()
    }

def generate_order():
    return {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.address(),
        "metroStation": str(fake.random_int(min=1, max=10)),
        "phone": fake.phone_number(),
        "rentTime": fake.random_int(min=1, max=7),
        "deliveryDate": fake.date_between(start_date='today', end_date='+30d').isoformat(),
        "comment": fake.sentence(),
        "color": colors if colors else []
    }

gg = generate_courier()
print(gg)
