import requests


BASE_URL = "https://qa-desk.stand.praktikum-services.ru/api/v1"

def register_user(email, data):
    response = requests.post(
        f"{BASE_URL}/auth/signup",
        json={
            "email": email,
            "password": data["password"],
            "name": data["name"]
        }
    )
    response.raise_for_status()
    return response

def login_user(email, password):
    response = requests.post(
        f"{BASE_URL}/auth/signin",
        json={"email": email, "password": password}
    )
    response.raise_for_status()
    return response


def create_ad(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    return requests.post(f"{BASE_URL}/ads", json=data, headers=headers)