import random
import string

def generate_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=8))
    domain = ''.join(random.choices(string.ascii_lowercase, k=5))
    return f"{username}@{domain}.com"

REGISTRATION_DATA = {
    "password": "Qwerty123!",
    "name": "Test User"
}

AD_DATA = {
    "title": "Test Ad",
    "description": "Test description",
    "price": 1000,
    "category": "electronics"
}